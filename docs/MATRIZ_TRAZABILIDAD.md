# Matriz de trazabilidad

| Caso de uso | WebApp | API | Base de datos | Contenedor |
|---|---|---|---|---|
| Registro, login y logout | Django Auth | No aplica | PostgreSQL Web | easykanban_web / easykanban_web_db |
| Ver y crear tableros | Dashboard Django | GET/POST /boards | PostgreSQL API | easykanban_api / easykanban_api_db |
| Eliminar tableros | Formulario Django | DELETE /boards/{id} | PostgreSQL API | easykanban_api / easykanban_api_db |
| Gestionar listas | Vista de tablero | POST /boards/{id}/lists, DELETE /lists/{id} | PostgreSQL API | easykanban_api / easykanban_api_db |
| Gestionar tarjetas | Vista de tablero | POST /lists/{id}/cards, PUT/DELETE /cards/{id} | PostgreSQL API | easykanban_api / easykanban_api_db |
| Mover tarjetas | Selector de lista | POST /cards/{id}/move | PostgreSQL API | easykanban_api / easykanban_api_db |
| Agregar miembros | Formulario del dueño | POST /boards/{id}/members | PostgreSQL API | easykanban_api / easykanban_api_db |
| Asignar tarjetas | Formulario de tarjeta | POST /cards/{id}/assign | PostgreSQL API | easykanban_api / easykanban_api_db |
