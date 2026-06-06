import type { GalleryInfo, RetrieveResponse } from './types';

export async function getGalleries(): Promise<{ default_gallery: string; galleries: GalleryInfo[] }> {
  const response = await fetch('/api/galleries');
  if (!response.ok) throw new Error('Unable to load galleries');
  return response.json();
}

export async function retrieveSketch(file: File, gallery: string, topK: number): Promise<RetrieveResponse> {
  const form = new FormData();
  form.append('file', file);
  form.append('gallery', gallery);
  form.append('top_k', String(topK));
  const response = await fetch('/api/retrieve', { method: 'POST', body: form });
  if (!response.ok) {
    const data = await response.json().catch(() => ({ detail: 'Retrieval failed' }));
    throw new Error(data.detail || 'Retrieval failed');
  }
  return response.json();
}
