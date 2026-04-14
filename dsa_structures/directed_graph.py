"""
Directed Graph — Story Scene Map
===================================
Role: Maps all scenes in the bank as a directed graph.
Each scene is a node. Each edge is a player choice with a trust impact.
Used by the engine to look up available choices from any scene.

Kept intentionally simple — every line explainable in a classroom.
"""

from __future__ import annotations
from collections import deque
from dataclasses  import dataclass
from typing       import Optional

from rich.console import Console
from rich.table   import Table
from rich.text    import Text
from rich         import box

console = Console()


# ------------------------------------------------------------------ #
#  Edge                                                                #
# ------------------------------------------------------------------ #

@dataclass
class Edge:
    to_scene:     str
    label:        str
    trust_change: int       # positive = trust gained, negative = trust lost


# ------------------------------------------------------------------ #
#  StoryGraph                                                          #
# ------------------------------------------------------------------ #

class StoryGraph:
    """Directed graph of story scenes connected by labelled edges."""

    def __init__(self) -> None:
        self._adj: dict[str, list[Edge]] = {}   # adjacency list

    def add_scene(self, scene_id: str) -> None:
        """Register a scene. Safe to call twice — won't overwrite edges."""
        if scene_id not in self._adj:
            self._adj[scene_id] = []

    def add_edge(self, from_scene: str, to_scene: str, label: str, trust_change: int) -> None:
        """Add a directed edge from from_scene to to_scene."""
        self.add_scene(from_scene)
        self.add_scene(to_scene)
        self._adj[from_scene].append(Edge(to_scene, label, trust_change))

    def get_choices(self, scene_id: str) -> list[Edge]:
        """Return all outgoing edges (choices) from a scene."""
        return self._adj.get(scene_id, [])

    def has_path(self, start: str, end: str) -> bool:
        """BFS — return True if end is reachable from start."""
        if start not in self._adj:
            return False
        visited: set[str] = set()
        queue:   deque[str] = deque([start])
        while queue:
            current = queue.popleft()
            if current == end:
                return True
            if current in visited:
                continue
            visited.add(current)
            for edge in self._adj.get(current, []):
                queue.append(edge.to_scene)
        return False

    def display(self) -> None:
        """Print a rich Table of all edges.
        Trust column: green if positive, red if negative, dim if zero."""
        table = Table(
            title="[bold cyan]Scene Graph — Edges[/bold cyan]",
            box=box.ROUNDED,
            border_style="cyan",
            header_style="bold cyan",
        )
        table.add_column("From",         justify="left",   min_width=16)
        table.add_column("To",           justify="left",   min_width=16)
        table.add_column("Choice",       justify="left",   min_width=24)
        table.add_column("Trust Change", justify="center", min_width=12)

        for from_scene, edges in self._adj.items():
            for edge in edges:
                if edge.trust_change > 0:
                    trust_style = "green"
                    trust_str   = f"+{edge.trust_change}"
                elif edge.trust_change < 0:
                    trust_style = "red"
                    trust_str   = str(edge.trust_change)
                else:
                    trust_style = "dim"
                    trust_str   = "0"

                table.add_row(
                    from_scene,
                    edge.to_scene,
                    edge.label,
                    Text(trust_str, style=f"bold {trust_style}"),
                )

        console.print(table)


# ------------------------------------------------------------------ #
#  Demo                                                               #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    console.print()
    console.rule("[bold red]Directed Graph Demo[/bold red]")
    console.print()

    graph = StoryGraph()

    # 4 scenes
    graph.add_scene("PERIMETER")
    graph.add_scene("LOBBY")
    graph.add_scene("HOSTAGE_AREA")
    graph.add_scene("VAULT")

    # 3 edges
    graph.add_edge("PERIMETER",    "LOBBY",        "Enter the building",      trust_change=0)
    graph.add_edge("LOBBY",        "HOSTAGE_AREA", "Move to teller counters", trust_change=2)
    graph.add_edge("LOBBY",        "VAULT",        "Force open vault door",   trust_change=-3)

    graph.display()
    console.print()

    # has_path checks
    checks = [
        ("PERIMETER", "VAULT"),
        ("PERIMETER", "HOSTAGE_AREA"),
        ("VAULT",     "LOBBY"),
    ]
    for start, end in checks:
        result = graph.has_path(start, end)
        colour = "green" if result else "red"
        console.print(
            f"has_path([cyan]{start}[/cyan] → [cyan]{end}[/cyan]) = "
            f"[bold {colour}]{result}[/bold {colour}]"
        )
    console.print()
