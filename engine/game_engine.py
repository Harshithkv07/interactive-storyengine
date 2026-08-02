"""
game_engine.py — The Meridian Bank Siege
==========================================
Drives the full game loop.
Rich layout: header (trust bar, hostage count, act), scene panel,
Ghost's response panel, choices panel.
Handles all player input, trust updates, hostage releases, and endings.
"""

from __future__ import annotations
import time
from typing import Optional

from rich.console   import Console
from rich.layout    import Layout
from rich.panel     import Panel
from rich.progress  import Progress, BarColumn, TextColumn
from rich.table     import Table
from rich.text      import Text
from rich.rule      import Rule
from rich.prompt    import Prompt
from rich           import box
from rich.spinner   import Spinner
from rich.live      import Live

from dsa_structures.binary_tree    import StoryBinaryTree, StoryNode
from dsa_structures.directed_graph import StoryGraph
from dsa_structures.linked_list    import HostageChain
from dsa_structures.stack          import DecisionStack
from engine.story_data             import build_story
from engine.dialogue_ai            import GhostDialogue

console = Console()

# ── Trust thresholds ──────────────────────────────────────────────────
TRUST_MAX       = 40
TRUST_START     = 8
BEST_ENDING     = 28
MID_ENDING      = 16
RELEASE_TRIGGER = 3   # trust delta that triggers hostage release

# ── Scene → Act label mapping ──────────────────────────────────────
ACT_MAP = {
    "s01": "ACT I  — FIRST CONTACT",
    "s02": "ACT I  — FIRST CONTACT",
    "s03": "ACT I  — FIRST CONTACT",
    "s04": "ACT I  — FIRST CONTACT",
    "s05": "ACT II — THE CLOCK STARTS",
    "s06": "ACT II — THE CLOCK STARTS",
    "s07": "ACT II — THE CLOCK STARTS",
    "s08": "ACT II — THE CLOCK STARTS",
    "s09": "ACT III — THE UNRAVELLING",
    "s10": "ACT III — THE UNRAVELLING",
    "s11": "ACT III — THE UNRAVELLING",
    "s12": "ACT III — THE UNRAVELLING",
    "s13": "ACT III — THE UNRAVELLING",
    "s14": "ACT IV — BETRAYAL & PRESSURE",
    "s15": "ACT IV — BETRAYAL & PRESSURE",
    "s16": "ACT IV — BETRAYAL & PRESSURE",
    "s17": "ACT IV — BETRAYAL & PRESSURE",
    "s18": "ACT IV — BETRAYAL & PRESSURE",
    "s19": "ACT V  — POINT OF NO RETURN",
    "s20": "ACT V  — POINT OF NO RETURN",
    "s21": "ACT V  — POINT OF NO RETURN",
    "s22": "ACT V  — POINT OF NO RETURN",
    "s23": "ACT VI — THE ENDING",
    "s24": "ACT VI — THE ENDING",
    "end": "RESOLUTION",
}


def _act_label(scene_id: str) -> str:
    prefix = scene_id[:3]
    return ACT_MAP.get(prefix, "")


def _trust_color(trust: int) -> str:
    if trust >= BEST_ENDING:
        return "bright_green"
    if trust >= MID_ENDING:
        return "yellow"
    return "red"


def _trust_bar(trust: int) -> str:
    filled  = int((trust / TRUST_MAX) * 20)
    empty   = 20 - filled
    color   = _trust_color(trust)
    bar     = f"[{color}]{'█' * filled}[/{color}][dim]{'░' * empty}[/dim]"
    return bar


def _render_header(trust: int, hostages: int, scene_id: str) -> Panel:
    act    = _act_label(scene_id)
    bar    = _trust_bar(trust)
    color  = _trust_color(trust)
    label  = "CRITICAL" if trust < MID_ENDING else ("STABLE" if trust >= BEST_ENDING else "TENSE")

    grid = Table.grid(padding=(0, 2))
    grid.add_column(justify="left",  ratio=3)
    grid.add_column(justify="center",ratio=2)
    grid.add_column(justify="right", ratio=3)

    grid.add_row(
        f"[bold {color}]TRUST  {bar}  {trust}/{TRUST_MAX}  [{label}][/bold {color}]",
        f"[bold white]{act}[/bold white]",
        f"[bold cyan]HOSTAGES INSIDE: {hostages}[/bold cyan]",
    )
    return Panel(grid, style="on #0D1B2A", padding=(0, 1))


