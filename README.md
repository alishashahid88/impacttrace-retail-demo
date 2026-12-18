# ImpactTrace Retail Demo

## Purpose

This repository is a synthetic retail checkout application created to serve as a test repository for the ImpactTrace final-year project.

ImpactTrace analyzes Git repositories and generates:

- Call Graphs
- Dependency Graphs
- Traceability Graphs

This retail demo provides source code, automated tests, and business requirements to help verify the correctness of those graphs.

**This repository does not generate or display graphs.**

## Project Modules

| File | Responsibility |
|---|---|
| `catalog.py` | Product catalog and unit prices |
| `pricing.py` | Line totals and order subtotal |
| `inventory.py` | Product stock validation |
| `discounts.py` | Member discount calculation |
| `shipping.py` | Shipping fee calculation |
| `checkout.py` | Complete checkout process |
| `reporting.py` | Order summary formatting |

## Business Rules

- **BR-01:** A line total equals unit price multiplied by quantity.
- **BR-02:** Members receive a 10% discount when subtotal is at least 100.
- **BR-03:** Shipping costs 5 when subtotal is below 100 and is free otherwise.
- **BR-04:** Orders exceeding available stock are rejected.

## Requirements

- Python 3
- Git
- pytest

## Setup

Create and activate a virtual environment:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run Tests

From the repository root:

```powershell
python -m pytest -v
```

## Git Branches

- `baseline`: Original implementation with passing tests.
- `changed-shipping`: Experimental version where the paid shipping fee changes from 5 to 7.

The two branches are maintained separately to support ImpactTrace graph comparison.

## Important

This repository is a test subject for ImpactTrace. Graph generation, graph visualization, and requirement management belong to the separate ImpactTrace application.