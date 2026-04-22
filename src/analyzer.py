def analyze_lines(lines: list[str]) -> dict:
    error_lines = [line.strip() for line in lines if "ERROR" in line]
    warn_lines = [line.strip() for line in lines if "WARN" in line]

    return {
        "total_lines": len(lines),
        "error_count": len(error_lines),
        "warn_count": len(warn_lines),
        "top_suspicious_lines": error_lines[:5] + warn_lines[:3],
    }