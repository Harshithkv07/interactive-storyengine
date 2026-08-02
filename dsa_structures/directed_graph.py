"""
Directed Graph — Story Path Map
================================
Role: Maps every scene transition as a directed edge with a trust_change weight.
get_choices() returns the valid options from any scene.
has_path() uses BFS to check if an ending is still reachable.

Kept intentionally simple — every line explainable in a classroom.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing      import Dict, List
from collections import deque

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
    label:        str   # the choice text shown to the player
    trust_change: int   # positive = trust gained, negative = trust lost


# ------------------------------------------------------------------ #
#  StoryGraph                                                          #
# ------------------------------------------------------------------ #

class StoryGraph:
    """Directed graph — adjacency list of story scenes and transitions."""

    def __init__(self) -> None:
        self._adj: Dict[str, List[Edge]] = {}

    def add_scene(self, scene_id: str) -> None:
        """Register a scene vertex (no edges yet)."""
        if scene_id not in self._adj:
            self._adj[scene_id] = []

    def add_edge(self, from_scene: str, to_scene: str, label: str, trust_change: int) -> None:
        """Add a directed edge from from_scene to to_scene."""
        self.add_scene(from_scene)
        self.add_scene(to_scene)
        self._adj[from_scene].append(Edge(to_scene, label, trust_change))

    def get_choices(self, scene_id: str) -> List[Edge]:
        """Return all outgoing edges (player choices) from this scene."""
        return self._adj.get(scene_id, [])

    def has_path(self, start: str, goal: str) -> bool:
        """BFS — return True if goal is reachable from start."""
        if start == goal:
            return True
        visited: set = set()
        queue = deque([start])
        while queue:
            current = queue.popleft()
            if current in visited:
                continue
            visited.add(current)
            for edge in self._adj.get(current, []):
                if edge.to_scene == goal:
                    return True
                queue.append(edge.to_scene)
        return False

    def display(self) -> None:
        """Print the full edge map as a rich Table."""
        table = Table(
            title="[bold cyan]Story Graph — Edge Map[/bold cyan]",
            box=box.ROUNDED,
            border_style="cyan",
            header_style="bold cyan",
        )
        table.add_column("From",        min_width=22)
        table.add_column("Choice",      min_width=38)
        table.add_column("To",          min_width=22)
        table.add_column("Trust Δ",     justify="center", min_width=8)

        for from_scene, edges in self._adj.items():
            for e in edges:
                c = "green" if e.trust_change >= 0 else "red"
                s = "+" if e.trust_change >= 0 else ""
                table.add_row(
                    Text(from_scene,  style="dim"),
                    Text(e.label,     style="white"),
                    Text(e.to_scene,  style="cyan"),
                    Text(f"{s}{e.trust_change}", style=f"bold {c}"),
                )
        console.print(table)
def main():
    # 1. Initialize the graph
    story = StoryGraph()

    # 2. Build the story structure (Scenes and Edges)
    # add_edge automatically calls add_scene for us
    story.add_edge("Forest Entrance", "Dark Cave", "Enter the creepy cave", trust_change=-2)
    story.add_edge("Forest Entrance", "Sunlit Clearing", "Follow the butterflies", trust_change=5)
    story.add_edge("Dark Cave", "Treasure Room", "Unlock the iron door", trust_change=10)
    story.add_edge("Sunlit Clearing", "Treasure Room", "Climb the secret vine", trust_change=3)

    # 3. Display the full map
    story.display()

    # 4. Test the BFS pathfinding (has_path)
    start_point = "Forest Entrance"
    ending = "Treasure Room"
    
    if story.has_path(start_point, ending):
        print(f"Success! A path exists from '{start_point}' to '{ending}'.")
    else:
        print(f"Oh no! The ending '{ending}' is unreachable.")

    # 5. Check choices for a specific scene
    print("\nChoices at the Forest Entrance:")
    choices = story.get_choices("Forest Entrance")
    for choice in choices:
        print(f"- {choice.label} (Changes trust by: {choice.trust_change})")

if __name__ == "__main__":
    main()