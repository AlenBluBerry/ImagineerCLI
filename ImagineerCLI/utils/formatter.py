"""
Rich UI formatter for beautiful terminal output.

All visual output goes through this module.
"""

from typing import Optional, List, Dict, Any
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.syntax import Syntax
from rich.progress import Progress, SpinnerColumn, TextColumn
from rich.text import Text
from rich.markdown import Markdown


console = Console()


class Colors:
    """ANSI color definitions."""
    SUCCESS = "green"
    WARNING = "yellow"
    ERROR = "red"
    INFO = "cyan"
    CREATIVE = "magenta"
    NEUTRAL = "white"


def splash() -> None:
    """Display the CLI splash screen."""
    splash_text = """
    ✨ [magenta bold]Creative AI CLI[/magenta bold] ✨
    
    [cyan]Terminal meets aesthetics[/cyan]
    [yellow]Powerful. Playful. Beautiful.[/yellow]
    """
    console.print(splash_text, justify="center")
    console.print()


def success(message: str, title: Optional[str] = None) -> None:
    """
    Display a success message.
    
    Args:
        message: The message to display
        title: Optional panel title
    """
    panel = Panel(
        message,
        title=title or "✨ Success",
        style=f"bold {Colors.SUCCESS}",
        expand=False
    )
    console.print(panel)


def error(message: str, title: Optional[str] = None) -> None:
    """
    Display an error message.
    
    Args:
        message: The error message
        title: Optional panel title
    """
    panel = Panel(
        message,
        title=title or "❌ Error",
        style=f"bold {Colors.ERROR}",
        expand=False
    )
    console.print(panel)


def warning(message: str, title: Optional[str] = None) -> None:
    """
    Display a warning message.
    
    Args:
        message: The warning message
        title: Optional panel title
    """
    panel = Panel(
        message,
        title=title or "⚠️  Warning",
        style=f"bold {Colors.WARNING}",
        expand=False
    )
    console.print(panel)


def info(message: str, title: Optional[str] = None) -> None:
    """
    Display an info message.
    
    Args:
        message: The info message
        title: Optional panel title
    """
    panel = Panel(
        message,
        title=title or "ℹ️  Info",
        style=f"bold {Colors.INFO}",
        expand=False
    )
    console.print(panel)


def output_panel(content: str, title: str = "Output", style: str = Colors.CREATIVE) -> None:
    """
    Display output in a styled panel.
    
    Args:
        content: The content to display
        title: Panel title
        style: Panel style
    """
    panel = Panel(
        content,
        title=f"✨ {title}",
        style=f"bold {style}",
        expand=False,
        padding=(1, 2)
    )
    console.print(panel)


def code_block(code: str, language: str = "python", title: Optional[str] = None) -> None:
    """
    Display code with syntax highlighting.
    
    Args:
        code: The code to display
        language: Programming language for syntax highlighting
        title: Optional title
    """
    syntax = Syntax(code, language, theme="monokai", line_numbers=False, word_wrap=True)
    panel = Panel(
        syntax,
        title=title or "📝 Code",
        style="bold cyan",
        expand=False
    )
    console.print(panel)


def table(headers: List[str], rows: List[List[str]], title: Optional[str] = None) -> None:
    """
    Display a formatted table.
    
    Args:
        headers: Column headers
        rows: Table rows
        title: Optional table title
    """
    t = Table(title=title, style="cyan")
    
    for header in headers:
        t.add_column(header, style="magenta")
    
    for row in rows:
        t.add_row(*row)
    
    console.print(t)


def prompt_input(message: str, default: Optional[str] = None) -> str:
    """
    Get user input with a styled prompt.
    
    Args:
        message: The prompt message
        default: Optional default value
        
    Returns:
        User input
    """
    prompt_text = f"[cyan]{message}[/cyan]"
    if default:
        prompt_text += f" [{Colors.NEUTRAL}]{default}[/{Colors.NEUTRAL}]"
    
    return console.input(prompt_text + " > ")


def spinner(message: str = "Loading..."):
    """
    Create a progress spinner context.
    
    Args:
        message: Status message
        
    Yields:
        Progress object
    """
    from contextlib import contextmanager
    
    @contextmanager
    def _spinner():
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task(f"[cyan]{message}[/cyan]", total=None)
            yield progress
    
    return _spinner()


def markdown(text: str) -> None:
    """
    Display markdown-formatted text.
    
    Args:
        text: Markdown text to display
    """
    md = Markdown(text)
    console.print(md)


def styled_output(data: Dict[str, Any], title: str = "Results") -> None:
    """
    Display structured data in a formatted output.
    
    Args:
        data: Dictionary of key-value pairs
        title: Output title
    """
    content_lines = []
    for key, value in data.items():
        content_lines.append(f"[magenta]{key}:[/magenta] {value}")
    
    content = "\n".join(content_lines)
    output_panel(content, title)
