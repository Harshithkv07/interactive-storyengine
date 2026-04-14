"""
game_engine.py — Main Game Loop
=================================
Ties all four DSA structures and the AI dialogue layer together.

  run_game() ← called from main.py

Screen sections each turn:
  ┌─────────────────────────────────────────┐
  │  HEADER: trust bar │ hostages │ act name │
  ├─────────────────────────────────────────┤
  │  SCENE PANEL  (description)             │
  ├─────────────────────────────────────────┤
  │  GHOST PANEL  (AI dialogue)             │
  ├─────────────────────────────────────────┤
  │  CHOICES TABLE  (numbered)              │
  └─────────────────────────────────────────┘
"""

from __future__ import annotations
import time
import sys

from rich.console    import Console
from rich.panel      import Panel
from rich.table      import Table
from rich.text       import Text
from rich.rule       import Rule
from rich.progress   import Progress, SpinnerColumn, TextColumn
from rich.prompt     import Prompt
from rich            import box

from dsa_structures.binary_tree    import StoryBinaryTree, StoryNode
from dsa_structures.stack          import DecisionStack
from dsa_structures.linked_list    import HostageChain
from dsa_structures.directed_graph import StoryGraph
from engine.story_data             import build_story
from engine.dialogue_ai            import GhostDialogue

console = Console()

# ------------------------------------------------------------------ #
#  Act mapping — scene_id prefix → act label                          #
# ------------------------------------------------------------------ #

ACT_LABELS: dict[str, str] = {
    "first_contact":        "ACT 1 — The Opening",
    "empathy_open":         "ACT 2 — Building Trust",
    "demand_surrender":     "ACT 2 — Losing Ground",
    "apologise_recovery":   "ACT 2 — Recovery",
    "ask_motive":           "ACT 3 — The Revelation",
    "offer_supplies":       "ACT 3 — Buying Time",
    "stay_patient":         "ACT 3 — Patience",
    "expose_conspiracy":    "ACT 4 — Point of No Return",
    "reason_with_ghost":    "ACT 4 — Reasoning",
    "release_tommy":        "ACT 4 — The Gesture",
    "trust_broken":         "ACT 4 — Last Resort",
    "ghost_breaks_down":    "ACT 5 — The Finale",
    "negotiate_testimony":  "ACT 5 — The Deal",
    "last_chance":          "ACT 5 — Final Appeal",
    "swat_interferes":      "ACT 5 — Breach",
    "ending_ghost_surrenders": "★ ENDING — Peaceful Surrender",
    "ending_ghost_arrested":   "★ ENDING — Ghost Arrested",
    "ending_swat_breach":      "★ ENDING — SWAT Breach",
}


# ------------------------------------------------------------------ #
#  Trust bar                                                           #
# ------------------------------------------------------------------ #

def _trust_bar(trust: int) -> Text:
    """Render a coloured 15-pip trust bar."""
    filled   = max(0, min(trust, 15))
    bar      = "█" * filled + "░" * (15 - filled)
    if trust <= 4:
        style = "bold red"
    elif trust <= 9:
        style = "bold yellow"
    else:
        style = "bold green"
    return Text(f" TRUST [{bar}] {trust:>2}/15 ", style=style)


# ------------------------------------------------------------------ #
#  Header                                                              #
# ------------------------------------------------------------------ #

def _show_header(trust: int, hostages_remaining: int, scene_id: str) -> None:
    """Print a one-line header: trust bar | hostages | act name."""
    act = ACT_LABELS.get(scene_id, "")
    t   = Table.grid(expand=True)
    t.add_column(justify="left")
    t.add_column(justify="center")
    t.add_column(justify="right")
    t.add_row(
        _trust_bar(trust),
        Text(f"👥 Hostages: {hostages_remaining}", style="bold magenta"),
        Text(act, style="dim cyan"),
    )
    console.print(Panel(t, border_style="dim white", padding=(0, 1)))


# ------------------------------------------------------------------ #
#  Ghost thinking spinner                                              #
# ------------------------------------------------------------------ #

def _ghost_thinking() -> None:
    """Show a 0.8s spinner before Ghost responds."""
    with Progress(
        SpinnerColumn(style="red"),
        TextColumn("[dim red]Ghost is thinking...[/dim red]"),
        transient=True,
        console=console,
    ) as prog:
        prog.add_task("", total=None)
        time.sleep(0.8)


