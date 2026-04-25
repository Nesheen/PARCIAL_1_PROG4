import type { Ingrediente, IngredienteForm } from '../types';

const BASE = 'http://localhost:8000';

export const getIngredientes = async (): Promise<Ingrediente[]> => {
  const res = await fetch(`${BASE}/ingredientes/`);
  if (!res.ok) throw new Error('Error al obtener ingredientes');
  return res.json();
};

export const getIngredienteById = async (id: number): Promise<Ingrediente> => {
  const res = await fetch(`${BASE}/ingredientes/${id}`);
  if (!res.ok) throw new Error('Error al obtener ingrediente');
  return res.json();
};

export const createIngrediente = async (data: IngredienteForm): Promise<Ingrediente> => {
  const res = await fetch(`${BASE}/ingredientes/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Error al crear ingrediente');
  return res.json();
};

export const updateIngrediente = async (
  id: number,
  data: Partial<IngredienteForm>
): Promise<Ingrediente> => {
  const res = await fetch(`${BASE}/ingredientes/${id}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Error al actualizar ingrediente');
  return res.json();
};

export const deleteIngrediente = async (id: number): Promise<void> => {
  const res = await fetch(`${BASE}/ingredientes/${id}`, { method: 'DELETE' });
  if (!res.ok) throw new Error('Error al eliminar ingrediente');
};
