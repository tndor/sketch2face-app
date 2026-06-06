import type { RetrieveResponse } from '../types';

export function Timeline({ result, status }: { result: RetrieveResponse | null; status: string }) {
  const items = [
    ['Image Acquisition', status !== 'idle'],
    ['Standardization', Boolean(result?.timings_ms.preprocessing)],
    ['ResNet18 Projection', Boolean(result?.timings_ms.resnet18_projection)],
    ['Similarity Ranking', Boolean(result?.timings_ms.similarity_ranking)],
  ];
  return (
    <footer className="timeline">
      {items.map(([label, active]) => (
        <span className={active ? 'active' : ''} key={String(label)}>{label as string}</span>
      ))}
    </footer>
  );
}
