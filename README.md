Semiconductor Physics Calculator

A modular command-line application written in Python for solving semiconductor physics equations. Built with an extensible object-oriented design (Calculator base class), this project is structured to easily add more semiconductor calculators over time.

Current Calculators


1. Ni_temp_dependant (calculators/ni_temp.py)

Solves for any single variable in the temperature-dependent intrinsic carrier concentration equation:
text
nᵢ = √(Nc · Nv) · exp(-Eg / (2 · kB · T))
Usa el código con precaución.
• Constants Used: Boltzmann constant kB = 8.617 × 10⁻⁵ eV/K
• Variables Supported (leave the target variable as 0 or press Enter to solve):
	1. Ni — Intrinsic carrier concentration (cm⁻³)
	2. Nc — Conduction band effective density of states (cm⁻³)
	3. Nv — Valence band effective density of states (cm⁻³)
	4. Eg — Bandgap energy (eV)
	5. T — Absolute temperature (K)
• Built-in 300 K Material Presets (available when solving for Nc or Nv):
	• Silicon (Si): nᵢ = 1.5 × 10¹⁰ cm⁻³, Eg = 1.12 eV
	• Germanium (Ge): nᵢ = 2.4 × 10¹³ cm⁻³, Eg = 0.66 eV
	• Gallium Arsenide (GaAs): nᵢ = 2.1 × 10⁶ cm⁻³, Eg = 1.43 eV
	• Indium Phosphide (InP): nᵢ = 1.3 × 10⁷ cm⁻³, Eg = 1.34 eV
	• Other (0): Custom user-entered values for nᵢ, Eg, and T

2. major_minor_calculator (calculators/major_minor.py)

Solves for carrier concentrations and automatically classifies the semiconductor type (N-type, P-type, or Intrinsic) using the Law of Mass Action and Charge Neutrality:
text
nᵢ² = n · p      and      p + Nd = n + Na
Usa el código con precaución.
• Formula Modes Supported:
	1. Law of Mass Action (nᵢ² = n · p) — Enter any 2 variables (Ni, n, or p) and leave the 3rd as 0 (or press Enter) to solve:
		• Ni — Solves nᵢ = √(n · p)
		• n — Solves n = nᵢ² / p
		• p — Solves p = nᵢ² / n
	2. Compensated / Extrinsic Doping (nᵢ² = n · p and p + Nd = n + Na) — Enter non-zero values for Ni, Nd, and Na to solve for both n and p:
		• If Nd ≥ Na: n = (Nd - Na)/2 + √(((Nd - Na)/2)² + nᵢ²),  p = nᵢ² / n
		• If Na > Nd: p = (Na - Nd)/2 + √(((Na - Nd)/2)² + nᵢ²),  n = nᵢ² / p
• Built-in 300 K Material Presets (available in both formula modes):
	• Silicon (Si): nᵢ = 1.5 × 10¹⁰ cm⁻³
	• Germanium (Ge): nᵢ = 2.4 × 10¹³ cm⁻³
	• Gallium Arsenide (GaAs): nᵢ = 2.1 × 10⁶ cm⁻³
	• Indium Phosphide (InP): nᵢ = 1.3 × 10⁷ cm⁻³
	• Other (0): Custom user-entered value for nᵢ (automatically identifies Silicon, Germanium, GaAs, or InP if a matching textbook nᵢ is entered)

Project Structure

Mostrar el código
Descargar diagrama en formato SVG

Architecture & Workflow

Every calculator inherits from Calculator (calculators/base.py) and follows a consistent lifecycle:
1. _info() — Displays required input formats, units, and physical constants.
2. run() — Orchestrates the calculation loop (_process() → _redo()):
	• _inputs() & _database() — Prompts for 300 K material presets or custom validated floating-point inputs (pressing Enter defaults to 0.0; negative and non-finite inputs are blocked).
	• _chk_for_var() — Verifies that the target unknown variable (0.0) or required non-zero inputs are valid before solving.
	• _calculate() — Computes the unknown parameter(s) using NumPy and classifies the material (N-type, P-type, or Intrinsic).
	• _report() — Prints formatted scientific notation results alongside all parameter values.
	• _redo() — Lets the user run a fresh calculation, modify a single variable and recalculate, or return to the main menu.

Requirements & Installation

• Python: 3.10 or higher (uses match/case structural pattern matching)
• Dependencies: numpy
Install NumPy if you don't already have it:
bash
pip install numpy
Usa el código con precaución.

Usage

Run the main script from the root project directory:
bash
python main.py
Usa el código con precaución.

Future Roadmap

More semiconductor physics calculators will be added to the calculators/ package in future updates, such as:
• Fermi level and intrinsic energy level calculations (EF, Ei)
• Carrier mobility, resistivity, and conductivity
• Drift and diffusion current densities
