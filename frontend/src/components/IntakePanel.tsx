import { Database, Upload } from 'lucide-react';
import type { GalleryInfo, SampleSketch } from '../types';

type Props = {
  galleries: GalleryInfo[];
  gallery: string;
  samples: SampleSketch[];
  originalPreview: string;
  activeMetric?: string;
  onGalleryChange: (id: string) => void;
  onFile: (file: File) => void;
};

export function IntakePanel({ galleries, gallery, samples, originalPreview, activeMetric, onGalleryChange, onFile }: Props) {
  return (
    <section className="intake-panel">
      <div className="brand-block">
        <span className="eyebrow">Academic Context Only</span>
        <h1>Sketch2Face Nexus</h1>
      </div>
      <label className="field-label">
        <Database size={16} /> Gallery
      </label>
      <select value={gallery} onChange={(event) => onGalleryChange(event.target.value)}>
        {galleries.map((item) => (
          <option key={item.id} value={item.id}>{item.label}</option>
        ))}
      </select>
      {activeMetric && <p className="metric-summary">{activeMetric}</p>}
      <label className="upload-zone">
        <input
          type="file"
          accept="image/*"
          onChange={(event) => {
            const file = event.target.files?.[0];
            if (file) onFile(file);
          }}
        />
        <Upload size={20} />
        <span>Upload Query Sketch</span>
      </label>
      <div className="sample-grid">
        {samples.slice(0, 6).map((sample) => (
          <button key={sample.id} onClick={async () => {
            const blob = await fetch(sample.image_url).then((response) => response.blob());
            onFile(new File([blob], `${sample.id}.png`, { type: 'image/png' }));
          }}>
            <img src={sample.image_url} alt={`Sample ${sample.id}`} />
          </button>
        ))}
      </div>
      {originalPreview && (
        <figure className="query-frame">
          <img className="query-preview" src={originalPreview} alt="Original query sketch" />
          <figcaption>Query Intake</figcaption>
        </figure>
      )}
    </section>
  );
}
