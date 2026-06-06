import type { Candidate, RetrieveResponse } from '../types';

type Props = {
  candidate: Candidate | null;
  result: RetrieveResponse | null;
};

export function DossierPanel({ candidate, result }: Props) {
  return (
    <aside className="dossier-panel">
      <h2>Candidate Dossier</h2>
      {candidate ? (
        <>
          <img src={candidate.image_url} alt={`Candidate ${candidate.candidate_id}`} />
          <dl>
            <dt>Candidate ID</dt>
            <dd>{candidate.candidate_id}</dd>
            <dt>Retrieval Rank</dt>
            <dd>{candidate.rank}</dd>
            <dt>Visual Similarity</dt>
            <dd>{candidate.visual_similarity.toFixed(4)}</dd>
          </dl>
        </>
      ) : (
        <p>No candidate selected.</p>
      )}
      <div className="governance">
        {(result?.governance ?? ['Academic Context Only', 'Human Review Required']).map((item) => (
          <span key={item}>{item}</span>
        ))}
      </div>
    </aside>
  );
}
