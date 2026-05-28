# Interactive Matrix RREF Visualizer

An interactive educational dashboard for visualizing the complete Gauss-Jordan elimination process used to transform matrices into **Reduced Row Echelon Form (RREF)**.

The system allows users to:

- Upload matrices using `.txt` or `.csv` files
- Interactively edit matrices
- Compute RREF using a custom implementation of Gaussian elimination
- Visualize every elementary row operation step-by-step
- Identify pivot positions
- Compute matrix rank
- Understand linear independence through pivot analysis

---

# Mathematical Objective

The project demonstrates how elementary row operations transform a matrix into its canonical Reduced Row Echelon Form (RREF).

The implementation focuses on:

- Numerical stability
- Pivot selection
- Partial pivoting
- Linear independence detection
- Rank computation
- Educational interpretability

---

# Core Mathematical Concepts

The system uses:

- Gaussian Elimination
- Gauss-Jordan Elimination
- Partial Pivoting
- Elementary Row Operations
- Pivot Columns
- Matrix Rank
- Reduced Row Echelon Form (RREF)

---

# Elementary Row Operations

The algorithm uses three valid row operations:

## 1. Row Swap

\[
R_i \leftrightarrow R_j
\]

Used when the current pivot is zero or numerically unstable.

---

## 2. Row Scaling

\[
R_i \rightarrow \frac{R_i}{a}
\]

Used to normalize pivot values to exactly 1.

---

## 3. Row Elimination

\[
R_i \rightarrow R_i - cR_j
\]

Used to eliminate entries above and below pivot positions.

---

# Algorithm Overview

## Step 1 — Matrix Parsing

The uploaded matrix is parsed from:

- CSV files
- TXT files
- Manual dataframe input

The parser validates:

- Equal row lengths
- Numeric consistency
- Valid matrix dimensions

---

## Step 2 — Partial Pivoting

For each active column:

\[
\text{max\_row} =
\arg\max |a_{ij}|
\]

The algorithm selects the row with the largest absolute coefficient below the current pivot row.

This improves:

- Numerical stability
- Floating-point robustness
- Elimination reliability

---

## Step 3 — Pivot Detection

If a valid non-zero pivot exists:

- The pivot coordinate is stored
- The pivot column becomes linearly independent
- The rank counter increases

Pivot coordinates are highlighted visually in the final RREF matrix.

---

## Step 4 — Pivot Normalization

Each pivot row is scaled:

\[
R_i \rightarrow \frac{R_i}{pivot}
\]

This ensures:

\[
pivot = 1
\]

which is required for canonical RREF form.

---

## Step 5 — Vertical Elimination Sweep

The algorithm removes all entries above and below the pivot:

\[
R_k \rightarrow R_k - factor \cdot R_i
\]

This creates the final RREF structure.

---

# Rank Computation

The rank is computed as:

\[
\text{rank}(A)
=
\text{number of pivot positions}
\]

Each pivot corresponds to a linearly independent row and column.

---

# Numerical Stability

A small tolerance parameter is used:

```python
epsilon = 1e-10
```

This prevents floating-point artifacts such as:

```text
1.224646799×10^-16
```

from being incorrectly treated as non-zero values.

---

# Project Architecture

## 1. File Parsing Engine

Responsible for:

- CSV parsing
- TXT parsing
- Matrix validation
- Dataframe generation

---

## 2. Core RREF Engine

Implements:

- Partial pivoting
- Row swapping
- Pivot normalization
- Full elimination sweep
- Rank computation

---

## 3. Visualization Engine

Converts matrices into:

- Markdown matrix tables
- Pivot-highlighted outputs
- Step-by-step educational timelines

---

## 4. Interactive Gradio Dashboard

Provides:

- Matrix editing
- File uploads
- Interactive execution
- Educational matrix visualization

---

# Visualization Features

## Original Matrix

Displays the initial matrix uploaded by the user.

---

## Final RREF Matrix

Displays the fully reduced matrix after Gauss-Jordan elimination.

Pivot positions are highlighted using cyan color visualization.

---

## Step-by-Step Timeline

Each elementary row operation is recorded with:

- Operation label
- Operation type
- Mathematical explanation
- Intermediate matrix state

This creates a complete educational elimination trace.

---

# Example Supported Inputs

## TXT File

```text
1 2 3
4 5 6
7 8 9
```

OR

```text
1,2,3
4,5,6
7,8,9
```

---

## CSV File

```csv
1,2,3
4,5,6
7,8,9
```

---

# Technology Stack

- Python
- NumPy
- Pandas
- Gradio

---

# Future Improvements

Planned extensions include:

- Animated elimination using Manim
- Column space visualization
- Null space computation
- Determinant computation
- LU decomposition
- Eigenvalue visualization
- Interactive pivot traversal

---

# Educational Goal

The project is designed to bridge:

- theoretical linear algebra
- computational matrix algorithms
- interactive mathematical visualization

with an emphasis on conceptual clarity and algorithmic transparency.

---

# Author

Developed as an educational matrix computation and visualization system focused on algorithmic linear algebra and interactive mathematical learning.
