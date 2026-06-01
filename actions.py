import subprocess
from connection import db
from typing import cast

cursor = db.cursor(dictionary=True, buffered=True)


def view_tasks():
    subprocess.call("clear")
    cursor.execute("SELECT id, name, is_completed FROM task")
    rows = cast(list[dict], cursor.fetchall())

    if not rows:
        print("\n--- No hay tareas en la lista ---")
        return

    print("\n================ LISTA DE TAREAS ================")
    for row in rows:
        status = "[✔]" if row["is_completed"] else "[ ]"
        print(f"ID: {row['id']} | {status} {row['name']}")
    print("=================================================")


def add_task():
    subprocess.call("clear")
    task_name = input("Escribe el nombre de la nueva tarea: ").strip()

    if not task_name:
        print("\nEl nombre de la tarea no puede estar vacío.")
        return

    cursor.execute("INSERT INTO task (name) VALUES (%s)", (task_name,))
    db.commit()
    print(f"\nTarea '{task_name}' agregada correctamente.")


def toggle_task():
    subprocess.call("clear")
    task_id = input("Ingresa el ID de la tarea a completar/incompletar: ")

    cursor.execute("SELECT id, name, is_completed FROM task WHERE id = %s", (task_id,))
    row = cast(dict, cursor.fetchone())

    if not row:
        print("\nNo se encontró ninguna tarea con ese ID.")
        return

    new_status = not row["is_completed"]
    cursor.execute(
        "UPDATE task SET is_completed = %s WHERE id = %s", (new_status, task_id)
    )
    db.commit()

    status_text = "Completada" if new_status else "Incompleta"
    print(f"\nTarea '{row['name']}' marcada como {status_text}.")


def view_task_by_id():
    subprocess.call("clear")
    task_id = input("Ingresa el ID de la tarea que quieres ver: ")

    cursor.execute(
        "SELECT id, name, is_completed, created_at FROM task WHERE id = %s", (task_id,)
    )
    row = cast(dict, cursor.fetchone())

    if row:
        status = "Completada" if row["is_completed"] else "Pendiente"
        print("\n--- DETALLE DE LA TAREA ---")
        print(f"ID: {row['id']}")
        print(f"Nombre: {row['name']}")
        print(f"Estado: {status}")
        print(f"Fecha de creación: {row['created_at']}")
        print("---------------------------")
    else:
        print("\nTarea no encontrada.")


def delete_task():
    subprocess.call("clear")
    task_id = input("Ingresa el ID de la tarea a eliminar: ")

    cursor.execute("SELECT id FROM task WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row:
        cursor.execute("DELETE FROM task WHERE id = %s", (task_id,))
        db.commit()
        print(f"\nTarea con ID {task_id} eliminada exitosamente.")
    else:
        print("\nNo se encontró ninguna tarea con ese ID.")


def update_task():
    subprocess.call("clear")
    task_id = input("Ingresa el ID de la tarea que quieres editar: ")

    cursor.execute("SELECT id FROM task WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row:
        new_name = input("Ingresa el nuevo nombre de la tarea: ").strip()
        if new_name:
            cursor.execute(
                "UPDATE task SET name = %s WHERE id = %s", (new_name, task_id)
            )
            db.commit()
            print(f"\nTarea ID {task_id} modificada con éxito.")
        else:
            print("\nEl nombre no puede estar vacío.")
    else:
        print("\nNo se encontró ninguna tarea con ese ID.")

