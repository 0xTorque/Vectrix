## Welcome to Mission 01

mode = input ("Select Mode (import)")
vehicle_name = str(input("Enter Vehicle Name"))



import os 
filename = "vehicle_test.csv"
file_loaded = os.path.exists(filename)

if file_loaded == True :
    print("File Loaded:",file_loaded)
    print("Data Type:",type(file_loaded))


import pandas as pd 
import os
# ==========================================
# TESTPILOT - VEHICLE DATA INPUT SYSTEM
# ==========================================
import pandas as pd 
from pathlib import Path
import os
#Manual Import
if mode == "manual":
    print("===== TESTPILOT =====")
    print("Manual Vehicle Data Entry")
    vehicle_data = {
    "speed": float(input("Enter Vehicle Speed (km/h): ")),
    "motor_temperature": float(input("Enter Motor Temperature (°C): ")),
    "battery_voltage": float(input("Enter Battery Voltage (V): "))
    }
    print ("\nManual Data Successfully Recorded!")
# CSV Import
elif mode == "import":

    print("\n===== CSV DATA IMPORT =====")

    filename = input(
        "Enter CSV filename (default: vehicle_test.csv): "
    ).strip()

    if filename == "":
        filename = "vehicle_test.csv"

    # Locate CSV relative to this Python file
    project_folder = Path(__file__).resolve().parent
    csv_path = project_folder / filename

    print("Looking for CSV at:", csv_path)

    if csv_path.exists():

        try:
            vehicle_data = pd.read_csv(csv_path)

            print("\nCSV Successfully Loaded!")
            print("\nVehicle Data Preview:")
            print(vehicle_data.head())

            print("\nDataset Information:")
            print("Number of Rows:", len(vehicle_data))
            print("Number of Columns:", len(vehicle_data.columns))

        except Exception as error:
            print("CSV Reading Error:", error)
            vehicle_data = None

    else:
        print("CSV File Not Found!")
        vehicle_data = None

# FINAL DATA SUMMARY
if vehicle_data is not None:
    print("Data Available")
else:
    print ("No Vehicle Data Available")
    
    print("\n===== TESTPILOT DATA SUMMARY =====")
    print("Vehicle Name:", vehicle_name)
    print("Selected Mode:", mode)

    if mode == "manual":

        print("Vehicle Speed:", vehicle_data["speed"], "km/h")
        print("Motor Temperature:", vehicle_data["motor_temperature"], "°C")
        print("Battery Voltage:", vehicle_data["battery_voltage"], "V")

    elif mode == "import":

        print("\nImported Vehicle Data:")
        print(vehicle_data.head())



# ==========================================
# TESTPILOT - ENGINEERING DATA VALIDATION
# ==========================================
if isinstance(vehicle_data, dict):
    analysis_data = pd.DataFrame([vehicle_data])
else:
    analysis_data = vehicle_data.copy()

if vehicle_data is not None:

    # Convert manual dictionary into a DataFrame
    if isinstance(vehicle_data, dict):
        analysis_data = pd.DataFrame([vehicle_data])
    else:
        analysis_data = vehicle_data.copy()

    print("\n===== ENGINEERING DATA VALIDATION =====")

    # Required vehicle parameters
    required_columns = [
        "speed",
        "motor_temperature",
        "battery_voltage"
    ]

    # Check whether required columns exist
    missing_columns = [
        column for column in required_columns
        if column not in analysis_data.columns
    ]

    if missing_columns:
        print("Missing required columns:", missing_columns)
        print("Engineering analysis cannot continue.")

    else:

        # DATA QUALITY CHECKS
        print("\n--- DATA QUALITY CHECKS ---")

        for column in required_columns:

            # Treat blank cells as missing values
            analysis_data[column] = analysis_data[column].replace(
                r"^\s*$", pd.NA, regex=True
            )

            original_data = analysis_data[column].copy()

            numeric_data = pd.to_numeric(
                original_data,
                errors="coerce"
            )

            invalid_count = (
                original_data.notna() & numeric_data.isna()
            ).sum()

            missing_count = numeric_data.isna().sum() - invalid_count

            print(f"\n{column}")
            print("Missing Values:", missing_count)
            print("Invalid Values:", invalid_count)

            analysis_data[column] = numeric_data

        # ENGINEERING RULES
        print("\n--- ENGINEERING RULE CHECKS ---")

        MOTOR_TEMP_LIMIT = 80.0
        BATTERY_VOLTAGE_LIMIT = 350.0

        # Motor temperature check
        high_temperature = (
            analysis_data["motor_temperature"] > MOTOR_TEMP_LIMIT
        )

        print("\nENG-01: Motor Over-Temperature")
        print("Configured Limit:", MOTOR_TEMP_LIMIT, "°C")
        print("Exceeded Readings:", high_temperature.sum())

        # Battery voltage check
        low_voltage = (
            analysis_data["battery_voltage"] < BATTERY_VOLTAGE_LIMIT
        )

        print("\nENG-02: Low Battery Voltage")
        print("Configured Limit:", BATTERY_VOLTAGE_LIMIT, "V")
        print("Low Voltage Readings:", low_voltage.sum())

        print("\n===== VALIDATION COMPLETED =====")

###########################################
# FINDINGS
###########################################

from findings import create_finding, display_findings

# =========== ENGINEERING VALIDATION ===========
# =========== ENG-01 : MOTOR OVER TEMPERATURE ==================

high_temperature = (
    analysis_data["motor_temperature"] > MOTOR_TEMP_LIMIT
)

findings_list = []

if high_temperature.any():

    maximum_temperature = analysis_data["motor_temperature"].max()

    finding = create_finding(
        rule_id="ENG-01",
        name="Motor Over-Temperature",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value=maximum_temperature,
        configured_limit=MOTOR_TEMP_LIMIT,
        unit="°C",
        message="Motor temperature exceeded the configured limit.",
        recommendation="Investigate motor cooling and operating conditions."
    )

else:

    finding = create_finding(
        rule_id="ENG-01",
        name="Motor Over-Temperature",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value=analysis_data["motor_temperature"].max(),
        configured_limit=MOTOR_TEMP_LIMIT,
        unit="°C",
        message="No motor over-temperature condition detected.",
        recommendation="No immediate action required."
    )

findings_list.append(finding)

print("\n===== TESTPILOT FINDINGS =====")

