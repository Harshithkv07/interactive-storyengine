# Interactive Story Engine

> A Python-based interactive narrative engine driven by custom data structures (Directed Graphs, Binary Trees, Stacks, Linked Lists) and Anthropic AI dialogue generation.

[![Run on Replit](https://replit.com/badge/github/harshithkv07/interactive-storyengine)](https://replit.com/new/github/harshithkv07/interactive-storyengine)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/harshithkv07/interactive-storyengine/blob/main/demo.ipynb)

---

## 🎬 Live Demo

*Test the engine directly in your browser without local setup using the **Run on Replit** or **Open in Colab** badges above!*

<details>
<summary><b>🔍 Click to view CLI Output Preview</b></summary>

```text
==================================================
           INTERACTIVE STORY ENGINE               
==================================================
[Current Node]: Chapter 1 - The Crossroads
[DSA State]: DirectedGraph(Nodes: 4) | Stack(Depth: 1)

> Option 1: Enter the Dark Forest (Traverse Edge)
> Option 2: Talk to the Keeper (Trigger Anthropic AI Dialogue)
```
</details>

## Features
- **DSA-Driven Storytelling**: Utilizes custom implementation of Directed Graphs, Binary Trees, Stacks, and Linked Lists to manage story branching and state history.
- **AI Dialogue Generator**: Integration with Anthropic API (anthropic) for dynamic NPC responses.
- **Rich Terminal UI**: Formatted output powered by rich.

## Tech Stack
| Component | Technology |
| --- | --- |
| Language | Python 3.10+ |
| AI Integration | Anthropic API |
| Terminal Formatting | Rich |
| Core Architecture | Custom DSA Data Structures |

## Getting Started

### Prerequisites
- Python 3.10+
- Anthropic API Key (set in .env)

### Local Setup
Clone the repository:
```bash
git clone https://github.com/harshithkv07/interactive-storyengine.git
cd interactive-storyengine
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Set API Key & Run:
```bash
export ANTHROPIC_API_KEY="your-api-key"
python main.py
```

## License
Distributed under the MIT License.
