# Robotic Package Sorting Challenge

## Overview

This project implements a sorting function for a robotic automation factory.  
Packages are dispatched into one of three stacks based on volume and mass:

- **STANDARD** – Not bulky and not heavy
- **SPECIAL** – Either bulky OR heavy
- **REJECTED** – Both bulky AND heavy

## Rules

A package is considered:

- **Bulky** if:
  - Volume ≥ 1,000,000 cm³  
  OR
  - Any dimension ≥ 150 cm

- **Heavy** if:
  - Mass ≥ 20 kg

## Function Signature

### Python
```python
sort(width, height, length, mass) -> str