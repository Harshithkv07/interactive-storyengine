"""
Binary Tree — Story Scene Store
================================
Role: Stores every story scene as a node in a binary tree.
Every scene has exactly two children: left (Choice A) and right (Choice B).
find() does a pre-order traversal to fetch a scene by its scene_id.

Kept intentionally simple — every line explainable in a classroom.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing      import Optional

from rich.tree    import Tree as RichTree
from rich.console import Console
from rich.text    import Text

console = Console()


# ------------------------------------------------------------------ #
#  StoryNode                                                           #
# ------------------------------------------------------------------ #

@dataclass
class StoryNode:
    scene_id:    str
    description: str        # full cinematic scene text shown to the player
    choice_a:    str        # label for left child (Choice A)
    choice_b:    str        # label for right child (Choice B)
    is_ending:   bool = False
    left:  Optional["StoryNode"] = field(default=None, repr=False)
    right: Optional["StoryNode"] = field(default=None, repr=False)


# ------------------------------------------------------------------ #
#  StoryBinaryTree                                                     #
# ------------------------------------------------------------------ #

class StoryBinaryTree:
    """Binary tree whose nodes are story scenes."""

    def __init__(self) -> None:
        self.root: Optional[StoryNode] = None

    def insert_left(self, parent_id: str, node: StoryNode) -> bool:
        """Attach node as left child of the node with scene_id == parent_id."""
        parent = self.find(parent_id)
        if parent is None:
            return False
        parent.left = node
        return True

    def insert_right(self, parent_id: str, node: StoryNode) -> bool:
        """Attach node as right child of the node with scene_id == parent_id."""
        parent = self.find(parent_id)
        if parent is None:
            return False
        parent.right = node
        return True

    def find(self, scene_id: str) -> Optional[StoryNode]:
        """Pre-order traversal: root → left → right. Returns node or None."""
        return self._find(self.root, scene_id, set())

    def _find(self, node: Optional[StoryNode], scene_id: str, visited: set) -> Optional[StoryNode]:
        if node is None:
            return None
        if node.scene_id in visited:
            return None
        visited.add(node.scene_id)
        
        if node.scene_id == scene_id:
            return node
        found = self._find(node.left, scene_id, visited)
        if found:
            return found
        return self._find(node.right, scene_id, visited)

    def display_tree(self) -> None:
        """Print the story structure using rich.tree.Tree. Endings in red."""
        if self.root is None:
            console.print("[dim]Tree is empty.[/dim]")
            return
        rt = RichTree("[bold yellow]◆ STORY TREE[/bold yellow]")
        self._build(self.root, rt, set())
        console.print(rt)

    def _build(self, node: Optional[StoryNode], parent, visited: set) -> None:
        if node is None:
            return
        if node.scene_id in visited:
            label = Text(f"{node.scene_id} (merged)")
            label.stylize("dim")
            parent.add(label)
            return

        visited.add(node.scene_id)
        label = Text(node.scene_id)
        label.stylize("bold red" if node.is_ending else "cyan")
        branch = parent.add(label)
        self._build(node.left,  branch, visited)
        self._build(node.right, branch, visited)
