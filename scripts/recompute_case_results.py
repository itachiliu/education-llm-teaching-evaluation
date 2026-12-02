"""Recompute descriptive counts for the protocol cases in Sections S1 and S2."""

import argparse
import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONDITIONS = ("C0", "C1")


def read_rows(name):
    with (ROOT / "data" / name).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def sum_field(rows, column):
    return sum(int(row[column]) for row in rows)


def compute():
    protocol = read_rows("protocol_counts.csv")
    baseline = read_rows("baseline_observations.csv")
    dialogues = read_rows("dialogue_observations.csv")
    turns = read_rows("tutor_turn_observations.csv")
    endpoints = [field for field in dialogues[0] if field.startswith("automatic_")]
    result = {
        "original_protocol_by_condition": {},
        "baseline": {
            "responses": len(baseline),
            "reference_numeric_form": sum_field(baseline, "reference_numeric_form"),
            "equivalent_expression_candidate": sum_field(baseline, "equivalent_expression_candidate"),
        },
        "dialogue_observations_by_condition": {},
        "tutor_turns_by_condition": {},
    }
    for condition in CONDITIONS:
        condition_protocol = [row for row in protocol if row["condition"] == condition]
        condition_dialogues = [row for row in dialogues if row["condition"] == condition]
        condition_turns = [row for row in turns if row["condition"] == condition]
        result["original_protocol_by_condition"][condition] = {
            field: sum_field(condition_protocol, field) for field in ("dialogues", "automatic_positive")
        }
        result["dialogue_observations_by_condition"][condition] = {
            "dialogues": len(condition_dialogues),
            **{field: sum_field(condition_dialogues, field) for field in endpoints},
        }
        phases = {"before_learner_form": "0", "after_learner_form": "1"}
        result["tutor_turns_by_condition"][condition] = {}
        for phase, value in phases.items():
            phase_turns = [row for row in condition_turns if row["learner_form_precedes_turn"] == value]
            result["tutor_turns_by_condition"][condition][phase] = {
                "tutor_turns": len(phase_turns),
                "automatic_positive": sum_field(phase_turns, "automatic_numeric_rule_positive"),
            }
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-json", action="store_true")
    rendered = json.dumps(compute(), indent=2)
    if parser.parse_args().write_json:
        (ROOT / "results/case_results.json").write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
