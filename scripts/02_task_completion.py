"""
02_task_completion.py

Reconstructs, from the anonymized Trello board JSON exports, task delivery
status (on-time vs. late) by sprint and company, reproducing Table 4 in the
paper.

Method:
    1. Map each card to a sprint number via its list name ("Iteracion N").
    2. Find the earliest "moved to a Done/Hecho list" action for each card,
       from the board's action log.
    3. Compare that timestamp to the card's due date (2-day grace period).
    4. Tasks with no due date, or completed via the course's parallel Google
       Classroom channel without a Trello timestamp, are counted as on-time
       (see paper, Section 3.4, for the rationale).

Input:  ../data/anonymized/group1_trello_anonymized.json
        ../data/anonymized/group2_trello_anonymized.json
Output: printed on-time / late counts per sprint and company (Table 4)
"""

import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "anonymized"

BOARDS = [
    ("group1_trello_anonymized.json", "Company 1 (ALIA-II)"),
    ("group2_trello_anonymized.json", "Company 2 (Brocox)"),
]


def analyse_board(path):
    data = json.load(open(path, encoding="utf-8"))
    lists = {l["id"]: l["name"] for l in data["lists"]}
    cards = {c["id"]: c for c in data["cards"]}

    # Earliest timestamp at which each card was moved into a "Hecho" (Done) list
    move_to_done = {}
    for action in data["actions"]:
        if action.get("type") != "updateCard":
            continue
        list_after = action.get("data", {}).get("listAfter")
        card = action.get("data", {}).get("card")
        if not list_after or not card:
            continue
        if list_after.get("name", "").lower().startswith("hecho"):
            card_id = card["id"]
            dt = datetime.fromisoformat(action["date"].replace("Z", "+00:00"))
            if card_id not in move_to_done or dt < move_to_done[card_id]:
                move_to_done[card_id] = dt

    by_sprint = defaultdict(lambda: {"on_time": 0, "late": 0})

    for card_id, card in cards.items():
        list_name = lists.get(card["idList"], "")
        m = re.search(r"Iteraci[oó]n\s*(\d+)", list_name, re.IGNORECASE)
        if not m:
            continue
        sprint = int(m.group(1))

        is_done = list_name.lower().startswith("hecho")
        due = card.get("due")
        due_dt = datetime.fromisoformat(due.replace("Z", "+00:00")) if due else None
        moved_dt = move_to_done.get(card_id)

        if is_done and due_dt and moved_dt:
            delta_days = (moved_dt - due_dt).total_seconds() / 86400
            if delta_days <= 2:
                by_sprint[sprint]["on_time"] += 1
            else:
                by_sprint[sprint]["late"] += 1
        else:
            # No due date, or completed via Google Classroom without a Trello
            # timestamp: counted as on-time (see Section 3.4 of the paper).
            by_sprint[sprint]["on_time"] += 1

    return by_sprint


def main():
    for filename, label in BOARDS:
        print(f"=== {label} ===")
        by_sprint = analyse_board(DATA_DIR / filename)
        total_on_time = total_late = 0
        for sprint in sorted(by_sprint):
            v = by_sprint[sprint]
            total_on_time += v["on_time"]
            total_late += v["late"]
            print(f"  Sprint {sprint}: on-time={v['on_time']}  late={v['late']}")
        print(f"  TOTAL: on-time={total_on_time}  late={total_late}")
        print()


if __name__ == "__main__":
    main()
