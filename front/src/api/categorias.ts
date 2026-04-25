import type { Categoria, CategoriaForm } from '../types';

const BASE = 'http://localhost:8000';

export const getCategorias = async (): Promise<Categoria[]> => {
  const res = await fetch(`${BASE}/categorias/`);
  if (!res.ok) throw new Error('Error al obtener categorías');
  return res.json();
};

export const getCategoriaById = async (id: number): Promise<Categoria> => {
  const res = await fetch(`${BASE}/categorias/${id}`);
  if (!res.ok) throw new Error('Error al obtener categoría');
  return res.json();
};

export const createCategoria = async (data: CategoriaForm): Promise<Categoria> => {
  const res = await fetch(`${BASE}/categorias/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Error al crear categoría');
  return res.json();
};

export const updateCategoria = async (
  id: number,
  data: Partial<CategoriaForm>
): Promise<Categoria> => {
  const res = await fetch(`${BASE}/categorias/${id}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Error al actualizar categoría');
  return res.json();
};

export const deleteCategoria = async (id: number): Promise<void> => {
  const res = await fetch(`${BASE}/categorias/${id}`, { method: 'DELETE' });
  if (!res.ok) throw new Error('Error al eliminar categoría');
};
