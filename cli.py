"""Terminal CLI client for Todo API."""

import typer
import httpx
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from typing import Optional

# Initialize CLI app and console
app = typer.Typer(
    name="todo",
    help="📝 Terminal Todo Manager - Manage your tasks from the command line!"
)
console = Console()

# API base URL
API_URL = "http://localhost:8000"


def get_client():
    """Get HTTP client."""
    return httpx.Client(base_url=API_URL, timeout=10.0)


@app.command("add")
def add_todo(
    title: str = typer.Argument(..., help="Title of the todo"),
    description: Optional[str] = typer.Option(None, "--desc", "-d", help="Description")
):
    """➕ Add a new todo."""
    try:
        with get_client() as client:
            response = client.post("/todos", json={
                "title": title,
                "description": description
            })
            response.raise_for_status()
            todo = response.json()
            
            console.print(Panel(
                f"[green]✓ Created:[/green] {todo['title']}\n"
                f"[dim]ID: {todo['id']}[/dim]",
                title="Todo Added",
                border_style="green"
            ))
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]❌ Error: {e.response.json().get('detail', str(e))}[/red]")
        raise typer.Exit(1)


@app.command("list")
def list_todos(
    all: bool = typer.Option(False, "--all", "-a", help="Show all todos"),
    pending: bool = typer.Option(False, "--pending", "-p", help="Show only pending"),
    done: bool = typer.Option(False, "--done", "-d", help="Show only completed")
):
    """📋 List all todos."""
    try:
        with get_client() as client:
            params = {}
            if pending:
                params["completed"] = False
            elif done:
                params["completed"] = True
            
            response = client.get("/todos", params=params)
            response.raise_for_status()
            todos = response.json()
            
            if not todos:
                console.print(Panel(
                    "[dim]No todos found. Add one with:[/dim]\n"
                    "[cyan]python cli.py add \"Your task\"[/cyan]",
                    title="Empty",
                    border_style="yellow"
                ))
                return
            
            # Create table
            table = Table(
                title="📝 Your Todos",
                box=box.ROUNDED,
                header_style="bold cyan"
            )
            table.add_column("ID", style="dim", width=4)
            table.add_column("Status", width=6, justify="center")
            table.add_column("Title", style="bold")
            table.add_column("Description", style="dim")
            
            for todo in todos:
                status = "[green]✓[/green]" if todo["completed"] else "[yellow]○[/yellow]"
                table.add_row(
                    str(todo["id"]),
                    status,
                    todo["title"],
                    todo["description"] or "-"
                )
            
            console.print(table)
            
            # Summary
            total = len(todos)
            completed = sum(1 for t in todos if t["completed"])
            console.print(f"\n[dim]Total: {total} | Done: {completed} | Pending: {total - completed}[/dim]")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)


@app.command("done")
def mark_done(
    todo_id: int = typer.Argument(..., help="ID of the todo to mark as done")
):
    """✅ Mark a todo as completed."""
    try:
        with get_client() as client:
            response = client.put(f"/todos/{todo_id}", json={"completed": True})
            response.raise_for_status()
            todo = response.json()
            
            console.print(f"[green]✓ Completed:[/green] {todo['title']}")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]❌ Error: {e.response.json().get('detail', str(e))}[/red]")
        raise typer.Exit(1)


@app.command("undone")
def mark_undone(
    todo_id: int = typer.Argument(..., help="ID of the todo to mark as pending")
):
    """🔄 Mark a todo as pending."""
    try:
        with get_client() as client:
            response = client.put(f"/todos/{todo_id}", json={"completed": False})
            response.raise_for_status()
            todo = response.json()
            
            console.print(f"[yellow]○ Pending:[/yellow] {todo['title']}")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]❌ Error: {e.response.json().get('detail', str(e))}[/red]")
        raise typer.Exit(1)


@app.command("toggle")
def toggle_todo(
    todo_id: int = typer.Argument(..., help="ID of the todo to toggle")
):
    """🔀 Toggle todo completion status."""
    try:
        with get_client() as client:
            response = client.patch(f"/todos/{todo_id}/toggle")
            response.raise_for_status()
            todo = response.json()
            
            if todo["completed"]:
                console.print(f"[green]✓ Completed:[/green] {todo['title']}")
            else:
                console.print(f"[yellow]○ Pending:[/yellow] {todo['title']}")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]❌ Error: {e.response.json().get('detail', str(e))}[/red]")
        raise typer.Exit(1)


@app.command("update")
def update_todo(
    todo_id: int = typer.Argument(..., help="ID of the todo to update"),
    title: Optional[str] = typer.Option(None, "--title", "-t", help="New title"),
    description: Optional[str] = typer.Option(None, "--desc", "-d", help="New description")
):
    """✏️ Update a todo."""
    if not title and not description:
        console.print("[yellow]⚠️ Provide --title or --desc to update[/yellow]")
        raise typer.Exit(1)
    
    try:
        with get_client() as client:
            update_data = {}
            if title:
                update_data["title"] = title
            if description:
                update_data["description"] = description
            
            response = client.put(f"/todos/{todo_id}", json=update_data)
            response.raise_for_status()
            todo = response.json()
            
            console.print(f"[blue]✏️ Updated:[/blue] {todo['title']}")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]❌ Error: {e.response.json().get('detail', str(e))}[/red]")
        raise typer.Exit(1)


@app.command("delete")
def delete_todo(
    todo_id: int = typer.Argument(..., help="ID of the todo to delete"),
    force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation")
):
    """🗑️ Delete a todo."""
    try:
        with get_client() as client:
            # Get todo first to show title
            get_response = client.get(f"/todos/{todo_id}")
            get_response.raise_for_status()
            todo = get_response.json()
            
            if not force:
                confirm = typer.confirm(f"Delete '{todo['title']}'?")
                if not confirm:
                    console.print("[dim]Cancelled[/dim]")
                    return
            
            response = client.delete(f"/todos/{todo_id}")
            response.raise_for_status()
            
            console.print(f"[red]🗑️ Deleted:[/red] {todo['title']}")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)
    except httpx.HTTPStatusError as e:
        console.print(f"[red]❌ Error: {e.response.json().get('detail', str(e))}[/red]")
        raise typer.Exit(1)


@app.command("clear")
def clear_completed(
    force: bool = typer.Option(False, "--force", "-f", help="Skip confirmation")
):
    """🧹 Delete all completed todos."""
    try:
        with get_client() as client:
            # Get completed todos
            response = client.get("/todos", params={"completed": True})
            response.raise_for_status()
            todos = response.json()
            
            if not todos:
                console.print("[dim]No completed todos to clear[/dim]")
                return
            
            if not force:
                confirm = typer.confirm(f"Delete {len(todos)} completed todo(s)?")
                if not confirm:
                    console.print("[dim]Cancelled[/dim]")
                    return
            
            # Delete each completed todo
            for todo in todos:
                client.delete(f"/todos/{todo['id']}")
            
            console.print(f"[green]🧹 Cleared {len(todos)} completed todo(s)[/green]")
            
    except httpx.ConnectError:
        console.print("[red]❌ Error: Cannot connect to API. Is the server running?[/red]")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
