# Loading Animation Toggle Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a switch under `Analyze Query` that disables the cinematic loading animation and lets retrieval complete at normal backend speed.

**Architecture:** Keep ownership in `App`: it stores `loadingAnimationEnabled`, gates the artificial timer and overlay, and passes switch props to `IntakePanel`. `IntakePanel` renders the accessible switch. `ui-contract.mjs` verifies the wiring with source-level assertions, matching the existing test style.

**Tech Stack:** React 19, TypeScript, Vite, Node source contract test.

---

### Task 1: Contract Test

**Files:**
- Modify: `frontend/tests/ui-contract.mjs`

- [ ] **Step 1: Write the failing test**

Add assertions that require `loadingAnimationEnabled`, `onLoadingAnimationChange`, and conditional `ANALYSIS_DURATION_MS` use.

- [ ] **Step 2: Run test to verify it fails**

Run: `npm test --prefix frontend`

Expected: FAIL because `IntakePanel` does not yet expose the switch props or label.

### Task 2: Implement Toggle

**Files:**
- Modify: `frontend/src/App.tsx`
- Modify: `frontend/src/components/IntakePanel.tsx`
- Modify: `frontend/src/styles.css`

- [ ] **Step 1: Add app state**

Add `const [loadingAnimationEnabled, setLoadingAnimationEnabled] = useState(true);` in `App`.

- [ ] **Step 2: Gate the delay and overlay**

When loading animation is enabled, show `AnalysisOverlay` and wait for `ANALYSIS_DURATION_MS`. When disabled, skip both.

- [ ] **Step 3: Render switch in `IntakePanel`**

Add boolean and callback props, then render a small checkbox switch below the analyze button.

- [ ] **Step 4: Style switch**

Add compact styles that fit the existing console UI.

- [ ] **Step 5: Verify**

Run: `npm test --prefix frontend`

Expected: PASS.