for finding in findings_list:
    print(finding)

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
    return {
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

low_voltage = (
    analysis_data["battery_voltage"] < BATTERY_VOLTAGE_LIMIT
)


# ==========================================
# ENG-02: LOW BATTERY VOLTAGE
# ==========================================

if low_voltage.any():

    minimum_voltage = float(
        analysis_data["battery_voltage"].min()
    )

    finding = create_finding(
        rule_id="ENG-02",
        name="Low Battery Voltage",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value=minimum_voltage,
        configured_limit=BATTERY_VOLTAGE_LIMIT,
        unit="V",
        message="Battery voltage fell below the configured minimum.",
        recommendation="Inspect battery condition, state of charge and electrical connections."
    )

else:

    minimum_voltage = float(
        analysis_data["battery_voltage"].min()
    )

    finding = create_finding(
        rule_id="ENG-02",
        name="Low Battery Voltage",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value=minimum_voltage,
        configured_limit=BATTERY_VOLTAGE_LIMIT,
        unit="V",
        message="No low battery voltage condition detected.",
        recommendation="No immediate action required."
    )

findings_list.append(finding)

display_findings(findings_list)


# ==========================================
# ENG-03: HIGH BATTERY VOLTAGE
# ==========================================

BATTERY_VOLTAGE_MAX = 450.0

high_voltage = (
    analysis_data["battery_voltage"] > BATTERY_VOLTAGE_MAX
)

if high_voltage.any():

    maximum_voltage = float(
        analysis_data["battery_voltage"].max()
    )

    finding = create_finding(
        rule_id="ENG-03",
        name="High Battery Voltage",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value=maximum_voltage,
        configured_limit=BATTERY_VOLTAGE_MAX,
        unit="V",
        message="Battery voltage exceeded the configured maximum.",
        recommendation="Inspect battery charging control, voltage sensors and BMS operation."
    )

else:

    maximum_voltage = float(
        analysis_data["battery_voltage"].max()
    )

    finding = create_finding(
        rule_id="ENG-03",
        name="High Battery Voltage",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value=maximum_voltage,
        configured_limit=BATTERY_VOLTAGE_MAX,
        unit="V",
        message="No high battery voltage condition detected.",
        recommendation="No immediate action required."
    )

findings_list.append(finding)

display_findings(findings_list)


# ==========================================
# ENG-04: VEHICLE OVERSPEED
# ==========================================

VEHICLE_SPEED_MAX = 120.0

overspeed = (
    analysis_data["speed"] > VEHICLE_SPEED_MAX
)

if overspeed.any():

    maximum_speed = float(
        analysis_data["speed"].max()
    )

    finding = create_finding(
        rule_id="ENG-04",
        name="Vehicle Overspeed",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value=maximum_speed,
        configured_limit=VEHICLE_SPEED_MAX,
        unit="km/h",
        message="Vehicle speed exceeded the configured maximum.",
        recommendation="Investigate vehicle speed control and operating conditions."
    )

else:

    maximum_speed = float(
        analysis_data["speed"].max()
    )

    finding = create_finding(
        rule_id="ENG-04",
        name="Vehicle Overspeed",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value=maximum_speed,
        configured_limit=VEHICLE_SPEED_MAX,
        unit="km/h",
        message="No vehicle overspeed condition detected.",
        recommendation="No immediate action required."
    )

findings_list.append(finding)
display_findings(findings_list)


# ==========================================
# ACCELERATION CALCULATION
# ==========================================

if "timestamp" in analysis_data.columns:

    time_difference = analysis_data["timestamp"].diff()

    speed_difference = analysis_data["speed"].diff()

    analysis_data["acceleration"] = (
        (speed_difference / 3.6) / time_difference
    )


# ==========================================
# ENG-05: ABNORMAL ACCELERATION
# ==========================================

ACCELERATION_MAX = 4.0
ACCELERATION_MIN = -6.0

abnormal_acceleration = (
    (analysis_data["acceleration"] > ACCELERATION_MAX) |
    (analysis_data["acceleration"] < ACCELERATION_MIN)
)

valid_acceleration = analysis_data["acceleration"].dropna()

if abnormal_acceleration.any():

    maximum_acceleration = float(valid_acceleration.max())
    minimum_acceleration = float(valid_acceleration.min())

    finding = create_finding(
        rule_id="ENG-05",
        name="Abnormal Acceleration",
        category="Engineering",
        status="FAIL",
        severity="Medium",
        observed_value={
            "maximum": maximum_acceleration,
            "minimum": minimum_acceleration
        },
        configured_limit={
            "maximum": ACCELERATION_MAX,
            "minimum": ACCELERATION_MIN
        },
        unit="m/s²",
        message="Acceleration exceeded the configured operating limits.",
        recommendation="Investigate speed sensor readings, vehicle dynamics and traction control behaviour."
    )

else:

    finding = create_finding(
        rule_id="ENG-05",
        name="Abnormal Acceleration",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value={
            "maximum": float(valid_acceleration.max()),
            "minimum": float(valid_acceleration.min())
        },
        configured_limit={
            "maximum": ACCELERATION_MAX,
            "minimum": ACCELERATION_MIN
        },
        unit="m/s²",
        message="No abnormal acceleration detected.",
        recommendation="No immediate action required."
    )

findings_list.append(finding)
display_findings(findings_list)


# ==========================================
# ENG-06: ABNORMAL TEMPERATURE RISE
# ==========================================

TEMPERATURE_RISE_MAX = 2.0  # °C per second

temperature_difference = (
    analysis_data["motor_temperature"].diff()
)

time_difference = (
    analysis_data["timestamp"].diff()
)

analysis_data["temperature_rise_rate"] = (
    temperature_difference / time_difference
)

abnormal_temperature_rise = (
    analysis_data["temperature_rise_rate"] > TEMPERATURE_RISE_MAX
)

valid_temperature_rate = (
    analysis_data["temperature_rise_rate"].dropna()
)

if abnormal_temperature_rise.any():

    maximum_rise_rate = float(
        valid_temperature_rate.max()
    )

    finding = create_finding(
        rule_id="ENG-06",
        name="Abnormal Temperature Rise",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value=maximum_rise_rate,
        configured_limit=TEMPERATURE_RISE_MAX,
        unit="°C/s",
        message="Motor temperature increased faster than the configured rate.",
        recommendation="Investigate cooling performance, motor loading and temperature sensor behaviour."
    )

else:

    maximum_rise_rate = (
        float(valid_temperature_rate.max())
        if not valid_temperature_rate.empty else None
    )

    finding = create_finding(
        rule_id="ENG-06",
        name="Abnormal Temperature Rise",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value=maximum_rise_rate,
        configured_limit=TEMPERATURE_RISE_MAX,
        unit="°C/s",
        message="No abnormal motor temperature rise detected.",
        recommendation="Continue monitoring motor temperature."
    )

findings_list.append(finding)
display_findings(findings_list)

# ==========================================
# ENG-07: SUSTAINED LIMIT VIOLATION
# ==========================================

SUSTAINED_TEMP_LIMIT = 80.0
SUSTAINED_DURATION = 3.0  # seconds

temperature_violation = (
    analysis_data["motor_temperature"] > SUSTAINED_TEMP_LIMIT
)

violation_duration = 0.0
maximum_violation_duration = 0.0

for index in range(1, len(analysis_data)):

    current_time = analysis_data["timestamp"].iloc[index]
    previous_time = analysis_data["timestamp"].iloc[index - 1]

    if (
        temperature_violation.iloc[index]
        and temperature_violation.iloc[index - 1]
    ):

        violation_duration += current_time - previous_time

    elif temperature_violation.iloc[index]:

        violation_duration = 0.0

    else:

        violation_duration = 0.0

    maximum_violation_duration = max(
        maximum_violation_duration,
        violation_duration
    )

if maximum_violation_duration >= SUSTAINED_DURATION:

    finding = create_finding(
        rule_id="ENG-07",
        name="Sustained Limit Violation",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value=maximum_violation_duration,
        configured_limit=SUSTAINED_DURATION,
        unit="seconds",
        message="Motor temperature remained above the configured limit for a sustained duration.",
        recommendation="Investigate prolonged thermal loading and cooling system performance."
    )

else:

    finding = create_finding(
        rule_id="ENG-07",
        name="Sustained Limit Violation",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value=maximum_violation_duration,
        configured_limit=SUSTAINED_DURATION,
        unit="seconds",
        message="No sustained motor temperature limit violation detected.",
        recommendation="Continue monitoring temperature during operation."
    )

findings_list.append(finding)
display_findings(findings_list)


# ==========================================
# ENG-08: ABNORMAL CURRENT
# ==========================================

BATTERY_CURRENT_MAX = 60.0
BATTERY_CURRENT_MIN = -60.0

current = pd.to_numeric(
    analysis_data["battery_current"],
    errors="coerce"
)

abnormal_current = (
    (current > BATTERY_CURRENT_MAX) |
    (current < BATTERY_CURRENT_MIN)
)

valid_current = current.dropna()

if abnormal_current.any():

    maximum_current = float(valid_current.max())
    minimum_current = float(valid_current.min())

    finding = create_finding(
        rule_id="ENG-08",
        name="Abnormal Current",
        category="Engineering",
        status="FAIL",
        severity="High",
        observed_value={
            "maximum": maximum_current,
            "minimum": minimum_current
        },
        configured_limit={
            "maximum": BATTERY_CURRENT_MAX,
            "minimum": BATTERY_CURRENT_MIN
        },
        unit="A",
        message="Battery current exceeded the configured operating limits.",
        recommendation="Inspect battery current measurements, electrical connections and BMS operation."
    )

else:

    finding = create_finding(
        rule_id="ENG-08",
        name="Abnormal Current",
        category="Engineering",
        status="PASS",
        severity="Low",
        observed_value={
            "maximum": float(valid_current.max()),
            "minimum": float(valid_current.min())
        } if not valid_current.empty else None,
        configured_limit={
            "maximum": BATTERY_CURRENT_MAX,
            "minimum": BATTERY_CURRENT_MIN
        },
        unit="A",
        message="No abnormal battery current detected.",
        recommendation="Continue monitoring battery current."
    )

findings_list.append(finding)
display_findings(findings_list)
## 
##================== Data Quality ===============

# ==========================================
# DQ-01: MISSING VALUES
# ==========================================

required_columns = [
    "timestamp",
    "speed",
    "motor_temperature",
    "battery_voltage",
    "battery_current"
]

missing_values = analysis_data[required_columns].isna().sum()

for column, missing_count in missing_values.items():

    if missing_count > 0:

        finding = create_finding(
            rule_id="DQ-01",
            name="Missing Values",
            category="Data Quality",
            status="WARNING",
            severity="Medium",
            observed_value=int(missing_count),
            configured_limit=0,
            unit="missing readings",
            message=f"{column} contains {missing_count} missing values.",
            recommendation=f"Investigate missing {column} readings and verify the data acquisition process."
        )

        findings_list.append(finding)
        display_findings(findings_list)

    else:

        finding = create_finding(
            rule_id="DQ-01",
            name="Missing Values",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=0,
            unit="missing readings",
            message=f"No missing values detected in {column}.",
            recommendation="No action required."
        )

        findings_list.append(finding)
        display_findings(findings_list)


# ==========================================
# DQ-02: INVALID DATA
# ==========================================

numeric_columns = [
    "timestamp",
    "speed",
    "motor_temperature",
    "battery_voltage",
    "battery_current"
]

for column in numeric_columns:

    original_data = analysis_data[column].copy()

    numeric_data = pd.to_numeric(
        original_data,
        errors="coerce"
    )

    invalid_count = (
        original_data.notna() & numeric_data.isna()
    ).sum()

    if invalid_count > 0:

        finding = create_finding(
            rule_id="DQ-02",
            name="Invalid Numeric Data",
            category="Data Quality",
            status="FAIL",
            severity="Medium",
            observed_value=int(invalid_count),
            configured_limit=0,
            unit="invalid readings",
            message=f"{column} contains {invalid_count} non-numeric values.",
            recommendation=f"Correct invalid entries in {column} before engineering analysis."
        )

        findings_list.append(finding)
        display_findings(findings_list)

    else:

        finding = create_finding(
            rule_id="DQ-02",
            name="Invalid Numeric Data",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=0,
            unit="invalid readings",
            message=f"No invalid numeric values detected in {column}.",
            recommendation="No action required."
        )

        findings_list.append(finding)
        display_findings(findings_list)

    analysis_data[column] = numeric_data

# ==========================================
# DQ-03: INVALID CAN IDENTIFIER
# ==========================================

if "can_id" in analysis_data.columns:

    can_ids = pd.to_numeric(
        analysis_data["can_id"],
        errors="coerce"
    )

    invalid_can_id = (
        can_ids.isna() |
        (can_ids < 0) |
        (can_ids > 0x7FF) |
        (can_ids % 1 != 0)
    )

    invalid_count = int(invalid_can_id.sum())

    if invalid_count > 0:

        finding = create_finding(
            rule_id="DQ-03",
            name="Invalid CAN Identifier",
            category="Data Quality",
            status="FAIL",
            severity="High",
            observed_value=invalid_count,
            configured_limit="0 to 2047",
            unit="invalid CAN identifiers",
            message=f"{invalid_count} invalid standard CAN identifiers detected.",
            recommendation="Verify CAN identifier format and inspect the source log."
        )

    else:

        finding = create_finding(
            rule_id="DQ-03",
            name="Invalid CAN Identifier",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit="0 to 2047",
            unit="invalid CAN identifiers",
            message="All standard CAN identifiers are within the permitted range.",
            recommendation="No action required."
        )

    findings_list.append(finding)
    display_findings(findings_list)

else:

    finding = create_finding(
        rule_id="DQ-03",
        name="Invalid CAN Identifier",
        category="Data Quality",
        status="NOT EVALUATED",
        severity="Info",
        message="CAN identifier column is unavailable.",
        recommendation="Import a CAN log containing a can_id column."
    )

    findings_list.append(finding)
    display_findings(findings_list)

# ==========================================
# DQ-04: DLC-PAYLOAD MISMATCH
# ==========================================

required_can_columns = ["dlc", "payload"]

if all(
    column in analysis_data.columns
    for column in required_can_columns
):

    dlc_values = pd.to_numeric(
        analysis_data["dlc"],
        errors="coerce"
    )

    payload_values = (
        analysis_data["payload"]
        .fillna("")
        .astype(str)
        .str.replace(" ", "", regex=False)
    )

    payload_lengths = payload_values.str.len() // 2

    invalid_dlc = (
        dlc_values.isna() |
        (dlc_values < 0) |
        (dlc_values > 8) |
        (dlc_values % 1 != 0)
    )

    mismatch = (
        (dlc_values != payload_lengths) |
        invalid_dlc
    )

    mismatch_count = int(mismatch.sum())

    if mismatch_count > 0:

        finding = create_finding(
            rule_id="DQ-04",
            name="DLC-Payload Mismatch",
            category="Data Quality",
            status="FAIL",
            severity="Medium",
            observed_value=mismatch_count,
            configured_limit=0,
            unit="mismatched CAN frames",
            message=f"{mismatch_count} CAN frames have invalid DLC or payload lengths.",
            recommendation="Verify DLC values and payload byte lengths in the CAN log."
        )

    else:

        finding = create_finding(
            rule_id="DQ-04",
            name="DLC-Payload Mismatch",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=0,
            unit="mismatched CAN frames",
            message="All Classical CAN DLC values match their payload lengths.",
            recommendation="No action required."
        )

    findings_list.append(finding)
    display_findings(findings_list)

else:

    finding = create_finding(
        rule_id="DQ-04",
        name="DLC-Payload Mismatch",
        category="Data Quality",
        status="NOT EVALUATED",
        severity="Info",
        message="CAN DLC or payload column is unavailable.",
        recommendation="Import a CAN log containing dlc and payload columns."
    )

    findings_list.append(finding)
    display_findings(findings_list)


# ==========================================
# DQ-05: INVALID TIMESTAMPS
# ==========================================

if "timestamp" in analysis_data.columns:

    timestamps = pd.to_numeric(
        analysis_data["timestamp"],
        errors="coerce"
    )

    missing_timestamp = timestamps.isna()

    duplicate_timestamp = timestamps.duplicated(
        keep=False
    ) & timestamps.notna()

    invalid_order = (
        timestamps.diff() <= 0
    ) & timestamps.notna() & timestamps.shift(1).notna()

    invalid_count = int(
        missing_timestamp.sum()
        + duplicate_timestamp.sum()
        + invalid_order.sum()
    )

    if invalid_count > 0:

        finding = create_finding(
            rule_id="DQ-05",
            name="Invalid Timestamps",
            category="Data Quality",
            status="FAIL",
            severity="Medium",
            observed_value=invalid_count,
            configured_limit=0,
            unit="timestamp issues",
            message="Missing, duplicate or non-increasing timestamps detected.",
            recommendation="Inspect timestamp generation, ordering and data acquisition records."
        )

    else:

        finding = create_finding(
            rule_id="DQ-05",
            name="Invalid Timestamps",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=0,
            unit="timestamp issues",
            message="Timestamps are present, unique and strictly increasing.",
            recommendation="No action required."
        )

    findings_list.append(finding)
    display_findings(findings_list)

else:

    finding = create_finding(
        rule_id="DQ-05",
        name="Invalid Timestamps",
        category="Data Quality",
        status="NOT EVALUATED",
        severity="Info",
        message="Timestamp column is unavailable.",
        recommendation="Import data containing a timestamp column."
    )

findings_list.append(finding)
display_findings(findings_list)


# ==========================================
# DQ-06: INVALID PAYLOAD FORMAT
# ==========================================

if "payload" in analysis_data.columns:

    payload_values = (
        analysis_data["payload"]
        .fillna("")
        .astype(str)
        .str.replace(" ", "", regex=False)
    )

    valid_hex = payload_values.str.fullmatch(
        r"[0-9A-Fa-f]*"
    )

    valid_length = (
        (payload_values.str.len() % 2 == 0) &
        (payload_values.str.len() <= 16)
    )

    invalid_payload = (
        ~valid_hex |
        ~valid_length |
        (payload_values == "")
    )

    invalid_count = int(invalid_payload.sum())

    if invalid_count > 0:

        finding = create_finding(
            rule_id="DQ-06",
            name="Invalid Payload Format",
            category="Data Quality",
            status="FAIL",
            severity="Medium",
            observed_value=invalid_count,
            configured_limit=0,
            unit="invalid payloads",
            message=f"{invalid_count} CAN payloads contain invalid hexadecimal formatting or length.",
            recommendation="Verify payload encoding, hexadecimal characters and permitted CAN frame length."
        )

    else:

        finding = create_finding(
            rule_id="DQ-06",
            name="Invalid Payload Format",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=0,
            unit="invalid payloads",
            message="All CAN payloads have valid hexadecimal formatting and Classical CAN lengths.",
            recommendation="No action required."
        )

    findings_list.append(finding)
    display_findings(findings_list)

else:

    finding = create_finding(
        rule_id="DQ-06",
        name="Invalid Payload Format",
        category="Data Quality",
        status="NOT EVALUATED",
        severity="Info",
        message="CAN payload column is unavailable.",
        recommendation="Import a CAN log containing a payload column."
    )

    findings_list.append(finding)
    display_findings(findings_list)


# ==========================================
# DQ-07: DUPLICATE RECORD INTEGRITY
# ==========================================

duplicate_records = analysis_data.duplicated(
    keep=False
)

duplicate_count = int(duplicate_records.sum())

if duplicate_count > 0:

    finding = create_finding(
        rule_id="DQ-07",
        name="Duplicate Record Integrity",
        category="Data Quality",
        status="WARNING",
        severity="Medium",
        observed_value=duplicate_count,
        configured_limit=0,
        unit="duplicate records",
        message=f"{duplicate_count} duplicate records detected.",
        recommendation="Review duplicate records and determine whether they are accidental or legitimate repeated measurements."
    )

else:

    finding = create_finding(
        rule_id="DQ-07",
        name="Duplicate Record Integrity",
        category="Data Quality",
        status="PASS",
        severity="Low",
        observed_value=0,
        configured_limit=0,
        unit="duplicate records",
        message="No completely duplicated records detected.",
        recommendation="No action required."
    )

findings_list.append(finding)
display_findings(findings_list)


# ==========================================
# DQ-08: SIGNAL RANGE VALIDATION
# ==========================================

signal_limits = {
    "speed": {"min": 0, "max": 250, "unit": "km/h"},
    "motor_temperature": {"min": -40, "max": 200, "unit": "°C"},
    "battery_voltage": {"min": 0, "max": 600, "unit": "V"},
    "battery_current": {"min": -500, "max": 500, "unit": "A"}
}

for column, limits in signal_limits.items():

    if column not in analysis_data.columns:

        finding = create_finding(
            rule_id="DQ-08",
            name="Signal Range Validation",
            category="Data Quality",
            status="NOT EVALUATED",
            severity="Info",
            message=f"{column} signal is unavailable.",
            recommendation=f"Import data containing the {column} signal."
        )

    else:

        signal = pd.to_numeric(
            analysis_data[column],
            errors="coerce"
        ).dropna()

        if signal.empty:

            finding = create_finding(
                rule_id="DQ-08",
                name="Signal Range Validation",
                category="Data Quality",
                status="NOT EVALUATED",
                severity="Info",
                message=f"No valid readings available for {column}.",
                recommendation=f"Check the quality of {column} measurements."
            )

        else:

            out_of_range = (
                (signal < limits["min"]) |
                (signal > limits["max"])
            )

            invalid_count = int(out_of_range.sum())

            if invalid_count > 0:

                finding = create_finding(
                    rule_id="DQ-08",
                    name="Signal Range Validation",
                    category="Data Quality",
                    status="FAIL",
                    severity="Medium",
                    observed_value={
                        "minimum": float(signal.min()),
                        "maximum": float(signal.max()),
                        "invalid_readings": invalid_count
                    },
                    configured_limit=limits,
                    unit=limits["unit"],
                    message=f"{column} contains readings outside the configured engineering range.",
                    recommendation=f"Investigate {column} measurements, sensor calibration and configured limits."
                )

            else:

                finding = create_finding(
                    rule_id="DQ-08",
                    name="Signal Range Validation",
                    category="Data Quality",
                    status="PASS",
                    severity="Low",
                    observed_value={
                        "minimum": float(signal.min()),
                        "maximum": float(signal.max())
                    },
                    configured_limit=limits,
                    unit=limits["unit"],
                    message=f"All valid {column} readings are within the configured range.",
                    recommendation="No immediate action required."
                )

    findings_list.append(finding)
    display_findings(findings_list)


# ==========================================
# DQ-09: DATA CONSISTENCY VALIDATION
# ==========================================

required_signals = ["speed", "motor_temperature", "battery_voltage"]

if all(column in analysis_data.columns for column in required_signals):

    speed = pd.to_numeric(
        analysis_data["speed"],
        errors="coerce"
    )

    motor_temperature = pd.to_numeric(
        analysis_data["motor_temperature"],
        errors="coerce"
    )

    battery_voltage = pd.to_numeric(
        analysis_data["battery_voltage"],
        errors="coerce"
    )

    inconsistent_data = (
        ((speed == 0) & (motor_temperature.isna())) |
        (speed < 0) |
        (battery_voltage < 0)
    )

    invalid_count = int(inconsistent_data.sum())

    if invalid_count > 0:

        finding = create_finding(
            rule_id="DQ-09",
            name="Data Consistency Validation",
            category="Data Quality",
            status="WARNING",
            severity="Medium",
            observed_value=invalid_count,
            configured_limit=0,
            unit="inconsistent records",
            message="Potential inconsistencies detected between vehicle signal readings.",
            recommendation="Review related signal measurements, sensor data and operating conditions."
        )

    else:

        finding = create_finding(
            rule_id="DQ-09",
            name="Data Consistency Validation",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=0,
            unit="inconsistent records",
            message="No configured vehicle signal consistency issues detected.",
            recommendation="No action required."
        )

else:

    finding = create_finding(
        rule_id="DQ-09",
        name="Data Consistency Validation",
        category="Data Quality",
        status="NOT EVALUATED",
        severity="Info",
        message="Required vehicle signals are unavailable.",
        recommendation="Import speed, motor temperature and battery voltage signals."
    )

findings_list.append(finding)
display_findings(findings_list)


# ==========================================
# DQ-10: ABNORMAL SAMPLING INTERVAL
# ==========================================

EXPECTED_INTERVAL = 1.0  # seconds
INTERVAL_TOLERANCE = 0.2  # seconds

if "timestamp" in analysis_data.columns:

    timestamps = pd.to_numeric(
        analysis_data["timestamp"],
        errors="coerce"
    )

    sampling_intervals = timestamps.diff()

    abnormal_intervals = (
        (sampling_intervals > EXPECTED_INTERVAL + INTERVAL_TOLERANCE) |
        (sampling_intervals < EXPECTED_INTERVAL - INTERVAL_TOLERANCE)
    ) & sampling_intervals.notna()

    abnormal_count = int(abnormal_intervals.sum())

    if abnormal_count > 0:

        finding = create_finding(
            rule_id="DQ-10",
            name="Abnormal Sampling Interval",
            category="Data Quality",
            status="WARNING",
            severity="Medium",
            observed_value=abnormal_count,
            configured_limit=EXPECTED_INTERVAL,
            unit="abnormal intervals",
            message=f"{abnormal_count} unexpected sampling intervals detected.",
            recommendation="Inspect data acquisition timing, recording interruptions and timestamp consistency."
        )

    else:

        finding = create_finding(
            rule_id="DQ-10",
            name="Abnormal Sampling Interval",
            category="Data Quality",
            status="PASS",
            severity="Low",
            observed_value=0,
            configured_limit=EXPECTED_INTERVAL,
            unit="abnormal intervals",
            message="Sampling intervals are within the configured tolerance.",
            recommendation="No action required."
        )

    findings_list.append(finding)
    display_findings(findings_list)

else:

    finding = create_finding(
        rule_id="DQ-10",
        name="Abnormal Sampling Interval",
        category="Data Quality",
        status="NOT EVALUATED",
        severity="Info",
        message="Timestamp column is unavailable.",
        recommendation="Import data containing timestamps."
    )

    findings_list.append(finding)
    display_findings(findings_list)


import os 
filename = input("Enter CAN CSV filename: ")
file_loaded = os.path.exists(filename)

if file_loaded == True :
    print("File Loaded:",file_loaded)
    print("Data Type:",type(file_loaded))
# ==========================================
# CAN DATA IMPORT LAYER
# ==========================================

import pandas as pd
import os
from pathlib import Path
from findings import create_finding, display_findings
findings_list = [] 
can_data = None

# Get the folder containing the Python file currently running
project_folder = Path(__file__).resolve().parent

can_path = project_folder / filename

print("\n===== CAN IMPORT DIAGNOSTIC =====")
print("Running Python file:", __file__)
print("Project folder:", project_folder)
print("Looking for CAN file:", can_path)
print("Does file exist?", can_path.exists())

if can_path.exists():

    try:
        can_data = pd.read_csv(can_path)

        if can_data.empty:
            print("ERROR: CAN CSV is empty.")
            can_data = None

        else:
            print("\nCAN DATA IMPORTED SUCCESSFULLY!")
            print("Rows:", len(can_data))
            print("Columns:", can_data.columns.tolist())
            print("\nPreview:")
            print(can_data.head())

    except Exception as error:
        can_data = None
        print("CAN IMPORT ERROR:", repr(error))

else:
    print("\nERROR: can1.csv was not found.")
    print("Place can1.csv in the same folder as the running Python file.")

print("\nFinal CAN data status:", type(can_data))
print("CAN data is None:", can_data is None)
# ==========================================
# CYB-01: UNKNOWN CAN ID DETECTION
# ==========================================

print("DEBUG: REACHED CYBERSECURITY RULES")
print("DEBUG: CAN data type:", type(can_data))
print("DEBUG: CAN data is None:", can_data is None)

if can_data is not None:
    print("CAN rows:", len(can_data))

approved_can_ids = [256, 512, 768, 1024]

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-01",
            name="Unknown CAN ID Detection",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )
    

