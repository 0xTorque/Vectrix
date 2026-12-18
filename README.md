# VECTRIX
### Cross-Layer Automotive Cybersecurity Monitoring & Engineering Evidence Tool

**Vectrix** is an independent Python-based automotive cybersecurity project exploring the intersection of vehicle communication analysis, engineering data integrity, and rule-based cybersecurity monitoring.

The project uses synthetic automotive datasets to experiment with identifying data-quality issues and suspicious communication patterns in a controlled environment.

## 1. Project Objectives

- Analyse vehicle-inspired CAN communication logs.
- Validate CAN frame structure and engineering data integrity.
- Establish configurable communication baselines.
- Identify selected communication anomalies through rule-based analysis.
- Organise findings into structured engineering evidence.
- Explore connected-vehicle and EV-related cybersecurity scenarios.

## 2. System Workflow

1. Data Input — import supported datasets.
2. CAN Parser — normalise timestamps, CAN identifiers, DLC and payload.
3. Engineering Validation — evaluate data structure and integrity.
4. Baseline Engine — compare observed communication against configured expectations.
5. Cybersecurity Analysis — evaluate selected rules.
6. Findings Engine — structure observations and evidence.
7. Reporting — present analysis results.

## 3. Technology Stack

- Python
- Pandas
- NumPy
- CSV datasets
- Visual Studio Code
- Git and GitHub

## 4. Automotive Cybersecurity Context

The project explores concepts informed by ISO/SAE 21434 and relevant automotive cybersecurity engineering practices.

Potential areas of investigation include:

- CAN message flooding and timing anomalies.
- Unknown CAN identifier detection.
- Payload pattern deviations.
- Replay-like communication patterns.
- Diagnostic communication anomalies.
- Connected-vehicle command and gateway scenarios.
- EV charging communication integrity.

## 5. Dataset and Scope

The initial development uses synthetic, fictional automotive communication data.

Vectrix is an independent educational engineering prototype. It is not a production vehicle intrusion detection system, an OEM cybersecurity solution, or an ISO/SAE 21434 compliance assessment tool.

## 6. Development Status

**Status: In Development — MVP**

Implemented features, testing evidence, and planned capabilities will be documented as the project progresses.

## 7. Future Development

- DBC-based CAN signal decoding.
- MATLAB MAT-file support.
- Advanced connected-vehicle scenario simulation.
- Visual analysis and reporting.
- Expanded cybersecurity detection rules.

## 8. Author

Developed as an independent automotive cybersecurity and software engineering portfolio project.
