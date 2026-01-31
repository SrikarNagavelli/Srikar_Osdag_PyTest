# Osdag PyTest Unit Testing

## Overview
This project demonstrates the implementation of unit testing for
Osdag-style Python modules using the PyTest framework. The objective
is to validate correctness, handle edge cases, and ensure robustness
of helper and calculation functions.

## Project Structure
Srikar_Osdag_PyTest/
├── osdag_core/
│ ├── init.py
│ └── calculations.py
├── tests/
│ └── test_calculations.py
├── conftest.py
├── requirements.txt
└── README.md


## Tested Functions
The following functions are covered by unit tests:
- `calculate_area(length, width)`
- `calculate_force(mass, acceleration)`
- `is_valid_section(section_type)`

## Tools & Technologies
- Python 3
- PyTest

## How to Run the Tests
1. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
