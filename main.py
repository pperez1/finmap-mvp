import os
from ingestion import extract_columns
from mapping import hybrid_map
from validation import validate

DATA_DIR = "data"


def run_file(file_path):
    try:
        columns, df = extract_columns(file_path)

        mapping_result = hybrid_map(columns)
        validation_result = validate(mapping_result["mapping"])

        return {
            "file": os.path.basename(file_path),
            "status": "SUCCESS",
            "columns": columns,
            "mapping": mapping_result["mapping"],
            "validation": validation_result,
            "confidence": mapping_result.get("confidence", 0),
            "source": mapping_result.get("source", "unknown")
        }

    except Exception as e:
        return {
            "file": os.path.basename(file_path),
            "status": "FAILED",
            "error": str(e)
        }


def run_batch():
    results = []
    summary = {
        "total": 0,
        "success": 0,
        "failed": 0,
        "ai_used": 0,
        "rule_used": 0
    }

    for file in os.listdir(DATA_DIR):
        if not file.endswith(".xlsx"):
            continue

        file_path = os.path.join(DATA_DIR, file)
        print(f"\nProcessing file: {file}")

        result = run_file(file_path)
        results.append(result)

        summary["total"] += 1

        if result["status"] == "SUCCESS":
            summary["success"] += 1

            if result["source"] == "ai":
                summary["ai_used"] += 1
            else:
                summary["rule_used"] += 1

            print_report(result)
        else:
            summary["failed"] += 1
            print(f"FAILED: {result['error']}")

    print_summary(summary)

    return results


def print_report(result):
    print("\n=== FINMAP REPORT ===")
    print(f"File: {result['file']}")
    print(f"Source: {result['source']}")
    print(f"Confidence: {result['confidence']}")

    print("\nMapping:")
    for k, v in result["mapping"].items():
        print(f"  {k} → {v}")

    print("\nValidation:")
    print(result["validation"])
    print("\n------------------------\n")


def print_summary(summary):
    print("\n=== BATCH SUMMARY ===")
    print(f"Total files: {summary['total']}")
    print(f"Success: {summary['success']}")
    print(f"Failed: {summary['failed']}")
    print(f"AI used: {summary['ai_used']}")
    print(f"Rule-based used: {summary['rule_used']}")
    print("\n=====================\n")


if __name__ == "__main__":
    run_batch()