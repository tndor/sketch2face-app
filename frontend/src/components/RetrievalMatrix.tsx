import type { Candidate, RetrieveResponse } from '../types';

type Props = {
  status: 'idle' | 'loading' | 'complete' | 'error';
  error: string;
  result: RetrieveResponse | null;
  onSelect: (candidate: Candidate) => void;
  onPreview: (candidate: Candidate) => void;
};

export function RetrievalMatrix({ status, error, result, onSelect, onPreview }: Props) {
  const skeletons = Array.from({ length: 8 }, (_, index) => index);

  return (
    <section className="retrieval-stage">
      <div className={`scan-core ${status}`}>
        <span>{status === 'loading' ? 'ResNet18 Projection Running' : 'Visual Similarity Matrix'}</span>
      </div>
      {error && <div className="error-panel">{error}</div>}
      <div className="candidate-grid">
        {status === 'loading' && skeletons.map((index) => (
          <div className="candidate-card candidate-skeleton" style={{ animationDelay: `${index * 70}ms` }} key={index}>
            <span className="rank">#{index + 1}</span>
            <span className="image-skeleton" />
            <strong>Encoding</strong>
            <span>Visual Similarity</span>
          </div>
        ))}
        {(result?.candidates ?? []).map((candidate, index) => (
          <button
            className="candidate-card"
            style={{ animationDelay: `${index * 90}ms` }}
            key={candidate.candidate_id}
            onClick={() => {
              onSelect(candidate);
              onPreview(candidate);
            }}
          >
            <span className="rank">#{candidate.rank}</span>
            <img src={candidate.image_url} alt={`Candidate ${candidate.candidate_id}`} />
            <strong>{candidate.candidate_id}</strong>
            <span>{candidate.visual_similarity.toFixed(3)} Visual Similarity</span>
          </button>
        ))}
      </div>
    </section>
  );
}