def _render_scene(node: StoryNode) -> Panel:
    return Panel(
        Text(node.description.strip(), style="white"),
        title=f"[bold red]◆ {node.scene_id.upper()}[/bold red]",
        border_style="red",
        padding=(1, 2),
    )


def _render_ghost(response: str) -> Panel:
    return Panel(
        Text(f'"{response}"', style="italic #FFD700"),
        title="[bold #8B0000]  G H O S T  [/bold #8B0000]",
        border_style="#8B0000",
        style="on #1A0000",
        padding=(1, 2),
    )


def _render_choices(choice_a: str, choice_b: str, trust: int) -> Panel:
    t = Table.grid(padding=(0, 1))
    t.add_column(min_width=5)
    t.add_column()
    t.add_row("[bold cyan][1][/bold cyan]", f"[white]{choice_a}[/white]")
    t.add_row("[bold cyan][2][/bold cyan]", f"[white]{choice_b}[/white]")
    t.add_row("", "")
    t.add_row("[dim][H][/dim]", "[dim]Hostage status[/dim]")
    t.add_row("[dim][S][/dim]", "[dim]Decision stack[/dim]")
    t.add_row("[dim][M][/dim]", "[dim]Story map (tree)[/dim]")
    t.add_row("[dim][Q][/dim]", "[dim]Quit[/dim]")
    return Panel(t, title="[bold yellow]YOUR MOVE[/bold yellow]",
                 border_style="yellow", padding=(0, 2))


def _spinner_pause(message: str, seconds: float = 1.4) -> None:
    with Live(Spinner("dots", text=f"[dim]{message}[/dim]"),
              console=console, refresh_per_second=10):
        time.sleep(seconds)


def _release_hostage(chain: HostageChain) -> Optional[object]:
    """Release the head hostage and display a dramatic message."""
    released = chain.release_next()
    if released:
        console.print()
        console.print(Rule(f"[bold green]  HOSTAGE RELEASED  [/bold green]", style="green"))
        console.print(Panel(
            f"[bold green]{released.name}[/bold green] — Age {released.age} — {released.condition.upper()}\n"
            f"[dim]{released.note}[/dim]",
            title="[green]WALKS FREE[/green]",
            border_style="green",
            padding=(0, 2),
        ))
        console.print(Rule(style="green"))
        console.print()
        time.sleep(2.0)
    return released


def _show_ending(node: StoryNode, trust: int, stack: DecisionStack) -> None:
    console.clear()
    console.print()

    # Determine which ending based on trust
    if trust >= BEST_ENDING or node.scene_id == "end_ghost_walks":
        color   = "bright_green"
        title   = "GHOST WALKS"
    elif trust >= MID_ENDING or node.scene_id == "end_the_deal":
        color   = "yellow"
        title   = "THE DEAL"
    else:
        color   = "red"
        title   = "THE BREACH"

    console.print(Rule(f"[bold {color}]  {title}  [/bold {color}]", style=color))
    console.print()
    console.print(Panel(
        Text(node.description.strip(), style="white"),
        border_style=color,
        padding=(1, 3),
    ))
    console.print()
    console.print(Rule(style=color))

    # Stats
    console.print()
    console.print(Panel(
        f"[bold]Final trust:[/bold]  [{_trust_color(trust)}]{trust}/{TRUST_MAX}[/{_trust_color(trust)}]\n"
        f"[bold]Decisions made:[/bold]  {stack.size()}\n"
        f"[bold]Ending:[/bold]  [bold {color}]{title}[/bold {color}]",
        title="[bold]CASE CLOSED[/bold]",
        border_style="dim",
        padding=(0, 2),
    ))
    console.print()

    # Decision stack summary
    console.print("[dim]Your negotiation record:[/dim]")
    stack.display()
    console.print()


