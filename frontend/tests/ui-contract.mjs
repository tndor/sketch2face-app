import { readFileSync } from 'node:fs';

const app = readFileSync(new URL('../src/App.tsx', import.meta.url), 'utf8');
const intake = readFileSync(new URL('../src/components/IntakePanel.tsx', import.meta.url), 'utf8');
const retrieval = readFileSync(new URL('../src/components/RetrievalMatrix.tsx', import.meta.url), 'utf8');

function assert(condition, message) {
  if (!condition) {
    throw new Error(message);
  }
}

assert(!app.includes('getSamples'), 'App should not load built-in sample sketches');
assert(!intake.includes('sample-grid'), 'IntakePanel should not render sample sketch buttons');
assert(intake.includes('Analyze'), 'IntakePanel should expose an Analyze button');
assert(app.includes('5000'), 'Retrieval should hold the analysis overlay for 5 seconds');
assert(app.includes('loadingAnimationEnabled'), 'App should track whether loading animation is enabled');
assert(
  app.includes('loadingAnimationEnabled ?') && app.includes('ANALYSIS_DURATION_MS'),
  'Retrieval delay should only run when loading animation is enabled',
);
assert(
  app.includes('loadingAnimationEnabled && showAnalysisOverlay'),
  'App should only show the cinematic overlay when loading animation is enabled',
);
assert(
  intake.includes('onLoadingAnimationChange') && intake.includes('Loading animation'),
  'IntakePanel should expose a loading animation switch',
);
assert(app.includes('AnalysisOverlay'), 'App should show a cinematic analysis overlay');
assert(!app.includes('ImageModal'), 'Candidate cards should not open a zoom image modal');
assert(!retrieval.includes('onPreview'), 'Candidate clicks should only select the dossier candidate');
