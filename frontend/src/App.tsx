import { useEffect, useMemo, useState } from 'react';
import { getGalleries, getSamples, retrieveSketch } from './api';
import type { Candidate, GalleryInfo, RetrieveResponse, SampleSketch } from './types';
import { IntakePanel } from './components/IntakePanel';
import { RetrievalMatrix } from './components/RetrievalMatrix';
import { DossierPanel } from './components/DossierPanel';
import { Timeline } from './components/Timeline';
import { ImageModal } from './components/ImageModal';

export function App() {
  const [galleries, setGalleries] = useState<GalleryInfo[]>([]);
  const [gallery, setGallery] = useState('fei_controlled_orientation_13');
  const [samples, setSamples] = useState<SampleSketch[]>([]);
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [originalPreview, setOriginalPreview] = useState<string>('');
  const [result, setResult] = useState<RetrieveResponse | null>(null);
  const [selectedCandidate, setSelectedCandidate] = useState<Candidate | null>(null);
  const [modalCandidate, setModalCandidate] = useState<Candidate | null>(null);
  const [status, setStatus] = useState<'idle' | 'loading' | 'complete' | 'error'>('idle');
  const [error, setError] = useState('');

  useEffect(() => {
    getGalleries().then((data) => {
      setGalleries(data.galleries);
      setGallery(data.default_gallery);
    }).catch((err) => setError(err.message));
  }, []);

  useEffect(() => {
    getSamples(gallery).then(setSamples).catch(() => setSamples([]));
  }, [gallery]);

  const activeGallery = useMemo(
    () => galleries.find((item) => item.id === gallery),
    [galleries, gallery],
  );

  async function runRetrieval(file: File) {
    setStatus('loading');
    setError('');
    setResult(null);
    setSelectedCandidate(null);
    setModalCandidate(null);
    try {
      const response = await retrieveSketch(file, gallery, 8);
      setResult(response);
      setSelectedCandidate(response.candidates[0] ?? null);
      setStatus('complete');
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Retrieval failed');
      setStatus('error');
    }
  }

  function handleFile(file: File) {
    setSelectedFile(file);
    setOriginalPreview(URL.createObjectURL(file));
    void runRetrieval(file);
  }

  return (
    <main className="console-shell">
      <IntakePanel
        galleries={galleries}
        gallery={gallery}
        samples={samples}
        originalPreview={originalPreview}
        activeMetric={activeGallery?.metric_summary}
        onGalleryChange={setGallery}
        onFile={handleFile}
      />
      <RetrievalMatrix
        status={status}
        error={error}
        result={result}
        onSelect={setSelectedCandidate}
        onPreview={setModalCandidate}
      />
      <DossierPanel candidate={selectedCandidate} result={result} />
      <Timeline result={result} status={status} />
      {modalCandidate && (
        <ImageModal
          src={modalCandidate.image_url}
          label={`Candidate ${modalCandidate.candidate_id}`}
          onClose={() => setModalCandidate(null)}
        />
      )}
    </main>
  );
}
