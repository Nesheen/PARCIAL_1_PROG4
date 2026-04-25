# Guión de presentación — Frontend Parcial Prog4
## Basado en ProductosPage | Duración: 5 minutos

---

**[0:00 — Introducción y arranque de la app]**

El frontend está construido con Vite, React y TypeScript, y usa TanStack Query para el manejo de datos y react-router-dom para la navegación.

Todo arranca en `main.tsx`. Lo que hace es tomar el div vacío del `index.html` y montar la aplicación de React adentro. A partir de ese momento el navegador nunca vuelve a recargar la página — React controla el DOM directamente. Esto es una SPA, Single Page Application.

En este mismo archivo está la configuración de TanStack Query. Se crea una única instancia de `QueryClient`, que es el motor de caché, y se envuelve toda la app con `QueryClientProvider`. Esto hace que cualquier componente pueda usar `useQuery` y `useMutation` sin recibir nada como prop.

---

**[1:00 — Tipos TypeScript y capa de API]**

En `types/index.ts` definimos la forma de los datos. Para Producto tenemos dos interfaces.

`Producto` representa lo que devuelve el backend: tiene `id`, `precio_base`, `stock_cantidad`, `disponible`, y los arrays `categorias` e `ingredientes` que reflejan las relaciones N:N.

`ProductoForm` es solo lo que el usuario ingresa en el formulario — sin `id`, sin timestamps. Cuando creamos un producto mandamos un `ProductoForm`. Cuando mostramos datos en la tabla trabajamos con `Producto`. TypeScript nos obliga a no mezclarlos.

En `api/productos.ts` están las funciones que hablan con el backend. Todas siguen el mismo patrón: hacen el fetch, verifican que la respuesta sea correcta, y devuelven los datos. `createProducto` usa POST con el body en JSON. `updateProducto` usa PATCH con `Partial<ProductoForm>`, un utilitario de TypeScript que hace todos los campos opcionales porque en un PATCH no es necesario mandar todo.

---

**[2:00 — Modal y Routing]**

En `components/Modal.tsx` está el modal reutilizable que usan las tres páginas. Tiene Props tipadas con una interface:

`isOpen` para saber si se muestra, `title` para el encabezado, `onClose` como función que ejecuta quien lo usa, y `children` que es el formulario específico de cada página. Si `isOpen` es false, el componente devuelve null y no renderiza nada.

En `AppRouter.tsx` está la navegación. El navbar usa `NavLink`, que detecta si la ruta actual coincide y aplica estilos distintos: el link activo se ve subrayado, los demás en gris. La ruta más importante para esta página es `/productos/:id` — el `:id` es un parámetro dinámico que puede ser cualquier número, y su valor queda disponible dentro del componente con el hook `useParams`.

---

**[3:00 — ProductosPage: estado y useQuery]**

Ahora sí, entramos en `ProductosPage`, que es donde se junta todo lo que vimos antes.

Lo primero que hace la página es declarar tres estados con `useState`. Uno para saber si el modal está abierto o cerrado. Otro llamado `editItem` que guarda el producto que estamos editando — si está en null, significa que el usuario quiere crear uno nuevo; si tiene un producto adentro, significa que está editando uno existente. Y un tercero llamado `form` que va guardando lo que el usuario escribe en cada campo del formulario.

Después, para traer la lista de productos del backend, usamos `useQuery`. Básicamente le decimos: "cada vez que este componente se muestre, andá a buscar los productos". Mientras espera la respuesta, `isLoading` es verdadero y mostramos el texto "Cargando..." en pantalla. Cuando llegan los datos, se guardan en la caché con la clave `'productos'` — esa clave es importante, la vamos a usar después.

---

**[4:00 — useMutation, el modal en dos modos y la tabla]**

Para crear, editar y eliminar productos usamos `useMutation` — uno por cada operación. Lo interesante es lo que pasa cuando el backend responde bien: primero llamamos a `invalidateQueries` con la misma clave `'productos'` que usamos antes. Eso le avisa a `useQuery` que los datos que tiene guardados ya están desactualizados, y React los vuelve a buscar solo — la tabla se actualiza automáticamente sin que el usuario tenga que hacer nada. Después de eso, cerramos el modal.

El modal tiene dos modos y el truco está en `editItem`. Cuando el usuario toca "Nuevo Producto", limpiamos `editItem` y vaciamos el formulario. Cuando toca "Editar" en una fila, cargamos ese producto en `editItem` y llenamos el formulario con sus datos actuales para que el usuario los vea y los pueda modificar. Cuando el usuario toca guardar, miramos si `editItem` tiene algo: si tiene, editamos; si no, creamos. Es un solo formulario y un solo botón que se comportan distinto según el contexto.

Por último, en la tabla cada fila tiene un botón "Ver" que es un `Link` de react-router-dom que lleva a `/productos/:id` con el id de ese producto. No recarga la página, simplemente navega. Y el título del modal cambia solo — si hay `editItem` dice "Editar Producto", si no dice "Nuevo Producto".

---

**[5:00 — Fin]**
