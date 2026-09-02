# 🗺️ ROADMAP — Bismoy's AI Journey (SDET → AI / Agentic Engineer)

> **Mission:** become able to **design, build, test, evaluate, debug, and deploy real AI systems** —
> using ~5.7 years of SDET experience (testing, automation, networking, APIs, debugging) as a **competitive moat**.
>
> **Not the goal:** memorising AI terminology. **The goal:** building real AI systems *independently*.

---

## 🧭 Guiding philosophy (why this plan beats a generic course)

1. **Hands-on first.** Every concept ends in runnable code **and a test**. No multi-day theory dumps.
2. **Fast-track to LLMs.** You ship your **first LLM app in Week 2** — not Month 3. Motivation compounds.
3. **Two interleaved tracks:**
   - **Track A — Applied AI (front-loaded):** LLM APIs → prompts → embeddings → RAG → agents → LangGraph → MCP.
   - **Track B — Foundations (just enough, alongside):** ML → DL intuition → transformer internals.
     We learn only the foundations that make you a *better AI engineer* — not a ML PhD.
4. **Your differentiator gets its own month.** AI **Testing / Evaluation / Observability / Reliability** is where
   `SDET + AI` is rare and highly paid. Thousands can say "I know LangChain"; few can **test, evaluate,
   monitor and debug an AI agent in production**. That's you.
5. **Adaptive.** We speed up where you're strong, slow down where you struggle, and edit this file as the field moves.

---

## 📍 Where you are now

- ✅ **Environment:** `uv` + Python 3.12, git, pytest, numpy/pandas/scikit-learn/matplotlib/jupyter
- ✅ **Day 1 done:** first ML model (Iris) + 4 quality-gate tests + 3 visuals + ELI5 notes
  → `02_ml_foundations/day01_iris_hello_ai/`
- 📍 **Next:** **Day 2 — how a model actually *learns*** (the practice-and-correct loop)

---

## 🌄 The whole map

```
        YOU (Python + SDET)
                 │
                 ▼
          AI Fundamentals
        ┌────────┴────────┐
        ▼                 ▼
  ML Foundations     LLM Applications   ◄── started in Week 2 (early win)
        │                 │
        ▼                 ▼
  Deep Learning     Prompt Engineering
        └────────┬────────┘
                 ▼
            Transformers
                 ▼
        Embeddings → Vector Search → RAG
                 ▼
             AI Agents
        ┌────────┴────────┐
        ▼                 ▼
    LangGraph            MCP
        └────────┬────────┘
                 ▼
          Multi-Agent AI
                 ▼
   AI Evaluation → AI Testing → Observability   ◄── ⭐ your moat
                 ▼
        Production / LLMOps → System Design
                 ▼
   🚀 AI Regression Intelligence Platform (Capstone)
```

---

## ⚙️ Prerequisite decision (needed by **Week 2**, not before)

To build LLM apps you need model access. On your Apple-Silicon Mac:

| Option | Cost | Notes |
|--------|------|-------|
| **A — Ollama (local)** ✅ recommended to start | Free | Runs open models (Llama, Qwen, Mistral) locally, private, great for learning |
| **B — API key (cloud)** | ~$5 covers weeks of learning | OpenAI / Anthropic / Google — highest quality, needed to compare |

**Plan:** start with **Ollama (free)**, add one API key later to compare quality. We'll set this up at the start of Week 2.

---

## 📅 Month-by-month (≈1 hr/day)

### MONTH 1 — Foundations you can't skip + your first LLM app
| Wk | Focus | You build | SDET connection |
|----|-------|-----------|-----------------|
| 1 | Data, features, train/test, metrics, gradient-descent intuition | Iris classifier ✅ → **ML quality-gate harness** (P1 seed) | evaluation = testing; train/test = test-data isolation |
| 2 | **First LLM app:** APIs, system prompts, structured output, tool-calling basics | CLI that calls an LLM and returns structured JSON | prompt = test input; tool call = API call |
| 3 | Prompt engineering + **prompt testing**; intro to embeddings | Prompt test-suite (golden inputs → assertions) | prompt regression = regression testing |
| 4 | Embeddings + semantic search | Semantic search over your own notes/logs | retrieval = knowledge-base search |