elif "can_id" not in can_data.columns:

    findings_list.append(
        create_finding(
            rule_id="CYB-01",
            name="Unknown CAN ID Detection",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="The imported CAN file does not contain a can_id column.",
            recommendation="Provide a CAN log containing CAN identifiers."
        )
    )

else:

    can_ids = pd.to_numeric(
        can_data["can_id"],
        errors="coerce"
    )

    unknown_ids = can_ids[
        can_ids.notna() & ~can_ids.isin(approved_can_ids)
    ]

    if len(unknown_ids) > 0:

        findings_list.append(
            create_finding(
                rule_id="CYB-01",
                name="Unknown CAN ID Detection",
                category="Cybersecurity",
                status="WARNING",
                severity="MEDIUM",
                observed_value=sorted(unknown_ids.unique().tolist()),
                configured_limit=approved_can_ids,
                unit="CAN ID",
                message="Unknown CAN identifiers detected.",
                recommendation="Verify whether the identifiers belong to authorized ECUs."
            )
        )
        
    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-01",
                name="Unknown CAN ID Detection",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="All observed CAN IDs are approved.",
                configured_limit=approved_can_ids,
                unit="CAN ID",
                message="No unknown CAN identifiers detected.",
                recommendation="Continue monitoring CAN traffic."
            )
        )
        
