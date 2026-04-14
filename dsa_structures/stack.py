"""
Stack — Decision History (LIFO)
================================
Role: Records the player's negotiation moves in LIFO order.
Push a new decision each turn. Pop to undo. Peek to inspect.

Kept intentionally simple — every line explainable in a classroom.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing      import Optional

from rich.console import Console
from rich.table   import Table
from rich.text    import Text
from rich         import box

console = Console()


# ------------------------------------------------------------------ #
#  DecisionRecord                                                      #
# ------------------------------------------------------------------ #

@dataclass
class DecisionRecord:
    scene_id:       str
    choice_made:    str
    trust_at_entry: int


# ------------------------------------------------------------------ #
#  DecisionStack                                                       #
# ------------------------------------------------------------------ #

class DecisionStack:
    """LIFO stack of negotiation decisions."""

    def __init__(self) -> None:
        self._data: list[DecisionRecord] = []   # index 0 = bottom, -1 = top

    def push(self, scene_id: str, choice_made: str, trust_at_entry: int) -> None:
        """Create a record and push it onto the stack."""
        self._data.append(DecisionRecord(scene_id, choice_made, trust_at_entry))

    def pop(self) -> Optional[DecisionRecord]:
        """Remove and return the top record. Returns None if empty."""
        if self.is_empty():
            return None
        return self._data.pop()

    def peek(self) -> Optional[DecisionRecord]:
        """Return the top record without removing it."""
        if self.is_empty():
            return None
        return self._data[-1]

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def size(self) -> int:
        return len(self._data)

    def display(self) -> None:
        """Print a rich Table of every decision. Top row highlighted in cyan."""
        table = Table(
            title="[bold cyan]Decision Stack[/bold cyan]",
            box=box.ROUNDED,
            border_style="cyan",
            header_style="bold cyan",
        )
        table.add_column("Step",   justify="center", min_width=4)
        table.add_column("Scene",  justify="left",   min_width=18)
        table.add_column("Choice", justify="left",   min_width=22)
        table.add_column("Trust",  justify="center", min_width=5)

        top_index = len(self._data) - 1

        for i, r in enumerate(self._data):
            style = "bold cyan" if i == top_index else ""
            table.add_row(
                Text(str(i + 1),           style=style),
                Text(r.scene_id,           style=style),
                Text(r.choice_made,        style=style),
                Text(str(r.trust_at_entry),style=style),
            )

        console.print(table)


# ------------------------------------------------------------------ #
#  Demo                                                               #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    console.print()
    console.rule("[bold red]Stack Demo[/bold red]")
    console.print()

    stack = DecisionStack()
    stack.push("FIRST_CONTACT", "Opened with empathy",               trust_at_entry=0)
    stack.push("BUILD_TRUST",   "Acknowledged Viktor's desperation",  trust_at_entry=3)
    stack.push("VAULT_STANDOFF","Offered a guaranteed exit route",    trust_at_entry=6)

    console.print("[bold]After 3 pushes:[/bold]")
    stack.display()
    console.print()

    popped = stack.pop()
    console.print(f"[dim]pop() → {popped}[/dim]\n")

    console.print("[bold]After pop()[/bold]:")
    stack.display()
    console.print()
