
Gestor de Tareas
=================

Descripción
-----------

Pequeña aplicación de consola para gestionar una lista de tareas usando MySQL como almacenamiento. Proporciona un menú interactivo con opciones para ver, agregar, actualizar, marcar como completada y eliminar tareas.

Características
- Interfaz de consola enriquecida con `rich`.
- CRUD básico para tareas (crear, leer, actualizar, eliminar).
- Persistencia en MySQL (la base de datos y la tabla se crean automáticamente al iniciar).

Requisitos
- Python 3.8+
- Docker y Docker Compose (opcional, recomendado para ejecutar MySQL)
- Dependencias Python (ver `requirements.txt`)

Instalación y ejecución

1) Clonar el repositorio

	git clone <repo-url>
	cd task_list

2) (Opcional) Levantar MySQL con Docker Compose

	- Crea un archivo `.env` en la raíz con las variables de entorno necesarias. Ejemplo mínimo:

	  MYSQL_HOST=127.0.0.1
	  MYSQL_PORT=3306
	  MYSQL_USER=root
	  MYSQL_PASSWORD=secret

	- Levanta el servicio:

	  docker compose up -d

3) Instalar dependencias Python

	python -m pip install -r requirements.txt

4) Ejecutar la aplicación

	python main.py

Uso

Al ejecutar `main.py` verás un menú con las siguientes opciones:

- `1` Ver mis tareas
- `2` Agregar una tarea
- `3` Marcar tarea (Completa/Incompleta)
- `4` Ver una tarea por ID
- `5` Eliminar una tarea
- `6` Actualizar una tarea
- `7` Salir

Notas sobre la base de datos
- La conexión y la creación inicial de la base de datos se gestiona en `connection.py`.
- La base de datos usada por defecto es `list` y la tabla principal es `task` con los campos `id`, `name`, `is_completed`, `created_at`.

Estructura del proyecto

- `main.py`: Interfaz de usuario (menú) y bucle principal.
- `actions.py`: Funciones para listar, agregar, actualizar, borrar y ver tareas.
- `connection.py`: Inicialización de la conexión a MySQL y creación de la base de datos/tabla.
- `compose.yml`: Definición de servicio MySQL para desarrollo con Docker Compose.
- `requirements.txt`: Dependencias Python necesarias.

Buenas prácticas y recomendaciones
- Asegúrate de configurar correctamente el archivo `.env` antes de levantar el contenedor MySQL.
- Para entornos de producción no usar contraseñas en texto plano y configurar un usuario y permisos adecuados.

Contribuciones
- Si quieres mejorar el proyecto, abre un pull request con tus cambios o sugiere mejoras mediante issues.

Licencia
- Añade aquí la licencia del proyecto si aplica.
