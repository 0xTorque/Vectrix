
# ==========================================
# TESTPILOT - FINDINGS MODULE
# ==========================================

def create_finding(
    rule_id,
    name,
    category,
    status,
    severity,
    observed_value=None,
    configured_limit=None,
    unit=None,
    timestamp=None,
    message="",
    recommendation=""
):

    finding = {
        "id": rule_id,
        "name": name,
        "category": category,
        "status": status,
        "severity": severity,
        "observed_value": observed_value,
        "configured_limit": configured_limit,
        "unit": unit,
        "timestamp": timestamp,
        "message": message,
        "recommendation": recommendation
    }

    return finding


# ==========================================
# FINDINGS DISPLAY FUNCTION
# ==========================================

def display_findings(findings_list):

    print("\n===== TESTPILOT FINDINGS =====")

    if not findings_list:
        print("No findings generated.")
        return

    for finding in findings_list:

        print("\nRule:", finding["id"])
        print("Name:", finding["name"])
        print("Category:", finding["category"])
        print("Status:", finding["status"])
        print("Severity:", finding["severity"])
        print("Observed Value:", finding["observed_value"])
        print("Configured Limit:", finding["configured_limit"])
        print("Unit:", finding["unit"])
        print("Message:", finding["message"])
        print("Recommendation:", finding["recommendation"])
