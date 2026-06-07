# Balantir Surveillance Dashboard Design

## Goal

Add a first-load mock sci-fi surveillance dashboard called Balantir Surveillance that looks cinematic and dense, then lets the user enter the existing Sketch2Face app interface with one clear button.

## Scope

This feature is frontend-only. It does not add routing, backend calls, persistence, real surveillance behavior, or real identity tracking. All dashboard data is static mock content and should read as simulated software theater.

## User Experience

On initial page load, the user sees a full-viewport Balantir Surveillance command center. The screen uses the existing dark console language, but expands it into many panels: a text logo, system status strip, mock telemetry, network grid, analyst feed, synthetic watchlist, map-like signal panel, and fake risk or confidence readouts.

A primary button labeled `Enter App Interface` switches the view to the current sketch retrieval interface in-place. The existing app behavior remains unchanged after entry: gallery loading, upload, analysis, candidate selection, dossier, timeline, and loading animation toggle continue to work as they do now.

## Visual Direction

The dashboard should feel like a sci-fi surveillance dashboard with many panels. It should be dense, angular, high-contrast, and operational. Labels should use clearly mock language such as simulated nodes, dummy confidence, synthetic watchlist, training relay, and demo-only system state.

The screen should avoid claiming real surveillance capability. It can look ominous and dramatic, but it must remain fictional.

## Architecture

Create a focused `BalantirDashboard` React component that renders the static mock dashboard and accepts an `onEnterInterface` callback. `App.tsx` owns a `hasEnteredInterface` state flag and renders the dashboard until the user presses the enter button. Existing app state remains inside `App.tsx` and is not initialized differently.

Styles live in `frontend/src/styles.css` alongside the existing console styles. New class names use a `balantir-` prefix to keep the visual layer isolated.

## Testing

Extend `frontend/tests/ui-contract.mjs` to assert that:

- `App.tsx` imports and renders `BalantirDashboard`.
- `App.tsx` tracks first-load entry state.
- `BalantirDashboard.tsx` contains the `BALANTIR SURVEILLANCE` logo text.
- `BalantirDashboard.tsx` exposes an `Enter App Interface` button.
- Dashboard copy includes mock/simulated language.

Run `npm test` and `npm run build` from `frontend`.

## Spec Review

No placeholders remain. The scope is a single frontend entry dashboard, the transition behavior is explicit, and all mock-data language is constrained to static fictional content.
