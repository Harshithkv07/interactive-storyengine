"""
Singly Linked List — Hostage Chain
=====================================
Role: Tracks all hostages inside the bank as a linked list.
Hostages are released one at a time from the front (head removal).
New hostages are appended at the back.

Kept intentionally simple — every line explainable in a classroom.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing      import Optional

from rich.console import Console
from rich.table   import Table
from rich.text    import Text
from rich         import box

console = Console()


# ------------------------------------------------------------------ #
#  Hostage                                                             #
# ------------------------------------------------------------------ #

@dataclass
class Hostage:
    name:      str
    age:       int
    condition: str                             # "stable" | "injured" | "critical"
    note:      str = ""
    next:      Optional["Hostage"] = field(default=None, repr=False)


# ------------------------------------------------------------------ #
#  HostageChain                                                        #
# ------------------------------------------------------------------ #

class HostageChain:
    """Singly linked list of hostages inside the bank."""

    def __init__(self) -> None:
        self.head: Optional[Hostage] = None

    def add_to_back(self, hostage: Hostage) -> None:
        """Walk to the tail and attach the new hostage node."""
        if self.head is None:
            self.head = hostage
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = hostage

    def release_next(self) -> Optional[Hostage]:
        """Remove the head node and return it (the next hostage released)."""
        if self.head is None:
            return None
        released  = self.head
        self.head = self.head.next
        released.next = None
        return released

    def find(self, name: str) -> Optional[Hostage]:
        """Traverse the list and return the first node matching name."""
        current = self.head
        while current is not None:
            if current.name == name:
                return current
            current = current.next
        return None

    def count(self) -> int:
        """Return the total number of hostages in the chain."""
        total, current = 0, self.head
        while current is not None:
            total  += 1
            current = current.next
        return total

    def display(self) -> None:
        """Print a rich Table of all hostages.
        stable=green  injured=yellow  critical=red"""
        table = Table(
            title=f"[bold cyan]Hostages Remaining: {self.count()}[/bold cyan]",
            box=box.ROUNDED,
            border_style="cyan",
            header_style="bold cyan",
        )
        table.add_column("Name",      justify="left",   min_width=14)
        table.add_column("Age",       justify="center", min_width=4)
        table.add_column("Condition", justify="center", min_width=10)
        table.add_column("Note",      justify="left",   min_width=20)

        colour = {"stable": "green", "injured": "yellow", "critical": "red"}

        current = self.head
        while current is not None:
            c = colour.get(current.condition, "white")
            table.add_row(
                Text(current.name,      style=c),
                Text(str(current.age),  style=c),
                Text(current.condition, style=f"bold {c}"),
                Text(current.note,      style="dim"),
            )
            current = current.next

        console.print(table)


# ------------------------------------------------------------------ #
#  Demo                                                               #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    console.print()
    console.rule("[bold red]Linked List Demo[/bold red]")
    console.print()

    chain = HostageChain()
    chain.add_to_back(Hostage("Sarah", 34, "stable",   "Bank teller, calm"))
    chain.add_to_back(Hostage("Marcus", 57, "injured",  "Chest wound, needs aid"))
    chain.add_to_back(Hostage("Priya", 22, "critical", "Panic attack, unconscious"))

    console.print("[bold]After adding 3 hostages:[/bold]")
    chain.display()
    console.print()

    released = chain.release_next()
    console.print(f"[dim]release_next() → {released.name}, {released.condition}[/dim]\n")

    console.print("[bold]After release_next()[/bold]:")
    chain.display()
    console.print()