display_findings(findings_list)


# ==========================================
# CYB-02: CAN MESSAGE FLOODING DETECTION
# ==========================================

MAX_MESSAGES_PER_SECOND = 20

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-02",
            name="CAN Message Flooding Detection",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )
   

elif not {"timestamp", "can_id"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-02",
            name="CAN Message Flooding Detection",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="Timestamp or CAN ID column is missing.",
            recommendation="Provide timestamp and can_id columns."
        )
    )


else:

    can_analysis = can_data.copy()

    can_analysis["timestamp"] = pd.to_numeric(
        can_analysis["timestamp"],
        errors="coerce"
    )

    can_analysis["can_id"] = pd.to_numeric(
        can_analysis["can_id"],
        errors="coerce"
    )

    can_analysis = can_analysis.dropna(
        subset=["timestamp", "can_id"]
    )

    message_rates = (
        can_analysis.groupby("can_id")
        .size()
    )

    duration = (
        can_analysis["timestamp"].max()
        - can_analysis["timestamp"].min()
    )

    if duration <= 0:

        findings_list.append(
            create_finding(
                rule_id="CYB-02",
                name="CAN Message Flooding Detection",
                category="Cybersecurity",
                status="NOT EVALUATED",
                severity="INFO",
                message="Insufficient timestamp duration to calculate message frequency.",
                recommendation="Provide CAN records with a valid time range."
            )
        )
        

    else:

        message_rates = message_rates / duration

        suspicious_rates = message_rates[
            message_rates > MAX_MESSAGES_PER_SECOND
        ]

        if not suspicious_rates.empty:

            findings_list.append(
                create_finding(
                    rule_id="CYB-02",
                    name="CAN Message Flooding Detection",
                    category="Cybersecurity",
                    status="WARNING",
                    severity="HIGH",
                    observed_value=suspicious_rates.to_dict(),
                    configured_limit=MAX_MESSAGES_PER_SECOND,
                    unit="messages/second",
                    message="One or more CAN identifiers have unusually high average message rates.",
                    recommendation="Investigate the transmitting ECU and compare traffic against the normal CAN baseline."
                )
            )

        else:

            findings_list.append(
                create_finding(
                    rule_id="CYB-02",
                    name="CAN Message Flooding Detection",
                    category="Cybersecurity",
                    status="PASS",
                    severity="INFO",
                    observed_value=message_rates.to_dict(),
                    configured_limit=MAX_MESSAGES_PER_SECOND,
                    unit="messages/second",
                    message="No CAN identifier exceeded the configured average message-rate threshold.",
                    recommendation="Continue monitoring CAN message frequency."
                )
            )
           
