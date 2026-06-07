# Balantir Surveillance Dashboard Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a first-load mock Balantir Surveillance sci-fi dashboard that links into the existing Sketch2Face app interface.

**Architecture:** Add a focused `BalantirDashboard` component for the static mock command center. `App.tsx` owns a `hasEnteredInterface` state flag and renders the existing app only after the dashboard button is clicked. Styling is isolated with `balantir-` class names in `frontend/src/styles.css`.

**Tech Stack:** React 19, TypeScript, Vite, static contract tests in `frontend/tests/ui-contract.mjs`, CSS.

---

## File Structure

- Create `frontend/src/components/BalantirDashboard.tsx`: static mock dashboard component with `onEnterInterface` callback.
- Modify `frontend/src/App.tsx`: import dashboard, add first-load state, render dashboard before existing app shell.
- Modify `frontend/src/styles.css`: add responsive sci-fi dashboard styles with `balantir-` prefix.
- Modify `frontend/tests/ui-contract.mjs`: add contract assertions for dashboard entry behavior and mock-only copy.

### Task 1: Contract Test For First-Load Dashboard

**Files:**
- Modify: `frontend/tests/ui-contract.mjs`
- Create later: `frontend/src/components/BalantirDashboard.tsx`
- Modify later: `frontend/src/App.tsx`

- [ ] **Step 1: Write the failing contract test**

Append these assertions to `frontend/tests/ui-contract.mjs`:

```js
const balantir = readFileSync(new URL('../src/components/BalantirDashboard.tsx', import.meta.url), 'utf8');

assert(app.includes('BalantirDashboard'), 'App should render the Balantir Surveillance dashboard first');
assert(app.includes('hasEnteredInterface'), 'App should track whether the user entered the real app interface');
assert(
  app.includes('setHasEnteredInterface(true)'),
  'App should expose a transition from the dashboard into the app interface',
);
assert(balantir.includes('BALANTIR SURVEILLANCE'), 'Dashboard should show the Balantir Surveillance text logo');
assert(balantir.includes('Enter App Interface'), 'Dashboard should provide an enter button for the real app interface');
assert(
  balantir.includes('simulated') || balantir.includes('synthetic') || balantir.includes('mock'),
  'Dashboard copy should clearly use fictional mock/simulated language',
);
```

- [ ] **Step 2: Run test to verify it fails**

Run:

```bash
cd frontend && npm test
```

Expected: FAIL because `frontend/src/components/BalantirDashboard.tsx` does not exist yet, or because the new strings are absent.

### Task 2: Dashboard Component And App Entry State

**Files:**
- Create: `frontend/src/components/BalantirDashboard.tsx`
- Modify: `frontend/src/App.tsx`

- [ ] **Step 1: Create the dashboard component**

Create `frontend/src/components/BalantirDashboard.tsx`:

