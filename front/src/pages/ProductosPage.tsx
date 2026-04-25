import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import type { Producto, ProductoForm } from '../types';
import { getProductos, createProducto, updateProducto, deleteProducto } from '../api/productos';
import { Modal } from '../components/Modal';

export function ProductosPage() {
  const queryClient = useQueryClient();

  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editItem, setEditItem] = useState<Producto | null>(null);
  const [form, setForm] = useState<ProductoForm>({
    nombre: '',
    descripcion: '',
    precio_base: 0,
    stock_cantidad: 0,
    disponible: true,
  });

  const { data: productos = [], isLoading } = useQuery({
    queryKey: ['productos'],
    queryFn: getProductos,
  });

  const createMutation = useMutation({
    mutationFn: createProducto,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['productos'] });
      handleClose();
    },
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: Partial<ProductoForm> }) =>
      updateProducto(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['productos'] });
      handleClose();
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteProducto,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['productos'] });
    },
  });

  const handleOpenCreate = () => {
    setEditItem(null);
    setForm({ nombre: '', descripcion: '', precio_base: 0, stock_cantidad: 0, disponible: true });
    setIsModalOpen(true);
  };

  const handleOpenEdit = (item: Producto) => {
    setEditItem(item);
    setForm({
      nombre: item.nombre,
      descripcion: item.descripcion,
      precio_base: item.precio_base,
      stock_cantidad: item.stock_cantidad,
      disponible: item.disponible,
    });
    setIsModalOpen(true);
  };

  const handleClose = () => {
    setIsModalOpen(false);
    setEditItem(null);
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (editItem) {
      updateMutation.mutate({ id: editItem.id, data: form });
    } else {
      createMutation.mutate(form);
    }
  };

  if (isLoading) return <p className="text-center p-8 text-gray-500">Cargando...</p>;

  return (
    <div>
      <div className="flex justify-between items-center mb-6">
        <h1 className="text-2xl font-bold text-gray-800">Productos</h1>
        <button
          onClick={handleOpenCreate}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 font-medium"
        >
          + Nuevo Producto
        </button>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-50 border-b border-gray-200">
            <tr>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">ID</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Nombre</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Precio</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Stock</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Disponible</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {productos.map((prod) => (
              <tr key={prod.id} className="border-b border-gray-100 hover:bg-gray-50">
                <td className="px-4 py-3 text-gray-500 text-sm">{prod.id}</td>
                <td className="px-4 py-3 font-medium text-gray-800">{prod.nombre}</td>
                <td className="px-4 py-3 text-gray-600">${prod.precio_base}</td>
                <td className="px-4 py-3 text-gray-600">{prod.stock_cantidad}</td>
                <td className="px-4 py-3">
                  {prod.disponible ? (
                    <span className="bg-green-100 text-green-700 px-2 py-1 rounded text-xs font-medium">Sí</span>
                  ) : (
                    <span className="bg-gray-100 text-gray-500 px-2 py-1 rounded text-xs font-medium">No</span>
                  )}
                </td>
                <td className="px-4 py-3 flex gap-2">
                  <Link
                    to={`/productos/${prod.id}`}
                    className="bg-blue-100 hover:bg-blue-200 text-blue-700 px-3 py-1 rounded text-sm font-medium"
                  >
                    Ver
                  </Link>
                  <button
                    onClick={() => handleOpenEdit(prod)}
                    className="bg-yellow-400 hover:bg-yellow-500 text-white px-3 py-1 rounded text-sm font-medium"
                  >
                    Editar
                  </button>
                  <button
                    onClick={() => deleteMutation.mutate(prod.id)}
                    className="bg-red-500 hover:bg-red-600 text-white px-3 py-1 rounded text-sm font-medium"
                  >
                    Eliminar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {productos.length === 0 && (
          <p className="text-center p-8 text-gray-400">No hay productos registrados.</p>
        )}
      </div>

      <Modal
        isOpen={isModalOpen}
        title={editItem ? 'Editar Producto' : 'Nuevo Producto'}
        onClose={handleClose}
      >
        <form onSubmit={handleSubmit} className="flex flex-col gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Nombre *</label>
            <input
              type="text"
              required
              value={form.nombre}
              onChange={(e) => setForm({ ...form, nombre: e.target.value })}
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="Ej: Pizza napolitana"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Descripción</label>
            <textarea
              value={form.descripcion}
              onChange={(e) => setForm({ ...form, descripcion: e.target.value })}
              rows={2}
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Precio base *</label>
              <input
                type="number"
                required
                min={0}
                step={0.01}
                value={form.precio_base}
                onChange={(e) => setForm({ ...form, precio_base: parseFloat(e.target.value) })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Stock *</label>
              <input
                type="number"
                required
                min={0}
                value={form.stock_cantidad}
                onChange={(e) => setForm({ ...form, stock_cantidad: parseInt(e.target.value) })}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>
          <div className="flex items-center gap-2">
            <input
              type="checkbox"
              id="disponible"
              checked={form.disponible}
              onChange={(e) => setForm({ ...form, disponible: e.target.checked })}
              className="w-4 h-4 accent-blue-600"
            />
            <label htmlFor="disponible" className="text-sm font-medium text-gray-700">
              Disponible
            </label>
          </div>
          <div className="flex justify-end gap-2 pt-2">
            <button
              type="button"
              onClick={handleClose}
              className="px-4 py-2 border border-gray-300 rounded-lg text-gray-600 hover:bg-gray-50"
            >
              Cancelar
            </button>
            <button
              type="submit"
              disabled={createMutation.isPending || updateMutation.isPending}
              className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50"
            >
              {editItem ? 'Guardar cambios' : 'Crear'}
            </button>
          </div>
        </form>
      </Modal>
    </div>
  );
}
