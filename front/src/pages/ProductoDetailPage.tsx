import { useParams, Link } from 'react-router-dom';
import { useQuery } from '@tanstack/react-query';
import { getProductoById } from '../api/productos';

export function ProductoDetailPage() {
  
  const { id } = useParams<{ id: string }>();

  const { data: producto, isLoading, isError } = useQuery({
    queryKey: ['productos', id],
    queryFn: () => getProductoById(Number(id)),
    enabled: !!id,
  });

  if (isLoading) return <p className="text-center p-8 text-gray-500">Cargando producto...</p>;
  if (isError || !producto) return <p className="text-center p-8 text-red-500">Producto no encontrado.</p>;

  return (
    <div className="max-w-2xl">
      <Link to="/productos" className="text-blue-600 hover:underline mb-4 inline-block">
        ← Volver a Productos
      </Link>

      <div className="bg-white rounded-lg shadow p-6 mt-2">
        <div className="flex justify-between items-start mb-4">
          <h1 className="text-2xl font-bold text-gray-800">{producto.nombre}</h1>
          {producto.disponible ? (
            <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full text-sm font-medium">Disponible</span>
          ) : (
            <span className="bg-gray-100 text-gray-500 px-3 py-1 rounded-full text-sm font-medium">No disponible</span>
          )}
        </div>

        <p className="text-gray-600 mb-6">{producto.descripcion}</p>

        <div className="grid grid-cols-2 gap-4 mb-6 p-4 bg-gray-50 rounded-lg">
          <div>
            <span className="text-xs text-gray-500 uppercase tracking-wide">Precio base</span>
            <p className="font-semibold text-gray-800 text-lg">${producto.precio_base}</p>
          </div>
          <div>
            <span className="text-xs text-gray-500 uppercase tracking-wide">Stock</span>
            <p className="font-semibold text-gray-800 text-lg">{producto.stock_cantidad} unidades</p>
          </div>
        </div>

        <div className="mb-4">
          <h3 className="font-semibold text-gray-700 mb-2">Categorías</h3>
          {producto.categorias.length === 0 ? (
            <p className="text-gray-400 text-sm">Sin categorías asignadas</p>
          ) : (
            <div className="flex flex-wrap gap-2">
              {producto.categorias.map((cat) => (
                <span
                  key={cat.id}
                  className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-sm font-medium"
                >
                  {cat.nombre}
                </span>
              ))}
            </div>
          )}
        </div>

        <div>
          <h3 className="font-semibold text-gray-700 mb-2">Ingredientes</h3>
          {producto.ingredientes.length === 0 ? (
            <p className="text-gray-400 text-sm">Sin ingredientes asignados</p>
          ) : (
            <div className="flex flex-wrap gap-2">
              {producto.ingredientes.map((ing) => (
                <span
                  key={ing.id}
                  className={`px-3 py-1 rounded-full text-sm font-medium ${
                    ing.es_alergeno
                      ? 'bg-red-100 text-red-700'
                      : 'bg-green-100 text-green-700'
                  }`}
                >
                  {ing.nombre} {ing.es_alergeno ? '⚠️' : ''}
                </span>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
