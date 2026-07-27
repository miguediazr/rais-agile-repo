"""
01_cronbach_alpha.py

Computes Cronbach's alpha for the RAIS-Agile end-of-course perception
questionnaire (17 items, n = 8), directly from the raw item-level response
matrix (not from an approximated average-covariance formula).

Reproduces the reliability statistics reported in the paper:
    - alpha for the full 17-item instrument
    - alpha restricted to the 10 classical RAIS items (Q1-Q10), reported as
      an exploratory, non-definitive figure given the small sample size

Input: ../data/anonymized/retrospective_survey_responses.csv
Output: printed summary statistics (mean, SD per item; Cronbach's alpha)
"""

import csv
import numpy as np
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "anonymized" / "retrospective_survey_responses.csv"
N_ITEMS = 17


def load_item_matrix(path=DATA_PATH, n_items=N_ITEMS):
    """Load the Q1..Qn Likert-scale responses as an (n_students x n_items) matrix."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)

    q_start = header.index("Q1")
    matrix = []
    for row in rows:
        values = [int(v) for v in row[q_start:q_start + n_items]]
        matrix.append(values)
    return np.array(matrix, dtype=float)


def cronbach_alpha(matrix):
    """Standard Cronbach's alpha, computed from raw item and total-score variances."""
    k = matrix.shape[1]
    item_variances = matrix.var(axis=0, ddof=1)
    total_scores = matrix.sum(axis=1)
    total_variance = total_scores.var(ddof=1)
    return (k / (k - 1)) * (1 - item_variances.sum() / total_variance)


def main():
    data = load_item_matrix()
    n_students, n_items = data.shape

    print(f"Respondents (n): {n_students}")
    print(f"Items: {n_items}")
    print()

    print("Item-level descriptive statistics:")
    for i in range(n_items):
        print(f"  Q{i+1:<2d} mean={data[:, i].mean():.2f}  SD={data[:, i].std(ddof=1):.2f}")
    print()

    alpha_full = cronbach_alpha(data)
    print(f"Cronbach's alpha (all {n_items} items): {alpha_full:.3f}")

    # Exploratory sub-scale: classical 10-item RAIS block (Q1-Q10)
    alpha_classic = cronbach_alpha(data[:, :10])
    print(f"Cronbach's alpha (Q1-Q10 classical RAIS block, exploratory, n={n_students}): {alpha_classic:.3f}")
    print("  NOTE: this sub-scale estimate is reported for transparency only; with n=8 it")
    print("  should not be treated as a stable population estimate (see paper, Section 4.1).")


if __name__ == "__main__":
    main()