# ------------------------------------------------------------------ #
#  Scene display                                                       #
# ------------------------------------------------------------------ #

def _show_scene(node: StoryNode) -> None:
    """Render the scene description panel."""
    console.print(
        Panel(
            Text(node.description, style="white"),
            title=f"[bold white]{node.scene_id.replace('_', ' ').upper()}[/bold white]",
            border_style="white",
            padding=(1, 2),
        )
    )


def _show_ghost(reply: str) -> None:
    """Render Ghost's AI dialogue in a dark red panel."""
    console.print(
        Panel(
            Text(f'"{reply}"', style="italic white"),
            title="[bold red]GHOST[/bold red]",
            border_style="red",
            style="on black",
            padding=(0, 2),
        )
    )


# ------------------------------------------------------------------ #
#  Choices table                                                       #
# ------------------------------------------------------------------ #

def _show_choices(choices: list, back_available: bool) -> None:
    """Render the numbered choices and command reference."""
    table = Table(box=box.SIMPLE, show_header=False, padding=(0, 1))
    table.add_column(justify="right",  style="bold cyan",  min_width=3)
    table.add_column(justify="left",   style="white")
    table.add_column(justify="center", style="dim green",  min_width=5)

    for i, edge in enumerate(choices, 1):
        sign  = f"+{edge.trust_change}" if edge.trust_change > 0 else str(edge.trust_change) if edge.trust_change < 0 else "±0"
        col   = "green" if edge.trust_change > 0 else ("red" if edge.trust_change < 0 else "dim")
        table.add_row(f"[{i}]", edge.label, Text(sign, style=col))

    # Command hints
    cmds = []
    if back_available:
        cmds.append("[B] Back")
    cmds += ["[H] Hostages", "[S] Stack", "[M] Map", "[Q] Quit"]
    table.add_row("", Text("  ·  ".join(cmds), style="dim white"), "")

    console.print(table)


# ------------------------------------------------------------------ #
#  Ending screen                                                       #
# ------------------------------------------------------------------ #

def _show_ending(
    node: StoryNode,
    stack: DecisionStack,
    trust: int,
    hostages_freed: int,
) -> None:
    """Grand ending panel + end-game report + journey recap."""
    console.print()
    console.print(Rule("[bold red]SIEGE OVER[/bold red]"))
    console.print()

    if "surrenders" in node.scene_id:
        border, title_style, ending_type = "green",  "bold green",  "Peaceful Surrender"
    elif "arrested" in node.scene_id:
        border, title_style, ending_type = "yellow", "bold yellow", "Ghost Arrested"
    else:
        border, title_style, ending_type = "red",    "bold red",    "SWAT Breach"

    act = ACT_LABELS.get(node.scene_id, node.scene_id)

    # ── Ending narrative panel ───────────────────────────────────── #
    console.print(
        Panel(
            Text(
                node.description + "\n\n" + f'Ghost: "{node.ghost_dialogue}"',
                style="white", justify="left",
            ),
            title=f"[{title_style}]{act}[/{title_style}]",
            border_style=border,
            padding=(1, 3),
        )
    )
    console.print()

    # ── End-game report panel ────────────────────────────────────── #
    if trust <= 4:
        trust_colour = "red"
    elif trust <= 9:
        trust_colour = "yellow"
    else:
        trust_colour = "green"

    report = Table.grid(padding=(0, 2))
    report.add_column(justify="right",  style="dim white")
    report.add_column(justify="left",   style="bold white")
    report.add_row("Ending",          f"[{title_style}]{ending_type}[/{title_style}]")
    report.add_row("Scenes visited",  f"[bold white]{stack.size()}[/bold white]")
    report.add_row("Final trust",     f"[bold {trust_colour}]{trust}/15[/bold {trust_colour}]")
    report.add_row("Hostages freed",  f"[bold green]{hostages_freed}[/bold green] / 6")

    console.print(
        Panel(
            report,
            title="[bold cyan]End-Game Report[/bold cyan]",
            border_style="cyan",
            padding=(1, 3),
        )
    )
    console.print()

    # ── Journey recap ────────────────────────────────────────────── #
    console.print(Rule("[dim]Your Journey[/dim]"))
    console.print()
    stack.display()
    console.print()


# ------------------------------------------------------------------ #
#  Main game loop                                                      #
# ------------------------------------------------------------------ #