```tsx
type BalantirDashboardProps = {
  onEnterInterface: () => void;
};

const watchlist = [
  ['SYN-042', 'synthetic portrait cluster', '87%'],
  ['NODE-17', 'simulated relay drift', '64%'],
  ['TRAIN-9', 'mock gallery anomaly', '51%'],
];

const activity = [
  'simulated intake channel normalized',
  'synthetic dossier cache warmed',
  'mock telemetry pulse reconciled',
  'demo-only analyst queue refreshed',
];

export function BalantirDashboard({ onEnterInterface }: BalantirDashboardProps) {
  return (
    <main className="balantir-shell">
      <section className="balantir-hero">
        <div className="balantir-brand">
          <span className="balantir-kicker">demo-only command fabric</span>
          <h1>BALANTIR SURVEILLANCE</h1>
          <p>
            Simulated watch operations for sketch retrieval training. All signals,
            entities, and confidence scores are mock data.
          </p>
        </div>
        <button className="balantir-enter" type="button" onClick={onEnterInterface}>
          Enter App Interface
        </button>
      </section>

      <section className="balantir-grid" aria-label="Mock surveillance dashboard">
        <article className="balantir-panel balantir-panel-wide">
          <div className="balantir-panel-header">
            <span>synthetic signal mesh</span>
            <strong>LIVE MOCK</strong>
          </div>
          <div className="balantir-map">
            <span className="balantir-node node-a" />
            <span className="balantir-node node-b" />
            <span className="balantir-node node-c" />
            <span className="balantir-node node-d" />
          </div>
        </article>

        <article className="balantir-panel">
          <div className="balantir-panel-header">
            <span>risk theater</span>
            <strong>00.73</strong>
          </div>
          <div className="balantir-bars">
            <span style={{ '--bar': '82%' } as React.CSSProperties} />
            <span style={{ '--bar': '48%' } as React.CSSProperties} />
            <span style={{ '--bar': '66%' } as React.CSSProperties} />
            <span style={{ '--bar': '34%' } as React.CSSProperties} />
          </div>
        </article>

        <article className="balantir-panel">
          <div className="balantir-panel-header">
            <span>synthetic watchlist</span>
            <strong>3</strong>
          </div>
          <ul className="balantir-list">
            {watchlist.map(([id, label, score]) => (
              <li key={id}>
                <span>{id}</span>
                <em>{label}</em>
                <strong>{score}</strong>
              </li>
            ))}
          </ul>
        </article>

        <article className="balantir-panel">
          <div className="balantir-panel-header">
            <span>analyst feed</span>
            <strong>SYNC</strong>
          </div>
          <ol className="balantir-feed">
            {activity.map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ol>
        </article>

        <article className="balantir-panel balantir-panel-tall">
          <div className="balantir-panel-header">
            <span>identity lattice</span>
            <strong>TRAINING</strong>
          </div>
          <div className="balantir-rings" />
        </article>
      </section>
    </main>
  );
}
```

- [ ] **Step 2: Wire the component into App**

Modify `frontend/src/App.tsx`:

```tsx
import { BalantirDashboard } from './components/BalantirDashboard';
```

Inside `App`, add:

```tsx
const [hasEnteredInterface, setHasEnteredInterface] = useState(false);
```

Before the existing `return`, add:

```tsx
if (!hasEnteredInterface) {
  return <BalantirDashboard onEnterInterface={() => setHasEnteredInterface(true)} />;
}
```

- [ ] **Step 3: Run test to verify it passes**

Run:

```bash
cd frontend && npm test
```

Expected: PASS.

### Task 3: Dashboard Styling

**Files:**
- Modify: `frontend/src/styles.css`

- [ ] **Step 1: Add isolated Balantir styles**

Add responsive styles for:

- `.balantir-shell`
- `.balantir-hero`
- `.balantir-brand`
- `.balantir-kicker`
- `.balantir-enter`
- `.balantir-grid`
- `.balantir-panel`
- `.balantir-panel-header`
- `.balantir-map`
- `.balantir-node`
- `.balantir-bars`
- `.balantir-list`
- `.balantir-feed`
- `.balantir-rings`

Use the existing CSS variables, dark console background, cyan lines, restrained red/yellow alerts, grid overlays, and responsive CSS grid. Keep cards at `8px` radius or less.

- [ ] **Step 2: Run build**

Run:

```bash
cd frontend && npm run build
```

Expected: PASS.

### Task 4: Final Verification

**Files:**
- Inspect: `frontend/src/App.tsx`
- Inspect: `frontend/src/components/BalantirDashboard.tsx`
- Inspect: `frontend/src/styles.css`
- Inspect: `frontend/tests/ui-contract.mjs`

- [ ] **Step 1: Run frontend contract tests**

Run:

```bash
cd frontend && npm test
```

Expected: PASS.

- [ ] **Step 2: Run production build**

Run:

```bash
cd frontend && npm run build
```

Expected: PASS.

- [ ] **Step 3: Check git diff**

Run:

```bash
git diff --stat
git status --short
```

Expected: new dashboard component plus scoped edits to app, styles, tests, spec, and plan.
