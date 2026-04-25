Lista de Verificación del Proyecto Integrador
Backend (FastAPI + SQLModel)
● [v] Entorno: Uso de .venv, requirements.txt y FastAPI funcionando en modo dev.
● [v] Modelado: Tablas creadas con SQLModel incluyendo relaciones Relationship (1:N y N:N).
● [v] Validación: Uso de Annotated, Query y Path para reglas de negocio (ej. longitudes, rangos).
● [v] CRUD Persistente: Endpoints funcionales para Crear, Leer, Actualizar y Borrar en PostgreSQL.
● [v] Seguridad de Datos: Implementación de response_model para no filtrar datos sensibles o innecesarios.
● [v] Estructura: Código organizado por módulos (routers, schemas, services, models, uow).
Frontend (React + TypeScript + Tailwind)
● [v] Setup: Proyecto creado con Vite + TS y estructura de carpetas limpia.
● [v] Componentes: Uso de componentes funcionales y Props debidamente tipadas con interfaces.
● [v] Estilos: Interfaz construida íntegramente con clases de utilidad de Tailwind CSS 4.
● [v] Navegación: Configuración de react-router-dom con al menos una ruta dinámica (ej. /detalle/:id).
● [v] Estado Local: Uso de useState para el manejo de formularios o UI interactiva.
Integración y Server State
● [v] Lectura (useQuery): Listados y detalles consumiendo datos reales de la API.
● [v] Escritura (useMutation): Formularios que envían datos al backend con éxito.
● [v] Sincronización: Uso de invalidateQueries para refrescar la UI automáticamente tras un cambio.
● [v] Feedback: Gestión visual de estados de "Cargando..." y "Error" en las peticiones.
3
TECNICATURA UNIVERSITARIA
EN PROGRAMACIÓN
A DISTANCIA
Video de Presentación
● [ ] Duración: El video dura 15 minutos o menos.
● [ ] Audio/Video: La voz es clara y la resolución de pantalla permite leer el código.
● [ ] Demo: Se muestra el flujo completo desde la creación hasta la persistencia en la DB.