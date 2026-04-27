# Daily Reflection Tree Agent

This repository contains the implementation of a deterministic, LLM-free Daily Reflection Tree for the DeepThought Growth Teams assignment. It walks an employee through a structured, 3-axis psychological reflection (Locus, Orientation, Radius) at the end of their day.

## Project Structure

```text
/tree/
  reflection-tree.yaml       # Part A: The structured tree data (26 nodes)
  tree-diagram.md            # Part A: Visual Mermaid.js diagram of the tree
/agent/
  agent.py                   # Part B: Python CLI runner engine
/transcripts/
  persona-1-transcript.md    # Part B: Sample run (Victim/Entitled/Self-centric)
  persona-2-transcript.md    # Part B: Sample run (Victor/Contributing/Altrocentric)
write-up.md                  # Part A: Design rationale & psychology
README.md                    # Setup and execution instructions
```

## Setup & Execution

### Prerequisites
- Python 3.7+
- PyYAML package

### Installation

1. Install PyYAML if you haven't already:
```bash
pip install pyyaml
```

2. Run the agent:
```bash
cd agent
python agent.py
```

## How It Works

The tool is completely deterministic and LLM-free at runtime.
1. `agent.py` parses `reflection-tree.yaml`.
2. It tracks user selections and tallies psychological "signals" (e.g., `axis1:internal += 1`).
3. `decision` nodes use basic Python evaluation to route the user based on their dominant signals.
4. `reflection` and `summary` nodes interpolate the user's previous answers dynamically.

## Design Highlights
- **26 Nodes**: Complete coverage of Locus, Orientation, and Radius axes.
- **No Free Text**: Forced choices prevent vague answers and surface actionable insights.
- **Non-Moralizing**: Reflections are designed to be observational, avoiding shame to maintain psychological safety.