def run_game() -> None:
    """Entry point — called from main.py."""
    while True:
        data      = build_story()
        tree:     StoryBinaryTree = data["tree"]
        graph:    StoryGraph      = data["graph"]
        hostages: HostageChain    = data["hostages"]
        stack:    DecisionStack   = data["stack"]
        ghost     = GhostDialogue()
        trust     = 5                # starting trust
        scene_id  = "first_contact"

        try:
            _game_loop(tree, graph, hostages, stack, ghost, trust, scene_id)
        except KeyboardInterrupt:
            console.print("\n[dim]Negotiation abandoned.[/dim]")
            sys.exit(0)

        console.print()
        again = Prompt.ask("[bold white]Play Again?[/bold white]", choices=["y", "n"], default="n")
        if again == "n":
            console.print("[dim]The siege is over.[/dim]")
            break
        console.clear()


def _game_loop(
    tree:     StoryBinaryTree,
    graph:    StoryGraph,
    hostages: HostageChain,
    stack:    DecisionStack,
    ghost:    GhostDialogue,
    trust:    int,
    scene_id: str,
) -> None:
    hostages_start  = hostages.count()   # track how many we began with

    while True:
        console.print()
        console.print(Rule(style="dim white"))
        console.print()

        # ── 1. Get current node ─────────────────────────────────── #
        node = tree.find(scene_id)
        if node is None:
            console.print(f"[red]Scene '{scene_id}' not found in tree.[/red]")
            break

        # ── 2. Header ───────────────────────────────────────────── #
        _show_header(trust, hostages.count(), scene_id)
        console.print()

        # ── 3. Scene description ─────────────────────────────────── #
        _show_scene(node)
        console.print()

        # ── 4. Ghost AI response ─────────────────────────────────── #
        _ghost_thinking()
        ghost_line = ghost.get_response(
            player_action      = f"The negotiator enters scene: {node.scene_id}. Context: {node.description[:120]}",
            current_scene      = scene_id,
            trust_level        = trust,
            hostages_remaining = hostages.count(),
        )
        _show_ghost(ghost_line)
        console.print()

        # ── 5. Ending check ─────────────────────────────────────── #
        hostages_freed = hostages_start - hostages.count()
        if node.is_ending:
            _show_ending(node, stack, trust, hostages_freed)
            return

        # ── 6. Choices ───────────────────────────────────────────── #
        choices = graph.get_choices(scene_id)
        if not choices:
            console.print("[dim]No paths forward. The negotiation ends here.[/dim]")
            _show_ending(node, stack, trust, hostages_freed)
            return

        _show_choices(choices, back_available=not stack.is_empty())
        console.print()

        # ── 7. Input loop ────────────────────────────────────────── #
        valid = {str(i): c for i, c in enumerate(choices, 1)}

        while True:
            raw = Prompt.ask("[bold cyan]>[/bold cyan]").strip().upper()

            # — Numbered choice ——————————————————————————————————— #
            if raw in valid:
                edge       = valid[raw]
                trust      = max(0, min(15, trust + edge.trust_change))
                stack.push(scene_id, edge.label, trust)

                # Release a hostage on positive trust moves (if any left)
                if edge.trust_change > 0 and hostages.count() > 1:
                    released = hostages.release_next()
                    if released:
                        console.print(
                            f"[bold green]★ {released.name} is released.[/bold green]"
                        )
                        time.sleep(0.6)

                scene_id = edge.to_scene
                break

            # — Back ——————————————————————————————————————————————— #
            elif raw == "B":
                if stack.is_empty():
                    console.print("[dim]Nothing to go back to.[/dim]")
                else:
                    record   = stack.pop()
                    scene_id = record.scene_id
                    trust    = record.trust_at_entry
                    console.print(f"[dim]↩ Back to {scene_id} (trust restored to {trust})[/dim]")
                    break

            # — Hostages ——————————————————————————————————————————— #
            elif raw == "H":
                console.print()
                hostages.display()
                console.print()

            # — Stack ————————————————————————————————————————————— #
            elif raw == "S":
                console.print()
                stack.display()
                console.print()

            # — Map ——————————————————————————————————————————————— #
            elif raw == "M":
                console.print()
                graph.display()
                console.print()

            # — Quit ——————————————————————————————————————————————— #
            elif raw == "Q":
                console.print("[dim]Negotiation abandoned.[/dim]")
                return

            else:
                console.print("[dim]Invalid input. Enter a number, B, H, S, M, or Q.[/dim]")