display_findings(findings_list)            


# ==========================================
# CYB-03: REPLAY-LIKE MESSAGE DETECTION
# ==========================================

MIN_REPEATED_MESSAGES = 5

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-03",
            name="Replay-like Message Detection",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )

elif not {"timestamp", "can_id", "payload"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-03",
            name="Replay-like Message Detection",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="Required CAN columns are missing.",
            recommendation="Provide timestamp, can_id and payload columns."
        )
    )

else:

    replay_data = can_data.copy()

    replay_data["timestamp"] = pd.to_numeric(
        replay_data["timestamp"],
        errors="coerce"
    )

    replay_data["can_id"] = pd.to_numeric(
        replay_data["can_id"],
        errors="coerce"
    )

    replay_data["payload"] = (
        replay_data["payload"]
        .astype("string")
        .str.replace(" ", "", regex=False)
        .str.upper()
    )

    replay_data = replay_data.dropna(
        subset=["timestamp", "can_id", "payload"]
    )

    repeated_messages = (
        replay_data.groupby(["can_id", "payload"])
        .size()
    )

    suspicious_messages = repeated_messages[
        repeated_messages >= MIN_REPEATED_MESSAGES
    ]

    if suspicious_messages.empty:

        findings_list.append(
            create_finding(
                rule_id="CYB-03",
                name="Replay-like Message Detection",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="No unusually repeated CAN payload groups detected.",
                configured_limit=MIN_REPEATED_MESSAGES,
                unit="repetitions",
                message="No payload group exceeded the configured repetition threshold.",
                recommendation="Continue monitoring message freshness and timing."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-03",
                name="Replay-like Message Detection",
                category="Cybersecurity",
                status="WARNING",
                severity="MEDIUM",
                observed_value={
                    str(key): int(value)
                    for key, value in suspicious_messages.items()
                },
                configured_limit=MIN_REPEATED_MESSAGES,
                unit="repetitions",
                message="Repeated CAN identifier and payload combinations detected. This may indicate replay-like behaviour.",
                recommendation="Investigate message timing, counters, freshness information and legitimate ECU transmission patterns."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-04: ABNORMAL MESSAGE TIMING
# ==========================================

EXPECTED_INTERVAL = 0.10
INTERVAL_TOLERANCE = 0.05

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-04",
            name="Abnormal Message Frequency and Timing Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )

elif not {"timestamp", "can_id"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-04",
            name="Abnormal Message Frequency and Timing Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="Timestamp or CAN ID column is missing.",
            recommendation="Provide timestamp and can_id columns."
        )
    )

else:

    timing_data = can_data.copy()

    timing_data["timestamp"] = pd.to_numeric(
        timing_data["timestamp"],
        errors="coerce"
    )

    timing_data["can_id"] = pd.to_numeric(
        timing_data["can_id"],
        errors="coerce"
    )

    timing_data = timing_data.dropna(
        subset=["timestamp", "can_id"]
    )

    timing_data = timing_data.sort_values("timestamp")

    timing_data["time_difference"] = (
        timing_data.groupby("can_id")["timestamp"].diff()
    )

    valid_intervals = timing_data.dropna(
        subset=["time_difference"]
    )

    abnormal_intervals = valid_intervals[
        (valid_intervals["time_difference"] < EXPECTED_INTERVAL - INTERVAL_TOLERANCE) |
        (valid_intervals["time_difference"] > EXPECTED_INTERVAL + INTERVAL_TOLERANCE)
    ]

    if valid_intervals.empty:

        findings_list.append(
            create_finding(
                rule_id="CYB-04",
                name="Abnormal Message Frequency and Timing Anomaly",
                category="Cybersecurity",
                status="NOT EVALUATED",
                severity="INFO",
                message="Insufficient repeated CAN messages to evaluate timing.",
                recommendation="Provide multiple timestamped messages for at least one CAN ID."
            )
        )

    elif not abnormal_intervals.empty:

        findings_list.append(
            create_finding(
                rule_id="CYB-04",
                name="Abnormal Message Frequency and Timing Anomaly",
                category="Cybersecurity",
                status="WARNING",
                severity="MEDIUM",
                observed_value=abnormal_intervals[
                    ["can_id", "time_difference"]
                ].to_dict("records"),
                configured_limit={
                    "minimum": EXPECTED_INTERVAL - INTERVAL_TOLERANCE,
                    "maximum": EXPECTED_INTERVAL + INTERVAL_TOLERANCE
                },
                unit="seconds",
                message="CAN message intervals outside the configured timing range were detected.",
                recommendation="Compare transmission timing with the normal ECU communication baseline."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-04",
                name="Abnormal Message Frequency and Timing Anomaly",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="All measured intervals are within the configured range.",
                configured_limit={
                    "minimum": EXPECTED_INTERVAL - INTERVAL_TOLERANCE,
                    "maximum": EXPECTED_INTERVAL + INTERVAL_TOLERANCE
                },
                unit="seconds",
                message="No abnormal CAN message intervals detected.",
                recommendation="Continue monitoring CAN transmission timing."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-05: PAYLOAD PATTERN ANOMALY
# ==========================================

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-05",
            name="Payload Pattern and Manipulation Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )

elif not {"can_id", "payload"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-05",
            name="Payload Pattern and Manipulation Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN ID or payload column is missing.",
            recommendation="Provide can_id and payload columns."
        )
    )

else:

    payload_data = can_data.copy()

    payload_data["can_id"] = pd.to_numeric(
        payload_data["can_id"],
        errors="coerce"
    )

    payload_data["payload"] = (
        payload_data["payload"]
        .astype("string")
        .str.replace(" ", "", regex=False)
        .str.upper()
    )

    payload_data = payload_data.dropna(
        subset=["can_id", "payload"]
    )

    suspicious_payloads = payload_data[
        payload_data["payload"].apply(
            lambda value:
            len(value) > 0 and (
                set(value) == {"0"} or
                set(value) == {"F"}
            )
        )
    ]

    if suspicious_payloads.empty:

        findings_list.append(
            create_finding(
                rule_id="CYB-05",
                name="Payload Pattern and Manipulation Anomaly",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="No all-zero or all-F payload patterns detected.",
                message="No configured suspicious payload patterns detected.",
                recommendation="Continue monitoring payload behaviour."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-05",
                name="Payload Pattern and Manipulation Anomaly",
                category="Cybersecurity",
                status="WARNING",
                severity="MEDIUM",
                observed_value=suspicious_payloads[
                    ["can_id", "payload"]
                ].to_dict("records"),
                unit="CAN frames",
                message="Potentially unusual repetitive payload patterns detected.",
                recommendation="Compare the payloads against the expected signal values and ECU operating state."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-06: POSSIBLE CAN SPOOFING INDICATOR
# ==========================================

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-06",
            name="Possible CAN Spoofing Indicator",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )

elif not {"can_id", "payload"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-06",
            name="Possible CAN Spoofing Indicator",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN ID or payload column is missing.",
            recommendation="Provide can_id and payload columns."
        )
    )

else:

    spoof_data = can_data.copy()

    spoof_data["can_id"] = pd.to_numeric(
        spoof_data["can_id"],
        errors="coerce"
    )

    spoof_data["payload"] = (
        spoof_data["payload"]
        .astype("string")
        .str.replace(" ", "", regex=False)
    )

    spoof_data = spoof_data.dropna(
        subset=["can_id", "payload"]
    )

    spoof_data["payload_length"] = (
        spoof_data["payload"].str.len() // 2
    )

    payload_lengths = (
        spoof_data.groupby("can_id")["payload_length"]
        .nunique()
    )

    inconsistent_ids = payload_lengths[
        payload_lengths > 1
    ]

    if inconsistent_ids.empty:

        findings_list.append(
            create_finding(
                rule_id="CYB-06",
                name="Possible CAN Spoofing Indicator",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="Consistent payload lengths detected.",
                message="No CAN IDs showed varying payload lengths.",
                recommendation="Continue monitoring CAN message behaviour."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-06",
                name="Possible CAN Spoofing Indicator",
                category="Cybersecurity",
                status="WARNING",
                severity="MEDIUM",
                observed_value=inconsistent_ids.to_dict(),
                unit="Different payload lengths",
                message="Some CAN identifiers showed inconsistent payload lengths.",
                recommendation="Verify expected DLC and payload formats for the affected CAN identifiers."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-07: ECU COMMUNICATION ANOMALY
# ==========================================

approved_ecu_mapping = {
    256: "ECU_A",
    512: "ECU_B",
    768: "ECU_C",
    1024: "ECU_D"
}

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-07",
            name="ECU Communication Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import CAN data containing ECU source information."
        )
    )

elif not {"can_id", "source_ecu"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-07",
            name="ECU Communication Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN ID or source_ecu column is missing.",
            recommendation="Provide CAN identifiers and source ECU metadata."
        )
    )

else:

    ecu_data = can_data.copy()

    ecu_data["can_id"] = pd.to_numeric(
        ecu_data["can_id"],
        errors="coerce"
    )

    ecu_data = ecu_data.dropna(
        subset=["can_id", "source_ecu"]
    )

    unauthorized_messages = []

    for _, row in ecu_data.iterrows():

        can_id = int(row["can_id"])
        source_ecu = str(row["source_ecu"]).strip()

        expected_ecu = approved_ecu_mapping.get(can_id)

        if expected_ecu is not None and source_ecu != expected_ecu:

            unauthorized_messages.append({
                "can_id": can_id,
                "observed_ecu": source_ecu,
                "expected_ecu": expected_ecu
            })

    if unauthorized_messages:

        findings_list.append(
            create_finding(
                rule_id="CYB-07",
                name="ECU Communication Anomaly",
                category="Cybersecurity",
                status="WARNING",
                severity="HIGH",
                observed_value=unauthorized_messages,
                configured_limit=approved_ecu_mapping,
                unit="CAN messages",
                message="CAN identifiers were observed with unexpected ECU source metadata.",
                recommendation="Investigate the transmitting ECU and verify gateway routing and ECU communication permissions."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-07",
                name="ECU Communication Anomaly",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="No unauthorized ECU mappings detected.",
                configured_limit=approved_ecu_mapping,
                message="Observed ECU source metadata matches the configured CAN ID mapping.",
                recommendation="Continue monitoring ECU communication permissions."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-08: DIAGNOSTIC REQUEST SPIKE
# ==========================================

MAX_DIAGNOSTIC_REQUESTS = 3

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-08",
            name="Diagnostic Request Spike",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import CAN data containing diagnostic traffic information."
        )
    )

elif not {"timestamp", "message_type"}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-08",
            name="Diagnostic Request Spike",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="Timestamp or message_type column is missing.",
            recommendation="Provide timestamp and message_type columns."
        )
    )

