def analyze_lines(lines: list[str]) -> dict:
    clean_lines = [line.strip() for line in lines]
    error_lines = [line for line in clean_lines if "ERROR" in line]
    warn_lines = [line for line in clean_lines if "WARN" in line]

    likely_primary_issue = "Unknown"

    if any("Database connection timeout" in line for line in error_lines):
        likely_primary_issue = "Database connectivity issue"
    elif error_lines:
        likely_primary_issue = "Application error detected"

    notable_symptoms = []

    if any("Retry" in line for line in clean_lines):
        notable_symptoms.append("Elevated retry behavior detected")

    if any("Upstream service unavailable" in line for line in clean_lines):
        notable_symptoms.append("Upstream dependency outage indicated")

    if any("Failed to fetch user profile" in line for line in clean_lines):
        notable_symptoms.append("User-facing request failures detected")

    recommended_checks = []

    if likely_primary_issue == "Database connectivity issue":
        recommended_checks.extend([
            "Check database availability and connection health",
            "Review recent network or credential changes",
            "Inspect application timeout and retry settings",
        ])
    else:
        recommended_checks.append("Inspect high-frequency error patterns in the log")

    return {
        "total_lines": len(lines),
        "error_count": len(error_lines),
        "warn_count": len(warn_lines),
        "likely_primary_issue": likely_primary_issue,
        "notable_symptoms": notable_symptoms,
        "top_suspicious_lines": error_lines[:5] + warn_lines[:3],
        "recommended_checks": recommended_checks,
    }