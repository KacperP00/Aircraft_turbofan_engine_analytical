# Aircraft Engine Design (AED) - Parametric Cycle & Constraint Analysis

## Overview
This repository contains a Python toolset for evaluating turbofan engine performance and determining aerodynamic constraints for a twin-engine commercial aircraft (HP-1). It performs both ideal and real (Technology Level 4) parametric cycle analyses and automatically generates performance reports.

## Key Features
* **Constraint Analysis:** Calculates and plots the thrust-to-weight ($T/W$) vs. wing loading ($W/S$) solution space for various flight phases.
* **Ideal & Real Cycle Analysis:** Computes thermodynamic performance (Specific Thrust, TSFC, exhaust velocities) considering aerodynamic losses and component efficiencies.
* **Component Sizing:** Determines required thrust and maximum mass flow limits for varying engine inlet diameters.
* **Parametric Sweeps:** Generates Specific Thrust vs. TSFC carpet plots and optimizes the Bypass Ratio (BR).
* **Automated Reporting:** Automatically generates LaTeX snippets (`.tex`) and plots (`.png`) for final technical reports.

## Project Structure
* `main.py` - Main orchestrator script.
* `config.py` - Engine parameters, constraints, and standard constants.
* `flight_mechanics.py` - Equations for constraint analysis curves.
* `cycle_analysis.py` & `d1_analysis.py` - Ideal and real turbofan calculations.
* `report.py` - LaTeX report generator.
* `report/` - Generated `.tex` and `.png` output files.

## Prerequisites
Make sure you have Python 3.x installed along with `numpy` and `matplotlib`.
```bash
pip install numpy matplotlib

Usage
To run the complete analysis pipeline and generate all reports and plots, simply execute:

Bash
python main.py
Outputs (plots and LaTeX fragments) will be saved automatically in the root and /report directories.