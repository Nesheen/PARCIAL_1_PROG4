import { useState } from 'react';
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import type { Ingrediente, IngredienteForm } from '../types';
import { getIngredientes, createIngrediente, updateIngrediente, deleteIngrediente } from '../api/ingredientes';
import { Modal } from '../components/Modal';

export function IngredientesPage() {
  const queryClient = useQueryClient();

  const [isModalOpen, setIsModalOpen] = useState(false);
  const [editItem, setEditItem] = useState<Ingrediente | null>(null);
  const [form, setForm] = useState<IngredienteForm>({
    nombre: '',
    descripcion: '',
    es_alergeno: false,
  });

  const { data: ingredientes = [], isLoading } = useQuery({
    queryKey: ['ingredientes'],
    queryFn: getIngredientes,
  });

  const createMutation = useMutation({
    mutationFn: createIngrediente,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ingredientes'] });
      handleClose();
    },
  });

  const updateMutation = useMutation({
    mutationFn: ({ id, data }: { id: number; data: Partial<IngredienteForm> }) =>
      updateIngrediente(id, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ingredientes'] });
      handleClose();
    },
  });

  const deleteMutation = useMutation({
    mutationFn: deleteIngrediente,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['ingredientes'] });
    },
  });

  const handleOpenCreate = () => {
    setEditItem(null);
    setForm({ nombre: '', descripcion: '', es_alergeno: false });
    setIsModalOpen(true);
  };

  const handleOpenEdit = (item: Ingrediente) => {
    setEditItem(item);
    setForm({ nombre: item.nombre, descripcion: item.descripcion, es_alergeno: item.es_alergeno });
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
        <h1 className="text-2xl font-bold text-gray-800">Ingredientes</h1>
        <button
          onClick={handleOpenCreate}
          className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 font-medium"
        >
          + Nuevo Ingrediente
        </button>
      </div>

      <div className="bg-white rounded-lg shadow overflow-hidden">
        <table className="w-full">
          <thead className="bg-gray-50 border-b border-gray-200">
            <tr>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">ID</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Nombre</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Descripción</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Alérgeno</th>
              <th className="text-left px-4 py-3 text-gray-500 font-medium text-sm">Acciones</th>
            </tr>
          </thead>
          <tbody>
            {ingredientes.map((ing) => (
              <tr key={ing.id} className="border-b border-gray-100 hover:bg-gray-50">
                <td className="px-4 py-3 text-gray-500 text-sm">{ing.id}</td>
                <td className="px-4 py-3 font-medium text-gray-800">{ing.nombre}</td>
                <td className="px-4 py-3 text-gray-600 text-sm">{ing.descripcion}</td>
                <td className="px-4 py-3">
                  {ing.es_alergeno ? (
                    <span className="bg-red-100 text-red-700 px-2 py-1 rounded text-xs font-medium">
                      ⚠️ Sí
                    </span>
                  ) : (
                    <span className="bg-green-100 text-green-700 px-2 py-1 rounded text-xs font-medium">
                      No
                    </span>
                  )}
                </td>
                <td className="px-4 py-3 flex gap-2">
                  <button
                    onClick={() => handleOpenEdit(ing)}
                    className="bg-yellow-400 hover:bg-yellow-500 text-white px-3 py-1 rounded text-sm font-medium"
                  >
                    Editar
                  </button>
                  <button
                    onClick={() => deleteMutation.mutate(ing.id)}
                    className="bg-red-500 hover:bg-red-600 text-white px-3 py-1 rounded text-sm font-medium"
                  >
                    Eliminar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {ingredientes.length === 0 && (
          <p className="text-center p-8 text-gray-400">No hay ingredientes registrados.</p>
        )}
      </div>

      <Modal
        isOpen={isModalOpen}
        title={editItem ? 'Editar Ingrediente' : 'Nuevo Ingrediente'}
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
              placeholder="Ej: Tomate"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Descripción</label>
            <textarea
              value={form.descripcion}
              onChange={(e) => setForm({ ...form, descripcion: e.target.value })}
              rows={3}
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
          <div className="flex items-center gap-2">
            <input
              type="checkbox"
              id="es_alergeno"
              checked={form.es_alergeno}
              onChange={(e) => setForm({ ...form, es_alergeno: e.target.checked })}
              className="w-4 h-4 accent-blue-600"
            />
            <label htmlFor="es_alergeno" className="text-sm font-medium text-gray-700">
              Es alérgeno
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