else:

    diagnostic_data = can_data.copy()

    diagnostic_data["timestamp"] = pd.to_numeric(
        diagnostic_data["timestamp"],
        errors="coerce"
    )

    diagnostic_data = diagnostic_data.dropna(
        subset=["timestamp", "message_type"]
    )

    diagnostic_requests = diagnostic_data[
        diagnostic_data["message_type"]
        .astype(str)
        .str.upper()
        .str.strip() == "DIAGNOSTIC"
    ]

    diagnostic_count = len(diagnostic_requests)

    if diagnostic_count > MAX_DIAGNOSTIC_REQUESTS:

        findings_list.append(
            create_finding(
                rule_id="CYB-08",
                name="Diagnostic Request Spike",
                category="Cybersecurity",
                status="WARNING",
                severity="HIGH",
                observed_value=diagnostic_count,
                configured_limit=MAX_DIAGNOSTIC_REQUESTS,
                unit="diagnostic messages",
                message="Diagnostic message count exceeds the configured threshold.",
                recommendation="Investigate diagnostic activity, requesting ECU and authorization records."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-08",
                name="Diagnostic Request Spike",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value=diagnostic_count,
                configured_limit=MAX_DIAGNOSTIC_REQUESTS,
                unit="diagnostic messages",
                message="Diagnostic message count is within the configured threshold.",
                recommendation="Continue monitoring diagnostic activity."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-09: CAN BUS TRAFFIC AND AVAILABILITY ANOMALY
# ==========================================

MAX_TRAFFIC_SHARE = 60.0

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-09",
            name="CAN Bus Traffic and Availability Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import a valid CAN CSV file."
        )
    )

