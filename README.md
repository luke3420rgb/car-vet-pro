# 🚗 CarVet Pro

A lightweight Python CLI tool for used vehicle due diligence. Given a 17-character VIN and listing details, **CarVet Pro** automatically:

1. **Decodes the VIN** via the official NHTSA vPIC API (`ModelYear`, `Make`, `Model`, `Trim`, `Engine`, `DriveType`).
2. **Fetches Model-Year NHTSA Safety Recalls** via the NHTSA Recalls API.
3. **Evaluates Deal & Fee Risk**, calculating effective price, estimated Out-the-Door (OTD) cost, and non-refundable shipping exposure.
4. **Generates a Tailored Pre-Purchase Inspection (PPI) Checklist** based on mileage, Rust Belt climate history, mild-hybrid/eTorque hardware, and 4x4 drivetrain specifics.

## Quick Start

```bash
pip install -r requirements.txt
python cli.py 1C4JJXFG1MW841911
```

## Project Structure

```text
car-vet-pro/
├── cli.py                 # Interactive terminal entry point
├── requirements.txt       # Minimal dependencies (requests)
└── src/
    ├── __init__.py
    ├── nhtsa_client.py    # NHTSA vPIC VIN decoder & recall lookup
    ├── valuation.py       # Effective price, OTD, and shipping risk math
    └── checklist.py       # Dynamic Pre-Purchase Inspection builder
```

## Note on NHTSA Recalls
The public NHTSA `recallsByVehicle` endpoint returns all recalls issued for a given Year/Make/Model across all trims and powertrains (e.g., manual clutch, diesel, or plug-in hybrid variants). Always cross-reference the campaign numbers against a VIN-specific check (NHTSA VIN lookup or CARFAX) to confirm which recalls remain open on your exact build.