### MONTH 2 — RAG + Deep-Learning intuition
| Wk | Focus | You build | SDET connection |
|----|-------|-----------|-----------------|
| 5 | RAG from scratch: chunk → embed → retrieve → generate | Minimal RAG (no framework) | external test dependency |
| 6 | Vector DB (Chroma) + **RAG evaluation** + hallucination control | **P4: RAG Documentation Assistant** | hallucination = unreliable system behaviour |
| 7 | DL intuition (PyTorch): tensors, autograd, tiny NN, **MPS on your Mac** | Neural net trained on Apple GPU | building system behaviour |
| 8 | Transformer/LLM internals: tokens, embeddings, attention, context window | Tokenizer explorer + attention visual | inspecting internals = debugging |

### MONTH 3 — Agents (from scratch → frameworks)
| Wk | Focus | You build | SDET connection |
|----|-------|-----------|-----------------|
| 9 | Agent = LLM + loop. Build **ReAct manually** | Hand-rolled agent loop (no framework) | agent loop = automation workflow |
| 10 | Tools, state, memory | **P2: Network Log AI Analyzer** | tool = API/CLI integration |
| 11 | LangChain essentials (after you understand the manual version) | Rebuild the agent with LangChain | framework *after* fundamentals |
| 12 | LangGraph: nodes, edges, state, **loops**, checkpoints, human-in-the-loop | Agent as a state graph | state machine = test state |

### MONTH 4 — ⭐ Your differentiator: AI Testing/Eval + MCP + Reliability
| Wk | Focus | You build | SDET connection |
|----|-------|-----------|-----------------|
| 13 | AI evaluation: golden datasets, LLM-as-judge, non-determinism | Eval dataset + scorer | non-deterministic testing |
| 14 | Build an **AI Testing Framework** | **P: AI eval / regression harness** | your superpower, productised |
| 15 | **MCP:** build a custom server (git / logs / test-results) | MCP server + agent client | tools/resources = fixtures |
| 16 | Reliability & observability: tracing, retries, guardrails, cost/latency | Instrumented agent | monitoring = observability |

### MONTH 5 — Flagship build
| Wk | Focus | You build |
|----|-------|-----------|
| 17–20 | **P3 / P6: Autonomous Regression Failure Investigator** — LangGraph + tools + RAG + memory + eval + observability | Incrementally, a real agent that reads regression results, inspects logs, checks git/env, forms hypotheses, and reports a ranked root cause |

### MONTH 6 — Production + system design + capstone
| Wk | Focus | You build |
|----|-------|-----------|
| 21–22 | **LLMOps:** FastAPI, Docker, tracing, monitoring, caching, cost | Deploy the investigator as a service |
| 23–24 | **AI system design** + interview practice | Architecture docs for RAG / agent / multi-agent |
| 25–26 | **🚀 Capstone:** AI-Powered Regression Intelligence Platform | Integrate everything + evaluation + demo |

---

## 🛠️ Projects → where they live

| # | Project | Appears | Folder |
|---|---------|---------|--------|
| P1 | ML Model Quality-Testing Framework | Month 1 | `10_projects/` |
| P2 | Network Log AI Analyzer | Month 3 | `10_projects/` |
| P3 | Regression Failure AI Analyzer | Months 3–5 (grows into P6) | `10_projects/` |
| P4 | RAG Documentation Assistant | Month 2 | `10_projects/` |
| P5 | Agentic SDET Copilot | Months 3–4 | `10_projects/` |
| P6 | Autonomous Regression Failure Investigator | Month 5 | `10_projects/` |
| 🚀 | **Capstone: AI Regression Intelligence Platform** | Month 6 | `capstone/` |

---

## 🔁 The daily ritual (every lesson)
`WHY → ELI5 → SDET connection → Visual → Small code → Break it → Test it → Mini-exercise → NOTES.md`

## 🗓️ The weekly ritual (every Friday-ish)
Review the week → quiz → update `PROGRESS.md` confidence → adjust this roadmap.

> This file is **living**. When the field changes or your goals sharpen, we edit it. It is never "final".
