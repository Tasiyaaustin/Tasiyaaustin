# Automated Rail Container Visibility & Exception Management System

> **Project type:** Supply chain process automation / transportation visibility  
> **Status:** Operational prototype under development; public synthetic-data demonstration

## Overview

This project explores how a drayage operation can consolidate rail container information from BNSF and Union Pacific (UP) and turn fragmented status data into prioritized operational actions.

The internal prototype uses railroad status information and spreadsheet-based operational views. This public edition demonstrates the proposed normalization and exception-management logic using synthetic inputs, without publishing internal code, data, credentials or live railroad access.

## Business Problem

Monitoring active containers across separate railroad systems creates repetitive lookups and inconsistent status terminology. Dispatchers must identify approaching Last Free Days (LFD), missing release information, pickup status and records requiring manual verification. Reviewing every container equally makes critical exceptions harder to identify.

## Project Objectives

- Consolidate railroad status and internal shipment records.
- Normalize fields and preserve source timestamps.
- Identify exceptions and suggest next actions for dispatcher review.
- Separate operational actions from data-quality and update needs.
- Reduce manual lookup time and improve visibility of time-sensitive risks, subject to validation.

## System Architecture

```mermaid
flowchart TD
    A[BNSF status export] --> D[Normalize and validate]
    B[UP status export] --> D
    C[Internal trucking summary] --> E[Join by container and railroad]
    D --> E
    E --> F[Rule-based exception engine]
    F --> G[Rail_Action_View]
    F --> H[Update_Need]
    G --> I[Dispatcher review and action]
    H --> I
```

The public demo starts with local CSV inputs. Live collection, authentication, retries and scheduling are not implemented in this public edition. Any future live integration must use authorized access and comply with provider terms.

## Dataset

All records are synthetic, including container identifiers, shipment references, dates and statuses. They do not represent actual customer shipments or live railroad conditions.

| Input | Purpose |
|---|---|
| `data/trucking_summary.csv` | Internal shipment reference, railroad, ETA, LFD and pickup date |
| `data/bnsf_sample.csv` | Illustrative BNSF-style status, storage LFD, pickup number and source timestamp |
| `data/up_sample.csv` | Illustrative UP-style event, first chargeable day, release and source timestamp |

Sample schemas are simplified demonstration interfaces, not verified official railroad export specifications. UP first chargeable day is retained as a distinct field; it is not silently equated to LFD.

## Tools and Methodology

- Python standard library: CSV processing, datetime, validation and deterministic decision rules.
- Spreadsheet-friendly outputs: `rail_action_view.csv` and `update_need.csv`.
- Unit tests: prioritization, duplicate handling, missing data, stale data, source-date distinctions and pickup conflicts.

### Run the demo

Python 3.10+; no third-party packages or network access required.

```bash
python src/run_demo.py --as-of 2026-10-19
python -m unittest discover -s tests -v
```

Run these commands from the project directory. Output is written to `output/` by default. The as-of date is fixed for reproducibility, not today's date.

### Demonstration rules

| Priority | Illustrative condition |
|---|---|
| HIGH | Recorded charge-related date today/past; or missing pickup number on available BNSF equipment |
| MEDIUM | Recorded charge-related date tomorrow; release missing/held; available equipment with no charge date; or pickup conflict |
| REVIEW | Missing or stale source status, conflicting dates, or invalid source records |
| LOW | No rule triggered for the available record |
| DONE | Pickup recorded without conflicting source status |

Priorities are demo rules, not approved operating policy. When both time-sensitive and data-quality flags occur, the action view preserves both. No live dispatch, payment or source-record changes are performed.

### Reproducible demo result

The nine synthetic records generate one HIGH, three MEDIUM, three REVIEW, one LOW and one DONE action; five records appear in the verification/update view. All ten included unit tests passed when this public edition was prepared. These figures describe the demo only.

**Privacy:** The tracked `data/` and `output/` files are synthetic examples. Never overwrite them with real shipment data or commit actual operational outputs. Use separate ignored `private/` directories for authorized internal testing.

## Project Files

- `src/run_demo.py`: normalization, matching, decision rules and CSV generation.
- `data/`: synthetic demonstration inputs.
- `tests/test_demo.py`: automated tests.
- `docs/decision-rules.md`: rule definitions and limitations.
- `docs/validation-plan.md`: deployment and business-impact measurement plan.
- `output/`: generated demonstration results (not company records).

## Key Findings and Business Value

The public demonstration shows that separate source schemas can be joined into a consistent action-oriented view. It also shows how missing data, stale timestamps and conflicting status information can be routed to review instead of silently treated as valid.

The internal workflow remains under development. No production reliability, automation coverage, savings, reduction in demurrage or confirmed deployment impact is claimed.

## Limitations and Future Development

- Validate actual source-field semantics and railroad-specific charging rules.
- Obtain authorized access and implement safe, rate-limited collection with retry and failure logging.
- Validate matching and exception logic against dispatcher-reviewed records.
- Establish a baseline for manual processing time and measure real savings.
- Add monitoring, audit history and deployment documentation.
- Explore AI-assisted exception summaries or risk prediction only after the data pipeline is reliable.

## Skills Demonstrated

Python · Data normalization · Logistics visibility · Workflow automation · Rule-based decision support · Data quality · Exception management · Transportation analytics · Business process improvement
