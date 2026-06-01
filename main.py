import subprocess
from actions import (
    add_task,
    view_tasks,
    view_task_by_id,
    delete_task,
    toggle_task,
    update_task,
)

subprocess.call("clear")

while True:
    print("""
================ MENÚ ================
1) Ver mis tareas
2) Agregar una tarea
3) Ver una tarea por ID
4) Marcar tarea como completa/incompleta
5) Eliminar una tarea
6) Actualizar una tarea
7) Salir
    """)

    option = input("Ingresa una opción: ")

    if option == "1":
        view_tasks()
    elif option == "2":
        add_task()
    elif option == "3":
        view_task_by_id()
    elif option == "4":
        toggle_task()
    elif option == "5":
        delete_task()
    elif option == "6":
        update_task()
    elif option == "7":
        print("Saliendo...")
        break
    else:
        print(f"La opción: '{option}' no es valida")
