# 📚 KNOWLEDGE BASE (cumulative)

> Your permanent, re-readable brain. Grows a little every lesson. Written so it still makes sense **6 months from now**.

---

## 🔑 The one mental model

```
Traditional software:  data + RULES   → answers      (you write the rules)
Machine learning:      data + ANSWERS → RULES (model) (the machine writes the rules)
```
Your role shifts from *writing logic* to **curating data + evaluating results** = QA for intelligence.

---

## 🧭 SDET ↔ AI translation table (your cheat map)

| AI concept | Your SDET equivalent |
|------------|----------------------|
| Model | The application / system under test |
| Training (`.fit`) | Building system behaviour |
| Inference (`.predict`) | Runtime execution |
| Dataset | Test data |
| Train/test split | Keeping test data separate from dev |
| Evaluation / metrics | Testing / assertions |
| Model regression | Regression testing |
| Prompt | Test input |
| Prompt evaluation | Test automation |
| Hallucination | Incorrect / flaky output |
| RAG retrieval | Searching a knowledge base / external dependency |
| Agent | Automation framework |
| Tool calling | API / CLI call |
| Agent state | Test state |
| Agent workflow | Automation workflow |
| Observability / tracing | Logging & monitoring |

---

## 📖 Glossary (grows daily)

### Day 1 — Foundations
- **Feature** — an input clue/column (e.g. petal length). *SDET:* a test input field.
- **Label / target** — the correct answer we predict (the species). *SDET:* expected result.
- **Model** — the bundle of learned rules. *SDET:* the app under test.
- **Fit / train** — learn patterns from labelled examples. *SDET:* build behaviour.
- **Predict / inference** — guess on new, unseen data. *SDET:* run the system.
- **Train/test split** — hold out unseen data for honest scoring. *SDET:* isolate test data.
- **Accuracy** — % of predictions correct.
- **Precision** — of the items it flagged as class X, how many really were X (fewer false alarms).
- **Recall** — of all real class-X items, how many it caught (fewer misses).
- **Confusion matrix** — table of actual vs predicted; diagonal = correct.
- **Decision boundary** — the borders a model draws between classes.
- **Reproducibility / random seed** — fixed seed → identical results → non-flaky tests.

---

## ❓ Interview-question bank (grows daily)

### Day 1
1. What's the difference between traditional programming and machine learning?
2. Why must you evaluate a model on data it did **not** train on?
3. Explain precision vs recall with a real example. When do you care more about each?
4. What does a confusion matrix tell you that a single accuracy number doesn't?
5. Why is a fixed random seed important for testing an ML pipeline?

---

## ⚠️ Common mistakes log (grows as we hit them)
- Judging a model by accuracy alone (ignores class imbalance & error *types* → use precision/recall/confusion matrix).
- Evaluating on training data (looks great, lies about real performance).
