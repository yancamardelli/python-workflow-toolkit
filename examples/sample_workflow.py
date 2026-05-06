from __future__ import annotations

from pathlib import Path
import csv
import time

from workflow.engine import Workflow
from workflow.task import Task

BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_FILE = BASE_DIR / "data" / "input" / "requests.csv"
OUTPUT_FILE = BASE_DIR / "data" / "output" / "processed_requests.csv"
SUMMARY_FILE = BASE_DIR / "data" / "output" / "workflow_summary.json"


def extract_requests() -> list[dict[str, str]]:
    time.sleep(0.8)
    with INPUT_FILE.open("r", encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def validate_requests() -> list[dict[str, str]]:
    time.sleep(0.8)
    with INPUT_FILE.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    valid_status = {"pending", "approved", "rejected"}
    validated = []
    for row in rows:
        if row["status"].lower() not in valid_status:
            continue
        row["validation_flag"] = "valid"
        validated.append(row)
    return validated


def process_requests() -> list[dict[str, str]]:
    time.sleep(0.8)
    with INPUT_FILE.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    processed = []
    for row in rows:
        if row["status"].lower() == "approved":
            row["automation_action"] = "send_to_next_step"
        elif row["status"].lower() == "pending":
            row["automation_action"] = "wait_for_review"
        else:
            row["automation_action"] = "close_request"
        processed.append(row)
    return processed


def export_results() -> str:
    time.sleep(0.8)
    with INPUT_FILE.open("r", encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))

    output_rows = []
    for row in rows:
        if row["status"].lower() == "approved":
            action = "send_to_next_step"
        elif row["status"].lower() == "pending":
            action = "wait_for_review"
        else:
            action = "close_request"

        output_rows.append(
            {
                "request_id": row["request_id"],
                "request_type": row["request_type"],
                "status": row["status"],
                "automation_action": action,
            }
        )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["request_id", "request_type", "status", "automation_action"],
        )
        writer.writeheader()
        writer.writerows(output_rows)

    return str(OUTPUT_FILE)


def main() -> None:
    workflow = Workflow("Process Automation Demo")
    workflow.add_task(Task("Extract requests", extract_requests, "Reading input data."))
    workflow.add_task(Task("Validate requests", validate_requests, "Checking request status."))
    workflow.add_task(Task("Process requests", process_requests, "Applying automation rules."))
    workflow.add_task(Task("Export results", export_results, "Writing processed output."))

    results = workflow.run()
    workflow.export_summary(results, SUMMARY_FILE)


if __name__ == "__main__":
    main()
