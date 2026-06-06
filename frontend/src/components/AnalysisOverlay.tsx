import type { CSSProperties } from 'react';

const stages = [
  'Query raster normalized',
  'ResNet18 projection lock',
  '128D vector field mapped',
  'Cosine lattice sweep',
  'Candidate dossier assembly',
];

export function AnalysisOverlay() {
  return (
    <div className="analysis-overlay" role="status" aria-live="polite">
      <div className="analysis-modal">
        <div className="vector-orbit" aria-hidden="true">
          {Array.from({ length: 18 }, (_, index) => (
            <span key={index} style={{ '--i': index } as CSSProperties} />
          ))}
        </div>
        <div className="analysis-copy">
          <span className="eyebrow">Vector Search Active</span>
          <h2>Mapping facial similarity manifold</h2>
        </div>
        <div className="vector-grid" aria-hidden="true">
          {Array.from({ length: 64 }, (_, index) => (
            <span key={index} style={{ animationDelay: `${(index % 16) * 90}ms` }} />
          ))}
        </div>
        <div className="analysis-stages">
          {stages.map((stage, index) => (
            <span key={stage} style={{ animationDelay: `${index * 760}ms` }}>
              {stage}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
}
