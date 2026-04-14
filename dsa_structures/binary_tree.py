"""
Binary Tree — Story Decision Tree
===================================
Role: Stores the branching story as a binary tree.
Each node is a scene. Left = choice A. Right = choice B.
Leaf nodes are endings.

Kept intentionally simple — every line explainable in a classroom.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing      import Optional

from rich.console import Console
from rich.tree    import Tree
from rich.panel   import Panel

console = Console()


# ------------------------------------------------------------------ #
#  StoryNode                                                           #
# ------------------------------------------------------------------ #

@dataclass
class StoryNode:
    scene_id:       str
    description:    str
    ghost_dialogue: str = ""                       # what Ghost says in this scene
    choice_a:       str = ""                       # label for left branch
    choice_b:       str = ""                       # label for right branch
    left:           Optional["StoryNode"] = field(default=None, repr=False)
    right:          Optional["StoryNode"] = field(default=None, repr=False)
    is_ending:      bool = False


# ------------------------------------------------------------------ #
#  StoryBinaryTree                                                     #
# ------------------------------------------------------------------ #

class StoryBinaryTree:
    """Binary tree of story scenes."""

    def __init__(self, root: Optional[StoryNode] = None) -> None:
        self.root = root

    # Insert helpers ------------------------------------------------- #

    def insert_left(self, parent: StoryNode, child: StoryNode) -> None:
        """Attach child as the left (choice A) branch of parent."""
        parent.left = child

    def insert_right(self, parent: StoryNode, child: StoryNode) -> None:
        """Attach child as the right (choice B) branch of parent."""
        parent.right = child

    # Search --------------------------------------------------------- #

    def find(self, scene_id: str) -> Optional[StoryNode]:
        """Recursively search pre-order (root → left → right)."""
        return self._find(self.root, scene_id)

    def _find(self, node: Optional[StoryNode], scene_id: str) -> Optional[StoryNode]:
        if node is None:
            return None
        if node.scene_id == scene_id:
            return node
        return self._find(node.left, scene_id) or self._find(node.right, scene_id)

    # Display -------------------------------------------------------- #

    def display_tree(self) -> None:
        """Print the tree using rich.tree.Tree.
        Ending nodes are shown in red; others in white."""
        if self.root is None:
            console.print("[dim]Tree is empty.[/dim]")
            return
        rich_tree = Tree(self._label(self.root))
        self._build(self.root, rich_tree)
        console.print(Panel(rich_tree, title="[bold cyan]Story Tree[/bold cyan]", border_style="cyan"))

    def _label(self, node: StoryNode) -> str:
        """Return a coloured label string for a node."""
        if node.is_ending:
            return f"[bold red]✗ {node.scene_id}[/bold red] — [dim]{node.description}[/dim]"
        return f"[white]◆ {node.scene_id}[/white] — [dim]{node.description}[/dim]"

    def _build(self, node: StoryNode, branch: Tree) -> None:
        """Recursively attach child branches."""
        if node.left:
            prefix = f"[cyan][A] {node.choice_a} →[/cyan] " if node.choice_a else ""
            child_branch = branch.add(prefix + self._label(node.left))
            self._build(node.left, child_branch)
        if node.right:
            prefix = f"[magenta][B] {node.choice_b} →[/magenta] " if node.choice_b else ""
            child_branch = branch.add(prefix + self._label(node.right))
            self._build(node.right, child_branch)


# ------------------------------------------------------------------ #
#  Demo                                                               #
# ------------------------------------------------------------------ #

if __name__ == "__main__":
    # Build 3 nodes
    root  = StoryNode("FIRST_CONTACT", "Viktor answers the phone.",
                      choice_a="Show empathy", choice_b="Issue ultimatum")
    left  = StoryNode("BUILD_TRUST",   "You acknowledge his desperation.",
                      is_ending=False)
    right = StoryNode("HARD_LINE",     "Viktor hangs up. Situation worsens.",
                      is_ending=True)

    # Wire them
    tree = StoryBinaryTree(root=root)
    tree.insert_left(root,  left)
    tree.insert_right(root, right)

    console.print()
    console.rule("[bold red]Binary Tree Demo[/bold red]")
    console.print()

    # Display
    tree.display_tree()
    console.print()

    # Find
    found = tree.find("HARD_LINE")
    console.print(
        f"find('HARD_LINE') → [bold]scene_id=[/bold][red]{found.scene_id}[/red]  "
        f"[bold]is_ending=[/bold][red]{found.is_ending}[/red]"
        if found else "Not found."
    )
    console.print()
