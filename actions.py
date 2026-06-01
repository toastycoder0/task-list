from connection import db
from typing import cast
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.table import Table

console = Console()
cursor = db.cursor(dictionary=True, buffered=True)


def get_header(title: str):
    console.clear()
    print("\n" * 2)
    panel = Panel(
        Align.center(f"[bold cyan]{title}[/bold cyan]"),
        border_style="bright_blue",
        expand=True,
    )
    console.print(panel)
    print("\n")


def print_centered(text: str, style: str = "white"):
    console.print(Align.center(f"[{style}]{text}[/{style}]"))


def pause_screen():
    print("\n")
    print_centered("[ Presiona ENTER para continuar ]", style="blink bold yellow")
    input()


def view_tasks():
    get_header("MIS TAREAS")
    cursor.execute("SELECT id, name, is_completed FROM task")
    rows = cast(list[dict], cursor.fetchall())

    if not rows:
        print_centered("--- No hay tareas en la lista ---", style="bold red")
        pause_screen()
        return

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("ID", justify="center", style="dim")
    table.add_column("Estado", justify="center")
    table.add_column("Tarea", justify="left")

    for row in rows:
        status = "[green]✔[/green]" if row["is_completed"] else "[red] [/red]"
        table.add_row(str(row["id"]), status, row["name"])

    console.print(Align.center(table))
    pause_screen()


def add_task():
    get_header("AGREGAR NUEVA TAREA")
    print_centered("Escribe el nombre de la tarea abajo:", style="dim")
    print("\n")

    task_name = input(" > ").strip()

    if not task_name:
        print_centered(
            "\nEl nombre de la tarea no puede estar vacío.", style="bold red"
        )
        pause_screen()
        return

    cursor.execute("INSERT INTO task (name) VALUES (%s)", (task_name,))
    db.commit()

    print_centered(
        f"\nTarea '[bold green]{task_name}[/bold green]' agregada correctamente.",
        style="green",
    )
    pause_screen()


def toggle_task():
    get_header("CAMBIAR ESTADO DE TAREA")
    print_centered("Ingresa el ID de la tarea abajo:", style="dim")
    print("\n")

    task_id = input(" > ")

    cursor.execute("SELECT id, name, is_completed FROM task WHERE id = %s", (task_id,))
    row = cast(dict, cursor.fetchone())

    if not row:
        print_centered("\nNo se encontró ninguna tarea con ese ID.", style="bold red")
        pause_screen()
        return

    new_status = not row["is_completed"]
    cursor.execute(
        "UPDATE task SET is_completed = %s WHERE id = %s", (new_status, task_id)
    )
    db.commit()

    status_text = "[green]Completada[/green]" if new_status else "[red]Incompleta[/red]"
    print_centered(f"\nTarea '{row['name']}' marcada como {status_text}.")
    pause_screen()


def view_task_by_id():
    get_header("DETALLE DE LA TAREA")
    print_centered("Ingresa el ID de la tarea a consultar abajo:", style="dim")
    print("\n")

    task_id = input(" > ")

    cursor.execute(
        "SELECT id, name, is_completed, created_at FROM task WHERE id = %s",
        (task_id,),
    )
    row = cast(dict, cursor.fetchone())

    if row:
        status = (
            "[green]Completada[/green]"
            if row["is_completed"]
            else "[yellow]Pendiente[/yellow]"
        )

        table = Table(show_header=False, box=None)
        table.add_row("[bold]ID:[/bold]", str(row["id"]))
        table.add_row("[bold]Nombre:[/bold]", row["name"])
        table.add_row("[bold]Estado:[/bold]", status)
        table.add_row("[bold]Creada el:[/bold]", str(row["created_at"]))

        panel_detail = Panel(table, title="Datos", border_style="gray50", expand=False)
        console.print(Align.center(panel_detail))
    else:
        print_centered("\nTarea no encontrada.", style="bold red")

    pause_screen()


def delete_task():
    get_header("ELIMINAR TAREA")
    print_centered("Ingresa el ID de la tarea a eliminar abajo:", style="dim")
    print("\n")

    task_id = input(" > ")

    cursor.execute("SELECT id FROM task WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row:
        cursor.execute("DELETE FROM task WHERE id = %s", (task_id,))
        db.commit()
        print_centered(
            f"\nTarea con ID {task_id} eliminada exitosamente.", style="green"
        )
    else:
        print_centered("\nNo se encontró ninguna tarea con ese ID.", style="bold red")

    pause_screen()


def update_task():
    get_header("EDITAR TAREA")
    print_centered("Ingresa el ID de la tarea a editar abajo:", style="dim")
    print("\n")

    task_id = input(" > ")

    cursor.execute("SELECT id FROM task WHERE id = %s", (task_id,))
    row = cursor.fetchone()

    if row:
        print_centered("\nIngresa el nuevo nombre de la tarea abajo:", style="dim")
        print("\n")
        new_name = input(" > ").strip()

        if new_name:
            cursor.execute(
                "UPDATE task SET name = %s WHERE id = %s", (new_name, task_id)
            )
            db.commit()
            print_centered(f"\nTarea ID {task_id} modificada con éxito.", style="green")
        else:
            print_centered("\nEl nombre no puede estar vacío.", style="bold red")
    else:
        print_centered("\nNo se encontró ninguna tarea con ese ID.", style="bold red")

    pause_screen()

