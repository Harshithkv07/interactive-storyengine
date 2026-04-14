"""
main.py — The Meridian Bank Siege
===================================
Entry point. Splash screen → case briefing → run_game().
All output via rich Console. No plain print() anywhere.
"""

import time

from rich.console  import Console
from rich.panel    import Panel
from rich.table    import Table
from rich.text     import Text
from rich.progress import Progress, BarColumn, TextColumn
from rich.rule     import Rule
from rich.align    import Align
from rich          import box

console = Console()


# ------------------------------------------------------------------ #
#  Splash Screen                                                       #
# ------------------------------------------------------------------ #

def _splash() -> None:
    console.clear()
    console.print()

    # ── Title panel ──────────────────────────────────────────────── #
    title = Text(justify="center")
    title.append("THE MERIDIAN BANK SIEGE\n", style="bold red")
    title.append(
        "A Hostage Negotiation  ·  Interactive Story Engine",
        style="italic dim white",
    )
    console.print(
        Panel(
            Align.center(title, vertical="middle"),
            border_style="bold red",
            padding=(2, 8),
            subtitle="[dim]Powered by Claude claude-sonnet-4-6  ·  DSA Project[/dim]",
        )
    )
    console.print()

    # ── DSA structures table ─────────────────────────────────────── #
    table = Table(
        title="[bold cyan]Data Structures Used[/bold cyan]",
        box=box.ROUNDED,
        border_style="cyan",
        header_style="bold cyan",
        show_lines=True,
        min_width=74,
    )
    table.add_column("Structure",  style="bold white",  justify="center", min_width=14)
    table.add_column("File",       style="dim cyan",    justify="left",   min_width=30)
    table.add_column("Role",       style="dim white",   justify="left")

    table.add_row(
        "🌳 Binary Tree",
        "/dsa_structures/binary_tree.py",
        "Scene decision branching",
    )
    table.add_row(
        "📦 Stack",
        "/dsa_structures/stack.py",
        "Journey history & undo",
    )
    table.add_row(
        "🔗 Linked List",
        "/dsa_structures/linked_list.py",
        "Hostage priority chain",
    )
    table.add_row(
        "🗺  Dir. Graph",
        "/dsa_structures/directed_graph.py",
        "Full story map & pathfinding",
    )
    console.print(Align.center(table))
    console.print()

    # ── Animated progress bar ─────────────────────────────────────── #
    console.print(Rule("[dim red]Crisis Hotline[/dim red]"))
    console.print()
    with Progress(
        TextColumn("  [bold yellow]{task.description}[/bold yellow]"),
        BarColumn(bar_width=38, style="yellow", complete_style="red"),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console,
        transient=False,
    ) as progress:
        task = progress.add_task("Connecting to crisis line...", total=100)
        for _ in range(100):
            time.sleep(0.015)
            progress.advance(task, 1)

    console.print()
    console.print(Align.center(Text("▶  LINE OPEN", style="bold red")))
    console.print()
    time.sleep(0.6)


# ------------------------------------------------------------------ #
#  Case Briefing                                                       #
# ------------------------------------------------------------------ #

def _briefing() -> None:
    briefing_text = (
        "Meridian City Bank. 09:14 AM.\n\n"
        "A masked gunman known only as [bold red]Ghost[/bold red] has taken "
        "[bold]6 hostages[/bold] after a robbery gone wrong.\n"
        "Ex-military profile. Motive unknown.\n"
        "Corrupt bank manager [bold]Richard Frost[/bold] is among the hostages.\n\n"
        "You are [bold cyan]Detective Ava Reyes[/bold cyan].\n"
        "The phone inside the bank is ringing."
    )
    console.print(
        Panel(
            Text.from_markup(briefing_text, justify="left"),
            title="[bold red]CASE BRIEFING[/bold red]",
            border_style="red",
            padding=(1, 4),
        )
    )
    console.print()
    time.sleep(2)


# ------------------------------------------------------------------ #
#  Entry Point                                                         #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    from engine.game_engine import run_game

    _splash()
    _briefing()
    run_game()
