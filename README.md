# Semiconductor Physics Calculator

A modular command-line application written in Python for solving semiconductor physics equations. Built with an extensible object-oriented design (`Calculator` base class), this project is structured to easily add more semiconductor calculators over time.

---

## Current Calculators

### 1. `Ni_temp_dependant` (`Ni_calculator.py`)
Solves for any single variable in the temperature-dependent intrinsic carrier concentration equation:

```text
nᵢ = √(Nc · Nv) · exp(-Eg / (2 · kB · T))
```

* **Constants Used:** Boltzmann constant `kB = 8.617 × 10⁻⁵ eV/K`
* **Variables Supported:**
  1. **`Ni`** — Intrinsic carrier concentration (`cm⁻³`)
  2. **`Nc`** — Conduction band effective density of states (`cm⁻³`)
  3. **`Nv`** — Valence band effective density of states (`cm⁻³`)
  4. **`Eg`** — Bandgap energy (`eV`)
  5. **`T`** — Absolute temperature (`K`)
* **Built-in 300 K Material Presets** *(available when solving for `Nc` or `Nv`)*:
  * **Silicon (Si):** `nᵢ = 1.5 × 10¹⁰ cm⁻³`, `Eg = 1.12 eV`
  * **Germanium (Ge):** `nᵢ = 2.4 × 10¹³ cm⁻³`, `Eg = 0.66 eV`
  * **Gallium Arsenide (GaAs):** `nᵢ = 2.1 × 10⁶ cm⁻³`, `Eg = 1.43 eV`
  * **Indium Phosphide (InP):** `nᵢ = 1.3 × 10⁷ cm⁻³`, `Eg = 1.34 eV`
  * **Other (`0`):** Custom user-entered values for `nᵢ`, `Eg`, and `T`

---

### 2. `major_minor_calculator` (`Ni_calculator.py`)
Solves for carrier concentrations and automatically classifies the semiconductor type (`N-type`, `P-type`, or `Intrinsic`) using the **Law of Mass Action** and **Charge Neutrality**:

```text
nᵢ² = n · p      and      p + Nd = n + Na
```

* **Calculation Modes Supported:**
  1. **`n` (Electrons)** — Solves `n = nᵢ² / p` given `p` and `nᵢ`
  2. **`p` (Holes)** — Solves `p = nᵢ² / n` given `n` and `nᵢ`
  3. **`n` and `p` (Extrinsic / Compensated)** — Solves exact carrier concentrations from donor (`Nd`) and acceptor (`Na`) doping concentrations:
     * If `Nd ≥ Na`: `n = (Nd - Na)/2 + √(((Nd - Na)/2)² + nᵢ²)`,  `p = nᵢ² / n`
     * If `Na > Nd`: `p = (Na - Nd)/2 + √(((Na - Nd)/2)² + nᵢ²)`,  `n = nᵢ² / p`
  4. **`ni` (Intrinsic Concentration)** — Solves `nᵢ = √(n · p)` given `n` and `p`
* **Built-in 300 K Material Presets** *(available in modes `1`, `2`, and `3`)*:
  * **Silicon (Si):** `nᵢ = 1.5 × 10¹⁰ cm⁻³`
  * **Germanium (Ge):** `nᵢ = 2.4 × 10¹³ cm⁻³`
  * **Gallium Arsenide (GaAs):** `nᵢ = 2.1 × 10⁶ cm⁻³`
  * **Indium Phosphide (InP):** `nᵢ = 1.3 × 10⁷ cm⁻³`
  * **Other (`0`):** Custom user-entered value for `nᵢ`

---

## Project Structure

```text
├── main.py             # Entry point, main loop, and calculator selector menu
├── calculator.py       # Base Calculator class providing standardized CLI banners/methods
└── Ni_calculator.py    # Intrinsic (Ni_temp_dependant) and carrier concentration (major_minor_calculator) calculators
```

### Architecture & Workflow
Every calculator inherits from `Calculator` (`calculator.py`) and follows a consistent lifecycle orchestrated by `select()` in `main.py`:
1. `info()` — Displays required input formats, units, and constants.
2. `options()` — Prompts the user to select which variable or mode to solve for.
3. `database()` *(optional)* — Lets the user load 300 K textbook material presets or enter custom values.
4. `calculate()` — Prompts for remaining variables, validates against division by zero, and computes the result using NumPy.
5. `report()` — Prints the formatted result alongside all parameter values and material classification.

---

## Requirements & Installation

* **Python:** 3.10 or higher (uses `match/case` structural pattern matching)
* **Dependencies:** `numpy`

Install NumPy if you don't already have it:
```bash
pip install numpy
```

---

## Usage

Run the main script from the project directory:
```bash
python main.py
```

---

## Future Roadmap

More semiconductor physics calculators will be added to `main.py` in future updates, such as:
* Fermi level and intrinsic energy level calculations (`EF`, `Ei`)
* Carrier mobility, resistivity, and conductivity
* Drift and diffusion current densities
