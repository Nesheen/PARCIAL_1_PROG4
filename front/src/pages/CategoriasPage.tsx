import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import type { Categoria, CategoriaForm } from '../types';
import { getCategorias, createCategoria, updateCategoria, deleteCategoria } from '../api/categorias';
import { Modal } from '../components/Modal';

export function CategoriasPage() {
  const queryClient = useQueryClient();


  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editItem, setEditItem] = useState<Categoria | null>(null);
  const [form, setForm] = useState<CategoriaForm>({ nombre: '', descripcion: '' });

  const { data: categorias = [], isLoading } = useQuery({
    queryKey: ['categorias'],
    queryFn: getCategorias,
  });

 
  const createMutation = useMutation({
    mutationFn: createCategoria,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['categorias'] });
      handleClose();
    },
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: Partial<CategoriaForm> }) =>
      updateCategoria(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['categorias'] });
      handleClose();
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteCategoria,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['categorias'] });
    },
  });


  const handleOpenCreate = () => {
    setEditItem(null);
    setForm({ nombre: '', descripcion: '' });
    setIsModalOpen(true);
  };

  const handleOpenEdit = (item: Categoria) => {
    setEditItem(item);
    setForm({ nombre: item.nombre, descripcion: item.descripcion });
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
        <h1 className="text-2xl font-bold text-gray-800">Categorías</h1>
        <button
          onClick={handleOpenCreate}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 font-medium"
        >
          + Nueva Categoría
        </button>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-50 border-b border-gray-200">
            <tr>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">ID</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Nombre</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Descripción</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {categorias.map((cat) => (
              <tr key={cat.id} className="border-b border-gray-100 hover:bg-gray-50">
                <td className="px-4 py-3 text-gray-500 text-sm">{cat.id}</td>
                <td className="px-4 py-3 font-medium text-gray-800">{cat.nombre}</td>
                <td className="px-4 py-3 text-gray-600 text-sm">{cat.descripcion}</td>
                <td className="px-4 py-3 flex gap-2">
                  <button
                    onClick={() => handleOpenEdit(cat)}
                    className="bg-yellow-400 hover:bg-yellow-500 text-white px-3 py-1 rounded text-sm font-medium"
                  >
                    Editar
                  </button>
                  <button
                    onClick={() => deleteMutation.mutate(cat.id)}
                    className="bg-red-500 hover:bg-red-600 text-white px-3 py-1 rounded text-sm font-medium"
                  >
                    Eliminar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {categorias.length === 0 && (
          <p className="text-center p-8 text-gray-400">No hay categorías registradas.</p>
        )}
      </div>

      <Modal
        isOpen={isModalOpen}
        title={editItem ? 'Editar Categoría' : 'Nueva Categoría'}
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
              placeholder="Ej: Pizzas"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Descripción</label>
            <textarea
              value={form.descripcion}
              onChange={(e) => setForm({ ...form, descripcion: e.target.value })}
              rows={3}
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="Descripción de la categoría"
            />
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
