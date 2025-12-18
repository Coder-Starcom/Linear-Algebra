

## 🛠️ 1. Matrix Structural Functions

These functions handle the "skeleton" of your data to ensure the math doesn't break.

### `__extract_nodes(matrix)`

* **Purpose:** 🔍 Finding everyone invited to the party.
* **Logic:** It looks at the **columns** (who is being linked to) and the **index** (who is doing the linking) and merges them into one master list of unique names.
* **Why:** If "Website A" links to "Website B," but "Website B" doesn't link to anyone, we still need to make sure "Website B" is tracked as a valid node.

### `__make_square(matrix, keys, default)`

* **Purpose:** ⬛ Making the playground perfectly square.
* **Logic:** It forces the DataFrame to have the exact same list of names for both rows and columns. Any missing data is filled with `0.0`.
* **Why:** You can't perform matrix multiplication unless the dimensions match perfectly ($N \times N$).

---

## ⚖️ 2. Probability Adjustment Functions

These turn raw numbers (like "3 clicks") into mathematical probabilities.

### `__ensure_rows_positive(matrix)`

* **Purpose:** 🕳️ Patching "Black Holes" (Dangling Nodes).
* **Logic:** If a page has no outgoing links (a sum of 0), it fills that row with `1.0`.
* **Why:** We don't want the "surfer" to get stuck in a dead end. By adding 1s, we prepare the row to represent an equal chance of jumping to *any* page in the next step.

### `__normalize_rows(matrix)`

* **Purpose:** 🍰 Slicing the pie.
* **Logic:** It divides every number in a row by that row's total sum.
* **Why:** This ensures every row adds up to exactly `1.0`. Now it's a **Stochastic Matrix**, which is just fancy talk for "a table of probabilities."

---

## 🧠 3. PageRank Core Functions

The actual "intelligence" of the algorithm.

### `__start_state(nodes)`

* **Purpose:** 🏁 The Starting Line.
* **Logic:** It gives every node an equal piece of the pie ($\frac{1}{\text{total nodes}}$).
* **Why:** We start by assuming the surfer is equally likely to be on any page.

### `__integrate_random_surfer(nodes, transition_probabilities, rsp)`

* **Purpose:** 🏄‍♂️ Adding the "Boredom Factor."
* **Logic:**
    * It reduces the real link values slightly.
    * It adds a tiny constant ($\frac{\text{rsp}} { N}$) to every single cell.


* **Why:** This simulates a surfer who usually clicks links but sometimes (15\% of the time) just types a random URL. This keeps the math moving even if the graph has isolated "islands."

---

## 🏎️ 4. The Execution Engine

### `__euclidean_norm(series)`

* **Purpose:** 📏 Measuring the "wobble."
* **Logic:** It calculates the straight-line distance between the old scores and the new scores.
* **Why:** We need to know when the scores have stopped changing so we can stop calculating.

### `power_iteration(...)`

* **Purpose:** 👑 The Grand Conductor.
* **The Flow:**
1. **Prep:** Squaring and cleaning the matrix.
2. **Damp:** Mixing in the Random Surfer.
3. **The Loop:** It repeatedly does `state.dot(matrix)`. Each "lap" updates the importance of every node based on its neighbors.
4. **Brake:** If the change (the `delta`) is smaller than `epsilon`, it stops and returns the final rankings!



---

### 📝 Summary of the "Probability Factory"

| Step | Function | Result 📊 |
| --- | --- | --- |
| 1 | `__make_square` | A perfect grid of all nodes. |
| 2 | `__ensure_rows_positive` | No dead ends allowed. |
| 3 | `__normalize_rows` | Rows sum to 1.0 (valid probabilities). |
| 4 | `__integrate_random_surfer` | Every node can reach every other node. |
| 5 | `power_iteration` | **The Final Rankings!** 🏆 |