def run_game() -> None:
    """Main game loop."""

    # ── Build story ──────────────────────────────────────────────────
    _spinner_pause("Patching into crisis line...", 1.5)
    story    = build_story()
    tree:    StoryBinaryTree  = story["tree"]
    graph:   StoryGraph       = story["graph"]
    chain:   HostageChain     = story["hostages"]
    stack:   DecisionStack    = story["stack"]
    ghost    = GhostDialogue()

    trust      = TRUST_START
    current_id = "s01_first_call"
    releases_pending = 0  # accumulated positive delta for hostage triggers
    interaction_count = 0  # track how many choices the player has made

    while True:
        console.clear()

        # ── Fetch scene ──────────────────────────────────────────────
        node = tree.find(current_id)
        if node is None:
            console.print(f"[red]Scene '{current_id}' not found.[/red]")
            break

        # ── Handle ending ────────────────────────────────────────────
        if node.is_ending:
            _show_ending(node, trust, stack)
            again = Prompt.ask(
                "\n[bold yellow]Play again?[/bold yellow]",
                choices=["y", "n"], default="n"
            )
            if again == "y":
                run_game()
            return

        # ── Render header ────────────────────────────────────────────
        console.print(_render_header(trust, chain.count(), current_id))
        console.print()

        # ── Render scene ─────────────────────────────────────────────
        console.print(_render_scene(node))
        console.print()

        # ── Show choices ─────────────────────────────────────────────
        console.print(_render_choices(node.choice_a, node.choice_b, trust))

        # ── Input loop ───────────────────────────────────────────────
        while True:
            raw = Prompt.ask("\n[bold yellow]>[/bold yellow]").strip().upper()

            if raw == "H":
                chain.display()
                continue
            if raw == "S":
                stack.display()
                continue
            if raw == "M":
                tree.display_tree()
                continue
            if raw == "Q":
                console.print("[dim]Negotiation terminated.[/dim]")
                return
            if raw not in ("1", "2"):
                console.print("[dim]Enter 1 or 2.[/dim]")
                continue

            # ── Process choice ────────────────────────────────────────
            choice_num = int(raw)
            choice_label = node.choice_a if choice_num == 1 else node.choice_b

            # Determine next scene from tree (choice 1=left, choice 2=right)
            if choice_num == 1:
                next_node = node.left
            else:
                next_node = node.right
            next_id = next_node.scene_id if next_node else current_id

            # Get trust delta from graph — match edge by destination scene_id
            edges = graph.get_choices(current_id)
            delta = 0
            for edge in edges:
                if edge.to_scene == next_id:
                    delta = edge.trust_change
                    break
            # Fallback: if no edge points exactly to next_id, use positional index
            if delta == 0 and len(edges) >= choice_num:
                delta = edges[choice_num - 1].trust_change

            # Clamp trust
            old_trust = trust
            trust     = max(0, min(TRUST_MAX, trust + delta))

            # Track interactions
            interaction_count += 1

            # Push to stack
            stack.push(current_id, choice_label[:40], old_trust)

            # Ghost reacts to the choice
            console.print()
            _spinner_pause("Ghost considers...", 1.1)
            reaction = ghost.get_response(
                player_action=choice_label,
                current_scene=current_id,
                trust_level=trust,
                hostages_remaining=chain.count(),
            )
            console.print(_render_ghost(reaction))
            console.print()

            # Trust delta display
            if delta > 0:
                console.print(f"[bold green]  TRUST +{delta}  ({old_trust} → {trust})[/bold green]")
            elif delta < 0:
                console.print(f"[bold red]  TRUST {delta}  ({old_trust} → {trust})[/bold red]")
            else:
                console.print(f"[dim]  TRUST unchanged ({trust})[/dim]")

            # Hostage release logic — only starts after 8 interactions
            releases_pending += max(0, delta)
            if interaction_count >= 8:
                while releases_pending >= RELEASE_TRIGGER and chain.count() > 1:
                    releases_pending -= RELEASE_TRIGGER
                    _release_hostage(chain)

            # Low-trust hard-fail check
            if trust <= 0:
                breach_node = tree.find("end_the_breach")
                if breach_node:
                    console.print()
                    console.print(Rule("[bold red]NEGOTIATION COLLAPSED[/bold red]", style="red"))
                    time.sleep(1.5)
                    _show_ending(breach_node, trust, stack)
                return

            time.sleep(1.5)
            current_id = next_id
            break