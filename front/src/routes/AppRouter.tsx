import { BrowserRouter, Routes, Route, Navigate, NavLink } from 'react-router-dom';
import { CategoriasPage } from '../pages/CategoriasPage';
import { IngredientesPage } from '../pages/IngredientesPage';
import { ProductosPage } from '../pages/ProductosPage';
import { ProductoDetailPage } from '../pages/ProductoDetailPage';

export function AppRouter() {
  return (
    <BrowserRouter>
      
      <nav className="bg-gray-800 text-white px-6 py-4 flex items-center gap-6 shadow">
        <span className="font-bold text-lg text-white mr-4">🍕 Parcial Prog4</span>

        
        <NavLink
          to="/categorias"
          className={({ isActive }) =>
            isActive ? 'text-white font-semibold underline' : 'text-gray-300 hover:text-white'
          }
        >
          Categorías
        </NavLink>

        <NavLink
          to="/ingredientes"
          className={({ isActive }) =>
            isActive ? 'text-white font-semibold underline' : 'text-gray-300 hover:text-white'
          }
        >
          Ingredientes
        </NavLink>

        <NavLink
          to="/productos"
          className={({ isActive }) =>
            isActive ? 'text-white font-semibold underline' : 'text-gray-300 hover:text-white'
          }
        >
          Productos
        </NavLink>
      </nav>

      
      <main className="p-6 max-w-5xl mx-auto w-full">
        <Routes>
          
          <Route path="/" element={<Navigate to="/categorias" replace />} />

          <Route path="/categorias" element={<CategoriasPage />} />
          <Route path="/ingredientes" element={<IngredientesPage />} />
          <Route path="/productos" element={<ProductosPage />} />

          
          <Route path="/productos/:id" element={<ProductoDetailPage />} />
        </Routes>
      </main>
    </BrowserRouter>
  );
}
