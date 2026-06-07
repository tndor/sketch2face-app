import { useEffect, useMemo, useState } from 'react';
import { getGalleries, retrieveSketch } from './api';
import type { Candidate, GalleryInfo, RetrieveResponse } from './types';
import { IntakePanel } from './components/IntakePanel';
import { RetrievalMatrix } from './components/RetrievalMatrix';
import { DossierPanel } from './components/DossierPanel';
import { Timeline } from './components/Timeline';
import { AnalysisOverlay } from './components/AnalysisOverlay';

const ANALYSIS_DURATION_MS = 5000;

export function App() {
  const [galleries, setGalleries] = useState<GalleryInfo[]>([]);
  const [gallery, setGallery] = useState('fei_controlled_orientation_13');
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [originalPreview, setOriginalPreview] = useState<string>('');
  const [result, setResult] = useState<RetrieveResponse | null>(null);
  const [selectedCandidate, setSelectedCandidate] = useState<Candidate | null>(null);
  const [showAnalysisOverlay, setShowAnalysisOverlay] = useState(false);
  const [loadingAnimationEnabled, setLoadingAnimationEnabled] = useState(true);
  const [status, setStatus] = useState<'idle' | 'loading' | 'complete' | 'error'>('idle');
  const [error, setError] = useState('');

  useEffect(() => {
    getGalleries().then((data) => {
      setGalleries(data.galleries);
      setGallery(data.default_gallery);
    }).catch((err) => setError(err.message));
  }, []);

  const activeGallery = useMemo(
    () => galleries.find((item) => item.id === gallery),
    [galleries, gallery],
  );

  async function runRetrieval() {
    if (!selectedFile) {
      setError('Upload a query sketch before analysis.');
      return;
    }
    setStatus('loading');
    setShowAnalysisOverlay(loadingAnimationEnabled);
    setError('');
    setResult(null);
    setSelectedCandidate(null);
    try {
      const response = loadingAnimationEnabled ? (await Promise.all([
        retrieveSketch(selectedFile, gallery, 8),
        new Promise((resolve) => window.setTimeout(resolve, ANALYSIS_DURATION_MS)),
      ]))[0] : await retrieveSketch(selectedFile, gallery, 8);
      setResult(response);
      setSelectedCandidate(response.candidates[0] ?? null);
      setStatus('complete');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Retrieval failed');
      setStatus('error');
    } finally {
      setShowAnalysisOverlay(false);
    }
  }

  function handleFile(file: File) {
    setSelectedFile(file);
    setOriginalPreview(URL.createObjectURL(file));
    setResult(null);
    setSelectedCandidate(null);
    setStatus('idle');
    setError('');
  }

  return (
    <main className="console-shell">
      <IntakePanel
        galleries={galleries}
        gallery={gallery}
        originalPreview={originalPreview}
        activeMetric={activeGallery?.metric_summary}
        canAnalyze={Boolean(selectedFile) && status !== 'loading'}
        isAnalyzing={status === 'loading'}
        loadingAnimationEnabled={loadingAnimationEnabled}
        onGalleryChange={setGallery}
        onFile={handleFile}
        onAnalyze={runRetrieval}
        onLoadingAnimationChange={setLoadingAnimationEnabled}
      />
      <RetrievalMatrix
        status={status}
        error={error}
        result={result}
        onSelect={setSelectedCandidate}
      />
      <DossierPanel candidate={selectedCandidate} result={result} />
      <Timeline result={result} status={status} />
      {loadingAnimationEnabled && showAnalysisOverlay && <AnalysisOverlay />}
    </main>
  );
}
