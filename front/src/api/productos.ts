import type { Producto, ProductoForm } from '../types';

const BASE = 'http://localhost:8000';

export const getProductos = async (): Promise<Producto[]> => {
  const res = await fetch(`${BASE}/productos/`);
  if (!res.ok) throw new Error('Error al obtener productos');
  return res.json();
};

export const getProductoById = async (id: number): Promise<Producto> => {
  const res = await fetch(`${BASE}/productos/${id}`);
  if (!res.ok) throw new Error('Error al obtener producto');
  return res.json();
};

export const createProducto = async (data: ProductoForm): Promise<Producto> => {
  const res = await fetch(`${BASE}/productos/`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Error al crear producto');
  return res.json();
};

export const updateProducto = async (
  id: number,
  data: Partial<ProductoForm>
): Promise<Producto> => {
  const res = await fetch(`${BASE}/productos/${id}`, {
    method: 'PATCH',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error('Error al actualizar producto');
  return res.json();
};

export const deleteProducto = async (id: number): Promise<void> => {
  const res = await fetch(`${BASE}/productos/${id}`, { method: 'DELETE' });
  if (!res.ok) throw new Error('Error al eliminar producto');
};
