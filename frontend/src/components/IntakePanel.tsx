import { Database, Upload } from 'lucide-react';
import type { GalleryInfo } from '../types';

type Props = {
  galleries: GalleryInfo[];
  gallery: string;
  originalPreview: string;
  activeMetric?: string;
  canAnalyze: boolean;
  isAnalyzing: boolean;
  onGalleryChange: (id: string) => void;
  onFile: (file: File) => void;
  onAnalyze: () => void;
};

export function IntakePanel({
  galleries,
  gallery,
  originalPreview,
  activeMetric,
  canAnalyze,
  isAnalyzing,
  onGalleryChange,
  onFile,
  onAnalyze,
}: Props) {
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
      <button className="analyze-button" disabled={!canAnalyze} onClick={onAnalyze}>
        {isAnalyzing ? 'Analyzing Query' : 'Analyze Query'}
      </button>
      {originalPreview && (
        <figure className="query-frame">
          <img className="query-preview" src={originalPreview} alt="Original query sketch" />
          <figcaption>Query Intake</figcaption>
        </figure>
      )}
    </section>
  );
}
