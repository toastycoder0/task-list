from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.table import Table
from actions import (
    view_tasks,
    add_task,
    toggle_task,
    view_task_by_id,
    delete_task,
    update_task,
)
from connection import db

console = Console()

while True:
    console.clear()
    print("\n" * 2)

    menu_title = Panel(
        Align.center("[bold magenta]GESTOR DE TAREAS[/bold magenta]"),
        border_style="bright_blue",
        expand=False,
        width=46,
    )

    table = Table(show_header=False, box=None, width=40)
    table.add_row("[bold cyan]1)[/bold cyan] Ver mis tareas")
    table.add_row("[bold cyan]2)[/bold cyan] Agregar una tarea")
    table.add_row("[bold cyan]3)[/bold cyan] Marcar tarea (Completa/Incompleta)")
    table.add_row("[bold cyan]4)[/bold cyan] Ver una tarea por posición")
    table.add_row("[bold cyan]5)[/bold cyan] Eliminar una tarea")
    table.add_row("[bold cyan]6)[/bold cyan] Actualizar una tarea")
    table.add_row("[bold red]7)[/bold red] Salir")

    menu_options = Panel(table, border_style="gray50", expand=False)

    console.print(Align.center(menu_title))
    console.print(Align.center(menu_options))
    print("\n")

    option = input(" " * (console.width // 2 - 11) + "Ingresa una opción: ").strip()

    if option == "1":
        view_tasks()
    elif option == "2":
        add_task()
    elif option == "3":
        toggle_task()
    elif option == "4":
        view_task_by_id()
    elif option == "5":
        delete_task()
    elif option == "6":
        update_task()
    elif option == "7":
        console.clear()
        print("\n" * 2)
        console.print(
            Align.center("[bold yellow]¡Hasta luego! Vuelve pronto.[/bold yellow]")
        )
        print("\n")
        db.close()
        break
    else:
        print("\n")
        console.print(
            Align.center(f"[bold red]La opción '{option}' no es válida.[/bold red]")
        )
        print("\n")
        console.print(Align.center("[bold red]Cerrando el programa...[/bold red]"))
        console.print(
            Align.center(
                "[blink bold yellow][ Presiona ENTER para salir ][/blink bold yellow]"
            )
        )
        print("\n")
        db.close()
        input()
        break

