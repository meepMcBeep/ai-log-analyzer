import sys

from loader import load_log_file
from analyzer import analyze_lines


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python src/main.py <log_file>")
        sys.exit(1)

    log_file = sys.argv[1]
    lines = load_log_file(log_file)
    results = analyze_lines(lines)

    print("\n=== SUMMARY ===")
    print(f"Total lines: {results['total_lines']}")
    print(f"ERROR count: {results['error_count']}")
    print(f"WARN count: {results['warn_count']}")

    print("\n=== DIAGNOSIS ===")
    print(f"Likely primary issue: {results['likely_primary_issue']}")

    print("\n=== SYMPTOMS ===")
    if results["notable_symptoms"]:
        for i, symptom in enumerate(results["notable_symptoms"], start=1):
            print(f"{i}. {symptom}")
    else:
        print("None detected")

    print("\n=== EVIDENCE (Top suspicious lines) ===")
    for i, line in enumerate(results["top_suspicious_lines"], start=1):
        print(f"{i}. {line}")

    print("\n=== RECOMMENDED CHECKS ===")
    for i, check in enumerate(results["recommended_checks"], start=1):
        print(f"{i}. {check}")


if __name__ == "__main__":
    main()