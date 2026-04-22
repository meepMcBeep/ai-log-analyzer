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

    print("=== Log Analysis Summary ===")
    print(f"Total lines: {results['total_lines']}")
    print(f"ERROR count: {results['error_count']}")
    print(f"WARN count: {results['warn_count']}")
    print("Top suspicious lines:")

    for i, line in enumerate(results["top_suspicious_lines"], start=1):
        print(f"{i}. {line}")


if __name__ == "__main__":
    main()