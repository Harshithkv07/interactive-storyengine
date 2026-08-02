"""
main.py — The Meridian Bank Siege
===================================
Entry point. Splash screen, case briefing, DSA overview, then launch.
"""

import time
from rich.console import Console
from rich.panel   import Panel
from rich.table   import Table
from rich.rule    import Rule
from rich.text    import Text
from rich         import box
from rich.live    import Live
from rich.spinner import Spinner
from rich.prompt  import Prompt

console = Console()


def splash() -> None:
    console.clear()
    console.print()
    console.print(Panel(
        Text.assemble(
            ("\n  THE MERIDIAN BANK SIEGE\n", "bold red"),
            ("  ─────────────────────────────────────────────────\n", "dim red"),
            ("  A Crisis Negotiation  ·  Interactive Story Engine\n\n", "white"),
            ("  You are Detective Ava Reyes.\n", "italic white"),
            ("  The hostage line opens in thirty seconds.\n", "italic white"),
            ("  Choose carefully. Every word is a decision.\n\n", "italic dim"),
        ),
        border_style="bold red",
        padding=(0, 2),
    ))
    console.print()


def dsa_briefing() -> None:
    console.print(Rule("[bold yellow]DSA STRUCTURES IN USE[/bold yellow]", style="yellow"))
    console.print()

    t = Table(box=box.ROUNDED, border_style="yellow", header_style="bold yellow",
              show_lines=True)
    t.add_column("Structure",    min_width=18)
    t.add_column("Role",         min_width=32)
    t.add_column("Key Operation",min_width=30)

    t.add_row(
        "[bold cyan]Binary Tree[/bold cyan]",
        "Stores all 25 story scenes as nodes",
        "find(scene_id) — pre-order traversal",
    )
    t.add_row(
        "[bold green]Stack[/bold green]",
        "Records every decision in LIFO order",
        "push() each turn  ·  pop() to undo",
    )
    t.add_row(
        "[bold magenta]Linked List[/bold magenta]",
        "Holds 6 hostages in release-priority order",
        "release_next() removes HEAD",
    )
    t.add_row(
        "[bold yellow]Directed Graph[/bold yellow]",
        "Maps every scene transition + trust delta",
        "get_choices()  ·  has_path() BFS",
    )
    console.print(t)
    console.print()


def case_briefing() -> None:
    console.print(Rule("[bold red]CASE BRIEFING[/bold red]", style="red"))
    console.print()
    console.print(Panel(
        Text.assemble(
            ("INCIDENT:  ", "bold red"), ("Meridian City Bank takeover — 14:07 today\n", "white"),
            ("SUSPECT:   ", "bold red"), ("Marcus Webb ('Ghost') — ex-special forces, two tours\n", "white"),
            ("MOTIVE:    ", "bold red"), ("Exposing fraud that destroyed his father's pension\n", "white"),
            ("HOSTAGES:  ", "bold red"), ("6 confirmed — including your nephew, age 9\n", "white"),
            ("COMPLICATION: ", "bold red"), ("Suspect carries a dead man's switch — USB device\n", "white"),
            ("           ", "dim"),      ("that uploads 4.1GB of criminal evidence if he\n", "white"),
            ("           ", "dim"),      ("is killed, arrested, or loses consciousness.\n", "white"),
            ("\nINTELLIGENCE NOTE: ", "bold yellow"),
            ("Ghost has read the negotiation manual.\n", "italic white"),
            ("He knows what you're going to say before you say it.\n", "italic white"),
            ("He respects honesty. He destroys deflection.\n", "italic white"),
        ),
        border_style="red",
        padding=(1, 2),
    ))
    console.print()


def connecting_animation() -> None:
    with Live(
        Spinner("dots12", text="[bold red]  Patching into crisis line...[/bold red]"),
        console=console, refresh_per_second=12
    ):
        time.sleep(2.2)
    console.print("[bold green]  ✓  Line connected. Ghost is waiting.[/bold green]")
    console.print()
    time.sleep(1.0)


def main() -> None:
    splash()
    time.sleep(1.0)

    dsa_briefing()
    time.sleep(0.5)

    case_briefing()

    Prompt.ask("[bold yellow]  Press ENTER to begin the negotiation[/bold yellow]",
               default="", show_default=False)

    connecting_animation()

    from engine.game_engine import run_game
    run_game()

    console.print()
    console.print(Rule("[dim]THE MERIDIAN BANK SIEGE  ·  END[/dim]", style="dim"))
    console.print()


if __name__ == "__main__":
    main()
