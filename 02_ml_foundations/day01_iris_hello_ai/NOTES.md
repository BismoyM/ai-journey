# Day 1 — Hello, AI 🌸  (ELI5 Notes)

**Date:** 2026-09-02 · **Phase 0: Foundations** · **Time:** ~1 hr

---

## 🧵 The whole day in one sentence
> We taught a computer to tell 3 kinds of flower apart by showing it examples — and then we *tested* it, exactly like QA.

---

## 🧒 ELI5: What is "machine learning"?

Imagine teaching a 5-year-old to sort fruit. You **don't** give rules like
"if round and red and 7cm → apple." Instead you show them a pile of apples and
oranges and say *"this is an apple… this is an orange…"* many times. Soon they
just *know*, even for a fruit they've never seen.

That's machine learning:

| Normal coding | Machine learning |
|---|---|
| You write the rules by hand | The computer **figures out the rules** from examples |
| `data + RULES → answers` | `data + ANSWERS → RULES` |

You give it **examples + right answers**, it gives you back the **rules** (we call that bundle of learned rules a **model**).

---

## 🎯 Today's mission
Sort iris flowers into **3 species** (setosa, versicolor, virginica) using **4 ruler measurements**: sepal length, sepal width, petal length, petal width.
Iris is the "hello world" of AI — small, clean, friendly.

---

## 🧠 5 new words (with real-world examples)

1. **Feature** = a clue / an input.
   *Real world:* guessing someone's age from **height + voice pitch**. Height and voice are features. Here our clues are the 4 flower measurements.

2. **Label** = the correct answer / the name.
   *Real world:* the word "cat" written under a cat photo. Here the label is the species name.

3. **Model** = the "brain" that learned the pattern.
   *Real world:* the kid who can now spot apples. Ours is a `LogisticRegression`.

4. **Training** (`.fit()`) = practising with flashcards until the pattern sticks.
   *Real world:* studying past exam papers.

5. **Prediction** (`.predict()`) = a guess on something brand-new.
   *Real world:* the exam itself — new questions, same learned skill.

---

## 👀 Picture 1 — Every flower is a dot

![Iris scatter](visuals/01_iris_scatter.png)

Each dot is one flower. Left/right = petal length, up/down = petal width.
**See the 3 clumps?** 🟢 setosa sits all alone in the corner (super easy), while
🟠 versicolor and 🟣 virginica are neighbours that slightly touch (a bit trickier).
Because they form clumps, a computer can learn to **draw borders** between them.

> ELI5: it's like kids in a playground naturally standing in 3 friend-groups. Easy to circle each group.

---

## 📊 Picture 2 — The model's report card (Confusion Matrix)

![Confusion matrix](visuals/02_confusion_matrix.png)

Read it like a scoreboard: **rows = the truth, columns = the model's guess.**
- The **diagonal** (top-left → bottom-right) = **got it right.** Big numbers here = good.
- Anything **off** the diagonal = a mistake.

Ours: 10 setosa ✅, 9 versicolor ✅ (1 mixed up as virginica ❌), 10 virginica ✅.
That's **29/30 = 96.7%**.

> ELI5: a spelling test where the diagonal boxes are the words you spelled right.

---

## 🗺️ Picture 3 — The invisible borders it learned

![Decision boundary](visuals/03_decision_boundary.png)

The coloured background is the model's **rule made visible**: *"any flower landing
in the blue zone → setosa, orange zone → versicolor, red zone → virginica."*
The dots are the real flowers. Notice the dots mostly sit in the matching zone —
that's a model that learned well. The one dot on the wrong side = our single mistake.

> ELI5: like drawing chalk circles on the floor so every kid knows which group to stand in.

---

## 🧪 The SDET bridge: "evaluation" IS "testing"

This is your superpower. Everything you know about QA maps 1:1:

| Your QA world | ML world |
|---|---|
| Test data kept separate from dev | **Train/test split** (we hid 20% of flowers) |
| Pass/fail assertion | **Accuracy** ≥ 90% threshold |
| Flaky test hunting | **Reproducibility** (fixed seed = same result) |
| "When it flags a bug, is it real?" | **Precision** |
| "Did we catch all the bugs?" | **Recall** |

**Precision vs Recall, ELI5** (using a fishing net 🎣):
- **Precision** = of the fish in your net, how many are the *right* fish? (fewer junk catches)
- **Recall** = of all the right fish in the lake, how many did your net catch? (fewer misses)

We even wrote a **pytest** that *blocks a bad model* — a real quality gate. 4/4 passed. ✅

---

## 🌍 Where this exact idea ships in real life
- 📧 **Spam filter** — features: words in the email → label: spam / not-spam
- 💳 **Fraud detection** — features: amount, location, time → label: fraud / legit
- 🎬 **Netflix / Spotify** — features: what you watched → label: what you'll like
- 🩺 **Medical scans** — features: pixels → label: healthy / disease
- 📱 **Face unlock** — features: face geometry → label: you / not-you

Same recipe every time: **features → model → prediction → evaluate.**

---

## ⌨️ What I ran today
```bash
uv run python phase0_foundations/day01_hello_ai/train_iris.py       # train + score
uv run pytest phase0_foundations/day01_hello_ai -v                  # 4 quality-gate tests
uv run python phase0_foundations/day01_hello_ai/visualize_iris.py   # make the 3 pictures
```

---

## 🏋️ Mini-exercise (your turn — ~10 min)
1. Open `train_iris.py`. Change `test_size=0.2` to `0.5` (test on half the flowers). Re-run. Does accuracy change? Why might a bigger test set feel "harder"?
2. Change the mystery flower `sample = [[5.1, 3.5, 1.4, 0.2]]` to `[[6.5, 3.0, 5.5, 2.0]]`. What species does it predict? Check it against **Picture 1** — does the zone match?
3. In `test_iris_model.py`, raise the bar to `>= 0.99`. Run the tests. Watch a test **fail** — that's a quality gate doing its job. Then set it back to `0.90`.

*Tell me your answers and I'll check them.* 😄

---

## 🧾 Glossary cheat-sheet
- **Feature** – an input clue (a column)
- **Label / target** – the right answer (what we predict)
- **Model** – the learned rules
- **Fit / train** – learn from examples
- **Predict** – guess on new data
- **Train/test split** – hold out unseen data for honest scoring
- **Accuracy** – % correct
- **Precision** – of things it flagged, how many were right
- **Recall** – of the real ones, how many it caught
- **Confusion matrix** – table of right vs wrong per class
- **Decision boundary** – the borders the model draws between classes

---

**✅ Day 1 done.** Next: **Day 2 — how a model actually "learns" (the practice-and-correct loop), still ELI5, still with pictures.** Say *"Start Day 2"* when ready.
