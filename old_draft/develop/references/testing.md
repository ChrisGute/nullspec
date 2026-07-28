# Testing Architecture Reference

## Core Principle

The test suite is the executable specification. Every behavior that matters is expressed as a test derived from a spec assertion. For AI-generated code this is the only verification mechanism that works — tests written after code prove the code does what it does, not what it should do.

## The Four-Layer Pyramid

```
         [ Layer 4 · E2E Scenarios ]           ~20–50  · Nightly / Pre-release
    [ Layer 3 · Browser/UI Interface Tests ]   ~100–300 · Every PR
  [ Layer 2 · Integration Tests ]              ~200–500 · Every PR
[ Layer 1 · Unit Tests (No I/O) ]              ~500–2000 · Every commit · <5s total
```

**The pyramid widens at the bottom.** Layer 1 must run in under 5 seconds — this is a correctness property, not a preference. Slow tests get skipped, making them worse than useless.

### Layer 1 — Unit Tests (Pure Logic, Zero I/O)

No filesystem, no network, no external processes. All dependencies replaced with controlled doubles. Target: entire suite under 5 seconds.

Covers:
- All protocol parsing and serialization (valid + malformed inputs)
- All configuration logic (parsing, validation, merge, schema migration)
- All business logic with injectable dependencies
- All error handling paths and boundary conditions
- All sensitive data handling with mock credential stores

### Layer 2 — Integration Tests (Real Process, Mock Externals)

The system under test runs unmodified in a real process. External services use controlled implementations. Test the wiring, not the internals.

Covers:
- System ↔ mock external service communication over real transports
- Full session lifecycle: initialization → operation → shutdown
- Error propagation: service crash mid-operation → error surfaces correctly
- Multi-component orchestration and isolation

### Layer 3 — Browser/UI Tests (Real Server, Controlled Backend)

Browser automation drives the UI against a real server backed by in-process mock services.

Covers:
- All navigation routes load and deep-link correctly
- All forms: validation messages, required fields, error states
- Real-time updates visible without refresh
- Every API error response surfaced correctly in UI
- Visual regression baselines on key screens

### Layer 4 — E2E Scenario Tests (Full Stack, Subprocess Mocks)

Complete user journeys. Nightly and pre-release only.

## The Seam Pattern — Non-Negotiable for Testability

Every module exposes its external dependencies through **injectable interfaces** — never hard-coded concrete calls.

```typescript
// CORRECT — injectable interface, fully testable
interface DataStore {
  get(key: string): Promise<string | null>;
  set(key: string, value: string): Promise<void>;
}

class DataProcessor {
  constructor(private store: DataStore) {}
  async process(key: string): Promise<Result> {
    const data = await this.store.get(key);
    if (!data) throw new NotFoundError(key);
    return transform(data);
  }
}
// Tests: new DataProcessor(mockStore)
// Production: new DataProcessor(new RealDataStore())
```

Any module that makes direct calls to OS APIs, filesystems, network, or credential stores without an injectable interface **cannot be unit tested**. Design the seam before writing any implementation.

## Mock Tiers

| Tier | Implementation | Use Case | Speed |
|------|---------------|----------|-------|
| **Stub** | Pure in-process objects, no transport | Layer 1 unit tests | Microseconds |
| **In-Process Server** | Full protocol over in-memory transport | Layer 2 integration tests | Milliseconds |
| **Subprocess Server** | Real process speaking real protocol | Layer 3/4, lifecycle tests | Seconds (startup) |

In-process mock server must support:
- Predefined response schemas
- Deliberate error injection mid-operation
- Latency simulation
- Connection dropping mid-message
- Stateful multi-turn behavior

## The Stub Verification Gate

Before writing any implementation, run the generated test suite against a stub returning `NotImplemented`. **Every single test must fail.**

A test that passes on a stub is a false test. This gate catches false tests before they produce false confidence. It takes seconds. There is no valid reason to skip it.

## Assertion Type → Test Layer Mapping

| Assertion Type | Default Layer | Cadence |
|---------------|---------------|---------|
| `GWT`, `INV`, `BND` | Layer 1 | Pre-commit |
| `NEVER`, `ADV` | Layer 1–2 | PR check |
| `PERF` | Separate perf suite | Nightly |
| `EVAL` | Separate eval suite | Nightly **only** |
| `SCENARIO` | Layer 3–4 | PR check / Nightly |

## CI/CD Pipeline

```
Stage 1 — Pre-commit     < 5s
  ✓ Spec version lock check (block if implementation is stale vs. spec)
  ✓ Layer 1 unit tests
  ✓ Lint (style + security rules)
  ✓ Secret detection scan

Stage 2 — PR Check       < 5 min
  ✓ @generated file drift check (blocks manual edits to generated code)
  ✓ Layer 2 integration tests
  ✓ Layer 3 browser tests
  ✓ SAST (static analysis)
  ✓ Dependency vulnerability scan

Stage 3 — Nightly        < 45 min
  ✓ Layer 4 E2E scenarios
  ✓ EVAL assertion suite
  ✓ Performance benchmarks
  ✓ Full regeneration smoke test (delete src/, regenerate, verify all tests pass)

Stage 4 — Pre-release
  ✓ Full spec compliance audit
  ✓ Complete test suite across all layers
```