elif "can_id" not in can_data.columns:

    findings_list.append(
        create_finding(
            rule_id="CYB-09",
            name="CAN Bus Traffic and Availability Anomaly",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN ID column is missing.",
            recommendation="Provide a CAN log containing can_id."
        )
    )

else:

    traffic_data = can_data.copy()

    traffic_data["can_id"] = pd.to_numeric(
        traffic_data["can_id"],
        errors="coerce"
    )

    traffic_data = traffic_data.dropna(
        subset=["can_id"]
    )

    total_messages = len(traffic_data)

    if total_messages == 0:

        findings_list.append(
            create_finding(
                rule_id="CYB-09",
                name="CAN Bus Traffic and Availability Anomaly",
                category="Cybersecurity",
                status="NOT EVALUATED",
                severity="INFO",
                message="No valid CAN messages available for traffic analysis.",
                recommendation="Provide valid CAN identifiers."
            )
        )

    else:

        message_distribution = (
            traffic_data["can_id"]
            .value_counts()
        )

        traffic_share = (
            message_distribution / total_messages
        ) * 100

        dominant_ids = traffic_share[
            traffic_share > MAX_TRAFFIC_SHARE
        ]

        if not dominant_ids.empty:

            findings_list.append(
                create_finding(
                    rule_id="CYB-09",
                    name="CAN Bus Traffic and Availability Anomaly",
                    category="Cybersecurity",
                    status="WARNING",
                    severity="HIGH",
                    observed_value={
                        int(can_id): round(float(share), 2)
                        for can_id, share in dominant_ids.items()
                    },
                    configured_limit=MAX_TRAFFIC_SHARE,
                    unit="percentage of total traffic",
                    message="One or more CAN identifiers dominate the observed bus traffic.",
                    recommendation="Investigate traffic concentration, message frequency and possible bus saturation."
                )
            )

        else:

            findings_list.append(
                create_finding(
                    rule_id="CYB-09",
                    name="CAN Bus Traffic and Availability Anomaly",
                    category="Cybersecurity",
                    status="PASS",
                    severity="INFO",
                    observed_value={
                        int(can_id): round(float(share), 2)
                        for can_id, share in traffic_share.items()
                    },
                    configured_limit=MAX_TRAFFIC_SHARE,
                    unit="percentage of total traffic",
                    message="No CAN identifier exceeded the configured traffic-share threshold.",
                    recommendation="Continue monitoring CAN bus traffic distribution."
                )
            )
