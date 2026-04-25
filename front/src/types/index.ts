
export interface Categoria {
  id: number;
  nombre: string;
  descripcion: string;
  imagen_url: string | null;
  parent_id: number | null;
  created_at: string;
  updated_at: string;
}

export interface CategoriaForm {
  nombre: string;
  descripcion: string;
  imagen_url?: string;
  parent_id?: number | null;
}


export interface Ingrediente {
  id: number;
  nombre: string;
  descripcion: string;
  es_alergeno: boolean;
  created_at: string;
  updated_at: string;
}

export interface IngredienteForm {
  nombre: string;
  descripcion: string;
  es_alergeno: boolean;
}


export interface Producto {
  id: number;
  nombre: string;
  descripcion: string;
  precio_base: number;
  imagenes_url: string | null;
  stock_cantidad: number;
  disponible: boolean;
  created_at: string;
  updated_at: string;
  categorias: Categoria[];
  ingredientes: Ingrediente[];
}

export interface ProductoForm {
  nombre: string;
  descripcion: string;
  precio_base: number;
  imagenes_url?: string;
  stock_cantidad: number;
  disponible: boolean;
}
