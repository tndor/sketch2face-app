export function ImageModal({ src, label, onClose }: { src: string; label: string; onClose: () => void }) {
  return (
    <button className="image-modal" onClick={onClose} aria-label="Close image preview">
      <img src={src} alt={label} />
    </button>
  );
}