display_findings(findings_list)


# ==========================================
# CYB-10: UNAUTHORIZED REMOTE VEHICLE COMMAND
# ==========================================
print("DEBUG: CAN data available:", can_data is not None)

if can_data is not None:
    print("DEBUG: CAN columns:", can_data.columns.tolist())
if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-10",
            name="Unauthorized Remote Vehicle Command",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import remote command and authorization records."
        )
    )

elif not {
    "remote_command",
    "auth_status",
    "vehicle_state"
}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-10",
            name="Unauthorized Remote Vehicle Command",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="Required remote command or authorization columns are missing.",
            recommendation="Provide remote_command, auth_status and vehicle_state metadata."
        )
    )

else:

    remote_data = can_data.copy()

    remote_data["remote_command"] = (
        remote_data["remote_command"]
        .astype("string")
        .str.upper()
        .str.strip()
    )

    remote_data["auth_status"] = (
        remote_data["auth_status"]
        .astype("string")
        .str.upper()
        .str.strip()
    )

    remote_data["vehicle_state"] = (
        remote_data["vehicle_state"]
        .astype("string")
        .str.upper()
        .str.strip()
    )

    remote_commands = remote_data[
        remote_data["remote_command"].notna() &
        (remote_data["remote_command"] != "NONE")
    ]

    suspicious_commands = []

    for _, row in remote_commands.iterrows():

        command = row["remote_command"]
        auth_status = row["auth_status"]
        vehicle_state = row["vehicle_state"]

        reasons = []

        if auth_status != "AUTHORIZED":
            reasons.append("Authorization is not valid")

        if command == "REMOTE_START" and vehicle_state != "PARKED":
            reasons.append("Remote start requested while vehicle is not parked")

        if reasons:

            suspicious_commands.append({
                "command": command,
                "auth_status": auth_status,
                "vehicle_state": vehicle_state,
                "reasons": reasons
            })

    if suspicious_commands:

        findings_list.append(
            create_finding(
                rule_id="CYB-10",
                name="Unauthorized Remote Vehicle Command",
                category="Cybersecurity",
                status="WARNING",
                severity="HIGH",
                observed_value=suspicious_commands,
                configured_limit="Authorized session and permitted vehicle state",
                unit="Remote commands",
                message="Remote vehicle commands with authorization or vehicle-state anomalies were detected.",
                recommendation="Verify the command source, authentication session, authorization records and vehicle-state restrictions."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-10",
                name="Unauthorized Remote Vehicle Command",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="No unauthorized remote commands detected.",
                configured_limit="Authorized session and permitted vehicle state",
                unit="Remote commands",
                message="No configured remote command authorization or vehicle-state violations were detected.",
                recommendation="Continue monitoring remote command authorization and vehicle-state policies."
            )
        )
display_findings(findings_list)


# ==========================================
# CYB-11: TELEMATICS-TO-CAN GATEWAY ABUSE
# ==========================================

print("DEBUG: CAN data available:", can_data is not None)

if can_data is not None:
    print("DEBUG: CAN columns:", can_data.columns.tolist())

if can_data is None:

    findings_list.append(
        create_finding(
            rule_id="CYB-11",
            name="Telematics-to-CAN Gateway Abuse",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="CAN data was not imported.",
            recommendation="Import CAN records containing gateway source and command origin metadata."
        )
    )

elif not {
    "gateway_source",
    "remote_command",
    "auth_status"
}.issubset(can_data.columns):

    findings_list.append(
        create_finding(
            rule_id="CYB-11",
            name="Telematics-to-CAN Gateway Abuse",
            category="Cybersecurity",
            status="NOT EVALUATED",
            severity="INFO",
            message="Required gateway or authorization columns are missing.",
            recommendation="Provide gateway_source, remote_command and auth_status metadata."
        )
    )

else:

    gateway_data = can_data.copy()

    gateway_data["gateway_source"] = (
        gateway_data["gateway_source"]
        .astype("string")
        .str.upper()
        .str.strip()
    )

    gateway_data["remote_command"] = (
        gateway_data["remote_command"]
        .astype("string")
        .str.upper()
        .str.strip()
    )

    gateway_data["auth_status"] = (
        gateway_data["auth_status"]
        .astype("string")
        .str.upper()
        .str.strip()
    )

    # Identify commands originating from the telematics gateway

    gateway_commands = gateway_data[
        gateway_data["gateway_source"].notna() &
        (gateway_data["gateway_source"] != "NONE") &
        gateway_data["remote_command"].notna() &
        (gateway_data["remote_command"] != "NONE")
    ]

    suspicious_gateway_activity = []

    for _, row in gateway_commands.iterrows():

        gateway_source = row["gateway_source"]
        command = row["remote_command"]
        auth_status = row["auth_status"]

        reasons = []

        # Gateway source must be recognized

        if gateway_source not in ["AUTHORIZED_TELEMATICS", "TCU"]:
            reasons.append("Unrecognized telematics gateway source")

        # Remote command must have valid authorization

        if auth_status != "AUTHORIZED":
            reasons.append("Gateway command authorization is invalid")

        if reasons:

            suspicious_gateway_activity.append({
                "gateway_source": gateway_source,
                "remote_command": command,
                "auth_status": auth_status,
                "reasons": reasons
            })

    if suspicious_gateway_activity:

        findings_list.append(
            create_finding(
                rule_id="CYB-11",
                name="Telematics-to-CAN Gateway Abuse",
                category="Cybersecurity",
                status="WARNING",
                severity="HIGH",
                observed_value=suspicious_gateway_activity,
                configured_limit="Recognized gateway source and authorized command",
                unit="Gateway commands",
                message="Suspicious telematics-to-CAN gateway command activity was detected.",
                recommendation="Investigate gateway identity, command authorization, telematics session logs and CAN message origin."
            )
        )

    else:

        findings_list.append(
            create_finding(
                rule_id="CYB-11",
                name="Telematics-to-CAN Gateway Abuse",
                category="Cybersecurity",
                status="PASS",
                severity="INFO",
                observed_value="No configured gateway authorization anomalies detected.",
                configured_limit="Recognized gateway source and authorized command",
                unit="Gateway commands",
                message="No configured telematics gateway source or authorization violations were detected.",
                recommendation="Continue monitoring gateway identity and remote command authorization."
            )
        )

display_findings(findings_list)


