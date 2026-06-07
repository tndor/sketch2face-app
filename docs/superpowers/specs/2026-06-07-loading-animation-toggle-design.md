# Loading Animation Toggle Design

## Summary

Add a compact switch under the `Analyze Query` button so presenters can choose between the current cinematic retrieval sequence and the real retrieval speed.

## Behavior

- The switch defaults on and preserves the current 5 second analysis overlay delay.
- When switched off, `runRetrieval()` calls the backend normally without the artificial delay and without showing `AnalysisOverlay`.
- The analyze button and retrieval status still protect against double-submission while the backend request is in flight.
- The setting is session-local React state only. It does not persist to storage.

## UI

The control lives in `IntakePanel` directly below the analyze button. It is a small accessible checkbox switch with concise text: `Loading animation`. The switch remains usable except while analysis is running.

## Testing

Update the existing frontend UI contract test to require:

- `IntakePanel` exposes a loading animation switch.
- `App` conditionally uses `ANALYSIS_DURATION_MS`.
- `App` only renders `AnalysisOverlay` while the loading animation setting is enabled.
