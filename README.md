# Semiconductor Physics Calculator

A modular command-line application written in Python for solving semiconductor physics equations. Built with an extensible object-oriented design (`Calculator` base class), this project is structured to easily add more semiconductor calculators over time.

---

## Current Calculators

### 1. `Ni_temp_dependant` (`Ni_calculator.py`)
Solves for any single variable in the temperature-dependent intrinsic carrier concentration equation:

\[n_i = \sqrt{N_c N_v} \exp\left(\frac{-E_g}{2 k_B T}\right)\]

* **Constants Used:** Boltzmann constant \(k_B = 8.617 \times 10^{-5}\text{ eV/K}\)
* **Variables Supported:**
  1. **`Ni`** — Intrinsic carrier concentration (\(\text{cm}^{-3}\))
  2. **`Nc`** — Conduction band effective density of states (\(\text{cm}^{-3}\))
  3. **`Nv`** — Valence band effective density of states (\(\text{cm}^{-3}\))
  4. **`Eg`** — Bandgap energy (\(\text{eV}\))
  5. **`T`** — Absolute temperature (\(\text{K}\))
* **Built-in 300 K Material Presets** *(available when solving for `Nc` or `Nv`)*:
  * **Silicon (Si):** \(n_i = 1.5 \times 10^{10}\text{ cm}^{-3}\), \(E_g = 1.12\text{ eV}\)
  * **Germanium (Ge):** \(n_i = 2.4 \times 10^{13}\text{ cm}^{-3}\), \(E_g = 0.66\text{ eV}\)
  * **Gallium Arsenide (GaAs):** \(n_i = 2.1 \times 10^{6}\text{ cm}^{-3}\), \(E_g = 1.43\text{ eV}\)
  * **Indium Phosphide (InP):** \(n_i = 1.3 \times 10^{7}\text{ cm}^{-3}\), \(E_g = 1.34\text{ eV}\)
  * **Other (`0`):** Custom user-entered values for \(n_i\), \(E_g\), and \(T\)

---

## Project Structure

```text
├── main.py             # Entry point, main loop, and calculator selector menu
├── calculator.py       # Base Calculator class providing standardized CLI banners/methods
└── Ni_calculator.py    # Temperature-dependent intrinsic carrier concentration calculator
```

### Architecture & Workflow
Every calculator inherits from `Calculator` (`calculator.py`) and follows a consistent lifecycle orchestrated by `select()` in `main.py`:
1. `info()` — Displays required input formats, units, and constants.
2. `options()` — Prompts the user to select which variable to solve for.
3. `database()` *(optional)* — Lets the user load 300 K textbook material presets or enter custom values.
4. `calculate()` — Prompts for remaining variables and computes the result using NumPy.
5. `report()` — Prints the formatted result alongside all five parameter values.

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
* Majority and minority carrier concentrations ($n_0, p_0, N_d, N_a$)
* Fermi level and intrinsic energy level calculations ($E_F, E_i$)
* Carrier mobility, resistivity, and conductivity
* Drift and diffusion current densities
