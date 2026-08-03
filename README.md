# 🚀 AIML-progress: Python Fundamentals

Welcome to the **AIML-progress** repository! This project documents the initial phase of my journey towards Artificial Intelligence & Machine Learning (AIML) by mastering the foundational building blocks of **Python programming**.

---

## 📝 Overview

Before diving into complex neural networks or data pipelines, having a solid grasp of core Python constructs is essential. This repository serves as a learning log and code playground covering variables, strings, data structures (lists, nested lists, tuples, dictionaries, sets), indexing, slicing, and mutable/immutable collections.

---

## 📂 Repository structure & Topics Covered

Here is the breakdown of the concepts learned, along with the corresponding code files:

### 1. 🔤 Strings & Basic Syntax — [`basic_01.py`](file:///d:/anti%20grav%20wrkspace/aiml/basic_01.py)
*   **Variable Types**: Initializing integers, strings, floats, and using `type()` for type checking.
*   **Indexing & Slicing**: Using positive/negative indexing (`name[-1]`) and range slicing (`name[0:10]`).
*   **String Manipulation**: Utilizing string methods like `.upper()`, `.lower()`, `.title()`, `.capitalize()`, and `.replace()`.
*   **Searching & Counting**:
    *   Finding substrings using `.find()` (returns `-1` if not found) and `.rfind()`.
    *   Counting non-overlapping occurrences using `.count()`.
*   **Formatting**: Dynamic string interpolation using f-strings (e.g., `f"{name} is at {text}"`).
*   **Escape Characters**: Formatting text output with tab (`\t`) and newline (`\n`).

### 2. 📋 Lists & Sequence Operations — [`list.py`](file:///d:/anti%20grav%20wrkspace/aiml/list.py)
*   **Concept**: Lists are ordered, mutable collections that allow duplicate elements.
*   **Slicing Techniques**:
    *   Basic bounds (`dataset[2:5]`).
    *   Omitting endpoints (`dataset[:3]` or `dataset[5:]`).
    *   Negative bounds for tail elements (`dataset[-3:]`).
    *   Steps (`dataset[::2]`) and reversing a list using `[::-1]`.
*   **Element Updates**: Modifying individual elements (`labels[1] = "wolf"`) or ranges via slice assignment.
*   **List APIs**:
    *   Adding elements: `.append()` and `.insert()`.
    *   Removing elements: `.remove()`.
    *   Sorting & Ordering: `.sort()` (in-place) and `.reverse()`.

### 3. 🕸️ Nested Lists (Matrices) — [`nestedlist.py`](file:///d:/anti%20grav%20wrkspace/aiml/nestedlist.py)
*   **Multidimensional Lists**: Representing a 2D grid/matrix (e.g., a $3 \times 3$ grid of numbers).
*   **Accessing Nested Data**: Fetching rows (`matrix[1]`) and targeting specific elements (`matrix[1][2]`).
*   **Iteration**: Iterating through nested structures using nested `for` loops.

### 4. 🔒 Tuples & Immutability — [`tuples.py`](file:///d:/anti%20grav%20wrkspace/aiml/tuples.py)
*   **Concept**: Tuples are ordered, immutable collections defined with parentheses `()`.
*   **Key Behavior**: Attempting to alter elements throws a `TypeError`. Perfect for read-only config/constants.
*   **Methods & Ops**: Measuring length with `len()`, accessing values via indexes, and iterating using a loop.

### 5. 📖 Dictionaries (Key-Value Pairs) — [`dictionary.py`](file:///d:/anti%20grav%20wrkspace/aiml/dictionary.py)
*   **Concept**: Dictionaries store data in key-value pairs, are mutable, and enforce unique keys.
*   **Access Methods**: Retrieving values using brackets (`dict[key]`) or safely using `.get(key)`.
*   **Modification**: Adding/updating keys (`dict["stipend"] = 15000`).
*   **Iteration**: Fetching both keys and values using the `.items()` generator in a loop.

### 6. 🌀 Sets (Unique & Unordered) — [`set.py`](file:///d:/anti%20grav%20wrkspace/aiml/set.py)
*   **Concept**: Unordered, unindexed collections that strictly forbid duplicates.
*   **Set Operations**:
    *   Adding elements via `.add()`.
    *   Removing elements via `.remove()` (crashes if missing) or `.discard()` (safe).
    *   **Math Operations**: `.intersection()` (common items) and `.union()` (all unique items).

---

## 🛠️ How to run

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/shauryasingh2005/AIML-progress.git
    cd AIML-progress
    ```

2.  **Run any file**:
    You can run any learning script using Python 3:
    ```bash
    python basic_01.py
    python list.py
    ```

---
*Keep learning, keep progressing! 🚀*