**Version lock check is the first gate.** Any module where implementation was generated against an older spec version blocks the pipeline before any tests run.

## Fixture System

Fixtures scope determines startup/teardown cost:

| Fixture | Scope | Reason |
|---------|-------|--------|
| External service mock | `worker` | One per parallel worker; tests reset state between runs |
| System under test | `worker` | Server startup is expensive |
| Browser page | `test` | Each test gets a fresh page context |
| Page Object instances | `test` | Wrap per-test pages |

```typescript
// fixtures/system.fixture.ts
export const test = baseTest.extend<{
  mockServices: MockServiceRegistry;
  app: ApplicationServer;
}>({
  mockServices: [async ({}, use) => {
    const registry = new MockServiceRegistry();
    await registry.start();
    await use(registry);
    await registry.stop();
  }, { scope: 'worker' }],

  app: [async ({ mockServices }, use) => {
    const server = new ApplicationServer({
      port: 0,                   // random port — no conflicts in parallel
      services: mockServices.getConfigs(),
    });
    await server.start();
    await server.waitUntilReady({ timeoutMs: 5000 });
    await use(server);
    await server.stop();
  }, { scope: 'worker' }]
});
```

## Traceability — Every Test Embeds Its Assertion ID

```typescript
describe('[INJ.GWT.inject-header-when-secret-exists]', () => {
  it('adds Authorization header when secret is available', async () => { ... });
});

describe('[INJ.NEVER.secret-value-in-log] SECURITY_CRITICAL', () => {
  it('NEVER exposes secret value in any log output', async () => { ... });
});
```

Failing test → assertion ID → spec owner → blast radius. CI reports aggregate by assertion ID for spec-level health, not just test counts.

## Security Tests — Generated from NEVER/ADV Assertions

Security tests are not a separate category. They are generated from NEVER and ADVERSARIAL assertions:

```typescript
// Generated from INJ.NEVER.secret-value-in-log (SECURITY_CRITICAL)
describe('[INJ.NEVER.secret-value-in-log] SECURITY_CRITICAL', () => {
  it('NEVER exposes secret value in ANY log output', async () => {
    const logSpy = captureAllLogCalls();
    const secret = 'test-secret-9x7k2p-must-not-appear';
    const store = new MockDataStore({ 'api-key': secret });

    // Exercise ALL code paths
    await exerciseAllCodePaths(new ModuleUnderTest(store));

    // Scan every emitted log entry
    const allOutput = JSON.stringify(logSpy.captured);
    expect(allOutput).not.toContain(secret);
  });
});
```

## Non-Determinism Handling

Apply exact-match assertions everywhere except at the narrow AI output boundary.

At AI output boundaries:
- Use `EVAL` assertions with threshold-based metrics
- Run N times (minimum 3), assert on mean
- **Never run EVAL pre-commit or on PR** — slow and non-deterministic by design
- Use deterministic test doubles for all unit tests of modules that call AI

## Page Object Model (Browser Tests)

All selectors live in Page Objects, never in test specs. All interactive elements carry `data-testid` attributes — the stable contract between UI and tests. Methods return semantic data, not raw DOM elements.

## HTTP Replay (HAR Strategy)

Use HAR fixtures for:
- Testing UI rendering of specific API response shapes
- Testing error UI with responses hard to trigger reliably

Do NOT use HAR replay for:
- Tests dependent on real server state changes
- Real-time features (WebSocket, SSE streams)

HAR files are committed alongside the tests that use them. Re-record in the same PR when the API changes.

## Handling the AI Client Gap

AI desktop clients cannot be spawned in CI. Solution: build a programmatic test client that speaks the full protocol without an LLM.

```typescript
class ProtocolTestClient {
  async connect(url: string): Promise<void> {
    this.transport = new HTTPTransport(url);
    await this.transport.initialize({
      protocolVersion: 'current',
      capabilities: { /* all supported capabilities */ },
      clientInfo: { name: 'test-client', version: '1.0.0' }
    });
  }

  async executeOperation(name: string, args: unknown): Promise<Result> {
    return this.transport.send({ method: 'operation/execute', params: { name, arguments: args } });
  }
}
```

Use for Layer 2–3 automated tests. Validate real client behavior through protocol compliance tests + periodic manual smoke tests.

## Visual Regression — Baseline Management

Baselines are `@visual-baseline` artifacts (not `@generated`). They may update without spec changes. Baseline updates require reviewer acknowledgment in the PR.

```bash
playwright test --update-snapshots  # record new baselines (known-good build only)
playwright test                     # CI mode: fail on any visual diff
```
