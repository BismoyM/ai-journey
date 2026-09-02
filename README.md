# 🧠 AI Journey — From SDET to AI / Agentic Engineer

A hands-on, project-driven path from Python/SDET into modern AI, tuned to one goal:
**build, test, evaluate, debug & deploy real AI systems** — using your testing background as a moat.

- **Cadence:** ~1 hr/day, balanced (some theory, lots of building)
- **Machine:** Apple Silicon, Python 3.12 via `uv`
- **Edge we exploit:** QA instinct → evaluation, reproducibility, quality gates from Day 1

> **Core mental model**
> Traditional code: `data + RULES → answers`
> Machine learning: `data + ANSWERS → RULES (the model)`
> Your role shifts from *writing logic* to *curating data + evaluating results* — QA for intelligence.

## 🧭 Start here
| Doc | What it's for |
|-----|---------------|
| [`ROADMAP.md`](ROADMAP.md) | The full adaptive month-by-month plan + projects |
| [`PROGRESS.md`](PROGRESS.md) | Daily log + confidence tracker (🟢🟡🔴) |
| [`KNOWLEDGE.md`](KNOWLEDGE.md) | Cumulative glossary + SDET↔AI map + interview Qs |
| [`notes/`](notes/README.md) | Index of every day's ELI5 notes |

## 🚀 How to run
```bash
uv sync                                                                # install deps (one-time)
uv run python 02_ml_foundations/day01_iris_hello_ai/train_iris.py      # run a lesson
uv run pytest 02_ml_foundations/day01_iris_hello_ai -v                 # run its tests
uv run python 02_ml_foundations/day01_iris_hello_ai/visualize_iris.py  # make its visuals
uv run jupyter lab                                                     # notebooks (later phases)
```

## 🗂️ Structure
```
ai-journey/
├── ROADMAP.md · PROGRESS.md · KNOWLEDGE.md    # plan · tracker · knowledge base
├── 01_python_for_ai/        # numpy/pandas/plotting (light)
├── 02_ml_foundations/       # ML core  ← Day 1 (Iris) lives here
├── 03_deep_learning/        # PyTorch intuition
├── 04_llm_fundamentals/     # LLM internals + LLM engineering
├── 05_rag/                  # retrieval-augmented generation
├── 06_agents/               # agents from scratch
├── 07_langgraph/            # LangChain + LangGraph
├── 08_ai_testing/           # ⭐ AI eval & testing (your moat)
├── 09_llmops/               # production / deployment
├── 10_projects/             # milestone projects P1–P6
├── capstone/                # 🚀 Regression Intelligence Platform
├── notes/ · experiments/ · datasets/ · notebooks/ · visuals/
```
Each lesson is **self-contained** (code + tests + NOTES + visuals together) so it's easy to revisit.

## 🔁 Daily loop
`WHY → ELI5 → SDET connection → Visual → Code → Break it → Test it → Exercise → NOTES.md`

## 🧠 How to drive me
- **"Start Day N"** / **"Next lesson"** — begin the next lesson
- **"ELI5 X again"**, **"more real-world examples of X"** — go deeper
- **"Give me an exercise on X"**, **"check my answer"** — practice
- **"Quiz me on this week"** — review

## ✅ Status
**Day 1 complete** — Iris classifier, 3 visuals, 4 passing quality-gate tests. Next: **Day 2 — how a model learns.**
