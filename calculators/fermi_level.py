import numpy as np
from utils import get_float_input, press_enter_to_continue

from calculators.base import Calculator

Kb: float = 8.617e-5


class fermi_level_calculator(Calculator):
    def __init__(self) -> None:
        super().__init__()
        self.type = "Fermi"
        self.material_type = ""
        self.material: str = "other"
        self.M_type: str = ""
        self.Ei: float = 0.0
        self.EF: float = 0.0
        self.Ec: float = 0.0
        self.Ev: float = 0.0
        self.Eg: float = 0.0
        self.Ni: float = 0.0
        self.Nc: float = 0.0
        self.Nv: float = 0.0
        self.n: float = 0.0
        self.p: float = 0.0
        self.T: float = 0.0

    def _info(self):
        super()._info()
        print("""
            Parameters and units:
                Ei (Intrinsic Fermi Energy level) as format 1.123 in unit eV
                EF (Fermi Energy level) as format 1.123 in unit eV
                Ec (Conduction Band edge energy) as format 1.123 in unit eV
                Ev (Valence Band edge energy) as format 1.123 in unit eV
                Eg (Bandgap energy) as format 1.123 in unit eV (Eg == Ec - Ev)
                Nc (Conduction Band effective density of states) as format 1.0e10 in unit cm^(-3)
                Nv (Valence Band effective density of states) as format 1.0e10 in unit cm^(-3)
                Ni (Intrinsic carrier concentration) as format 1.0e10 in unit cm^(-3)
                n (Electron carrier concentration) as format 1.0e10 in unit cm^(-3)
                p (Hole carrier concentration) as format 1.0e10 in unit cm^(-3)
                T (Absolute temperature) as format 300 in unit K must be more than 0""")

    def _choose_form(self):
        while True:
            form = input("""
                Select formula:
                Enter 1 for Intrinsic Fermi Level
                Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc):
                    Input all but one (which will be calculated):
                        Ei (Intrinsic Fermi Energy level)
                        Eg (Bandgap energy) == Ec - Ev
                        T (Absolute temperature)
                        Nv (Valence Band effective density of states)
                        Nc (Conduction Band effective density of states)

                Enter 2 for Extrinsic Fermi level Relative to Ei
                EF = Ei +- (Kb * T) * ln((n or p) / Ni):
                    Input all but one (which will be calculated):
                        EF (Fermi Energy level)
                        Ei (Intrinsic Fermi Energy level)
                        T (Absolute temperature)
                        n (Electron carrier concentration) or p (Hole carrier concentration)
                        Ni (Intrinsic carrier concentration)

                Enter 3 for Extrinsic Fermi level Relative to Band edges
                EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n)):
                    Input all but one (which will be calculated):
                        EF (Fermi Energy level)
                        Ec (Conduction Band edge energy) or Ev (Valence Band edge energy)
                        Nc (Conduction Band effective density of states) or Nv (Valence Band effective density of states)
                        n (Electron carrier concentration) or p (Hole carrier concentration)
                        T (Absolute temperature)
                        """).strip()
            if form == "1":
                self.type = "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)"
                break
            elif form == "2":
                self.type = "EF = Ei +- (Kb * T) * ln((n or p) / Ni)"
                break
            elif form == "3":
                self.type = "EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n))"
                break
            else:
                print("Invalid input")

    def _process(self):
        if not self.var_change:
            self._choose_form()
        print("selected: fermi_level_calculator")
        print(f"Formula: {self.type}")
        print("Stored materials only available for formula Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)")
        press_enter_to_continue()
        super()._process()

    def _database(self) -> None:
        super()._database()
        if self.type != "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)":
            return
        while True:
            print("""If you select a material only Ei can be calculated at 300 K
            select material (only at 300 K) taking Ev = 0 eV as reference so Ec = Eg, or select 0:
            1.- Silicon (Si): ni = 1.5e10, Eg = 1.12 eV, Nc = 2.8e19 cm^(-3), Nv = 1.04e19 cm^(-3)
            2.- Germanium (Ge): ni = 2.4e13, Eg = 0.66 eV, Nc = 1.04e19 cm^(-3), Nv = 6.0e18 cm^(-3)
            3.- Gallium arsenide (GaAs): ni = 2.1e6, Eg = 1.43 eV, Nc = 4.7e17 cm^(-3), Nv = 7.0e18 cm^(-3)
            4.- Indium Phosphide (InP): ni = 1.3e7, Eg = 1.34 eV, Nc = 5.7e17 cm^(-3), Nv = 1.1e19 cm^(-3)
            0.- other:""")
            material = input("Input option: ").strip()
            match material:
                case "1":
                    self.Ni = 1.5e10
                    self.Eg = 1.12
                    self.Nc = 2.8e19
                    self.Nv = 1.04e19
                    self.material = "Silicon"
                    break

                case "2":
                    self.Ni = 2.4e13
                    self.Eg = 0.66
                    self.Nc = 1.04e19
                    self.Nv = 6.0e18
                    self.material = "Germanium"
                    break

                case "3":
                    self.Ni = 2.1e6
                    self.Eg = 1.43
                    self.Nc = 4.7e17
                    self.Nv = 7.0e18
                    self.material = "GaAs"
                    break

                case "4":
                    self.Ni = 1.3e7
                    self.Eg = 1.34
                    self.Nc = 5.7e17
                    self.Nv = 1.1e19
                    self.material = "InP"
                    break

                case "0":
                    self.material = "other"
                    break

                case _:
                    print("invalid option\n")
            if self.material != "other":
                self.T = 300.0

    def _inputs(self) -> None:
        super()._inputs()
        if self.type == "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)":
            if self.material != "other":
                return
            self.Ei = get_float_input("Enter Ei (or press enter for 0): ")
            self.Eg = get_float_input("Enter Eg (or press enter for 0): ")
            self.T = get_float_input("Enter T (or press enter for 0): ")
            self.Nv = get_float_input("Enter Nv (or press enter for 0): ")
            self.Nc = get_float_input("Enter Nc (or press enter for 0): ")
        elif self.type == "EF = Ei +- (Kb * T) * ln((n or p) / Ni)":
            self.EF = get_float_input("Enter EF (or press enter for 0): ")
            self.Ei = get_float_input("Enter Ei (or press enter for 0): ")
            self.T = get_float_input("Enter T (or press enter for 0): ")
            self.Ni = get_float_input("Enter Ni (or press enter for 0): ")
            while True:
                choose_p_or_n = input("Input 1 for p or input 2 for n: ").strip()
                match choose_p_or_n:
                    case "1":
                        self.p = get_float_input("Enter p (or press Enter for 0): ")
                        self.material_type = "P-type"
                        break
                    case "2":
                        self.n = get_float_input("Enter n (or press Enter for 0): ")
                        self.material_type = "N-type"
                        break
                    case _:
                        print("invalid option")
        else:  # EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n))
            self.EF = get_float_input("Enter EF (or press enter for 0): ")
            self.T = get_float_input("Enter T (or press enter for 0): ")
            while True:
                choose_Ev_or_Ec = input("Input 1 for Ec and Nc or input 2 for Ev and Nv: ").strip()
                match choose_Ev_or_Ec:
                    case "1":
                        self.Ec = get_float_input("Enter Ec (or press Enter for 0): ")
                        self.Nc = get_float_input("Enter Nc (or press Enter for 0): ")
                        self.n = get_float_input("Enter n (or press enter for 0): ")
                        self.material_type = "N-type"
                        break
                    case "2":
                        self.Ev = get_float_input("Enter Ev (or press Enter for 0): ")
                        self.Nv = get_float_input("Enter Nv (or press Enter for 0): ")
                        self.p = get_float_input("Enter p (or press enter for 0): ")
                        self.material_type = "P-type"
                        break
                    case _:
                        print("invalid option")

    def _chk_for_var(self):
        if self.type == "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)":
            if self.material != "other":
                self.option = 1
                return
            select_var = {1: self.Ei, 2: self.Eg, 3: self.T, 4: self.Nv, 5: self.Nc}
            zero_options = [key for key, val in select_var.items() if val == 0.0]
            if len(zero_options) == 1:
                self.option = zero_options[0]
            elif len(zero_options) > 1:
                print("Only one variable can be 0")
                self._process()
            else:
                print("At least one variable must be 0")
                self._process()
        elif self.type == "EF = Ei +- (Kb * T) * ln((n or p) / Ni)":
            if self.material_type == "P-type":
                select_var = {1: self.EF, 2: self.Ei, 3: self.T, 4: self.p, 5: self.Ni}
            else:
                select_var = {1: self.EF, 2: self.Ei, 3: self.T, 4: self.n, 5: self.Ni}

            zero_options = [key for key, val in select_var.items() if val == 0.0]

            if len(zero_options) == 1:
                self.option = zero_options[0]
            elif len(zero_options) > 1:
                print("Only one variable can be 0")
                self._process()
            else:
                print("At least one variable must be 0")
                self._process()
        else:  # EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n))
            if self.material_type == "N-type":
                select_var = {1: self.EF, 2: self.Ec, 3: self.T, 4: self.Nc, 5: self.n}
            else:
                select_var = {1: self.EF, 2: self.Ev, 3: self.T, 4: self.Nv, 5: self.p}

            zero_options = [key for key, val in select_var.items() if val == 0.0]

            if len(zero_options) == 1:
                self.option = zero_options[0]
            elif len(zero_options) > 1:
                print("Only one variable can be 0")
                self._process()
            else:
                print("At least one variable must be 0")
                self._process()

    def _calculate(self):
        super()._calculate()

        # Global validation for T when T is NOT the variable being solved for (option != 3)
        if self.option != 3 and self.T <= 0:
            raise ValueError("Temperature (T) must be strictly greater than 0 K.")

        if self.type == "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)":
            match self.option:
                case 1:  # Solve for Ei
                    if self.Nv <= 0 or self.Nc <= 0:
                        raise ValueError("Nv and Nc must be strictly greater than 0.")
                    self.solve_for = "Solve for Ei"
                    self.Ei = float((self.Eg / 2) + (Kb * self.T / 2) * np.log(self.Nv / self.Nc))
                    self.result = self.Ei

                case 2:  # Solve for Eg
                    if self.Nv <= 0 or self.Nc <= 0:
                        raise ValueError("Nv and Nc must be strictly greater than 0.")
                    self.solve_for = "Solve for Eg with Ei"
                    self.Eg = float(2 * (self.Ei - ((Kb * self.T / 2) * np.log(self.Nv / self.Nc))))
                    self.result = self.Eg

                case 3:  # Solve for T
                    if self.Nv <= 0 or self.Nc <= 0:
                        raise ValueError("Nv and Nc must be strictly greater than 0.")
                    if self.Nv == self.Nc:
                        raise ZeroDivisionError("Cannot solve for T when Nv == Nc (ln(1) = 0 causes division by zero).")
                    self.solve_for = "Solve for T"
                    self.T = float((2 * (self.Ei - (self.Eg / 2))) / (Kb * np.log(self.Nv / self.Nc)))
                    self.result = self.T

                case 4:  # Solve for Nv
                    if self.Nc <= 0:
                        raise ValueError("Nc must be strictly greater than 0.")
                    self.solve_for = "Solve for Nv"
                    self.Nv = float(self.Nc * np.exp((2 * (self.Ei - (self.Eg / 2))) / (Kb * self.T)))
                    self.result = self.Nv

                case 5:  # Solve for Nc
                    if self.Nv <= 0:
                        raise ValueError("Nv must be strictly greater than 0.")
                    self.solve_for = "Solve for Nc"
                    self.Nc = float(self.Nv / np.exp((2 * (self.Ei - (self.Eg / 2))) / (Kb * self.T)))
                    self.result = self.Nc

        elif self.type == "EF = Ei +- (Kb * T) * ln((n or p) / Ni)":
            match self.option:
                case 1:  # Solve for EF
                    if self.Ni <= 0 or (self.material_type == "N-type" and self.n <= 0) or (self.material_type == "P-type" and self.p <= 0):
                        raise ValueError("Carrier concentrations (n, p, Ni) must be strictly greater than 0.")
                    self.solve_for = "Solve for EF with Ei"
                    if self.material_type == "N-type":
                        self.EF = float(self.Ei + (Kb * self.T) * np.log(self.n / self.Ni))
                    else:
                        self.EF = float(self.Ei - (Kb * self.T) * np.log(self.p / self.Ni))
                    self.result = self.EF

                case 2:  # Solve for Ei
                    if self.Ni <= 0 or (self.material_type == "N-type" and self.n <= 0) or (self.material_type == "P-type" and self.p <= 0):
                        raise ValueError("Carrier concentrations (n, p, Ni) must be strictly greater than 0.")
                    self.solve_for = "Solve for Ei with EF"
                    if self.material_type == "N-type":
                        self.Ei = float(self.EF - (Kb * self.T) * np.log(self.n / self.Ni))
                    else:
                        self.Ei = float(self.EF + (Kb * self.T) * np.log(self.p / self.Ni))
                    self.result = self.Ei

                case 3:  # Solve for T
                    if self.Ni <= 0 or (self.material_type == "N-type" and self.n <= 0) or (self.material_type == "P-type" and self.p <= 0):
                        raise ValueError("Carrier concentrations (n, p, Ni) must be strictly greater than 0.")
                    if (self.material_type == "N-type" and self.n == self.Ni) or (self.material_type == "P-type" and self.p == self.Ni):
                        raise ZeroDivisionError("Cannot solve for T when carrier concentration equals Ni (ln(1) = 0 causes division by zero).")
                    self.solve_for = "Solve for T"
                    if self.material_type == "N-type":
                        self.T = float((self.EF - self.Ei) / (Kb * np.log(self.n / self.Ni)))
                    else:
                        self.T = float((self.Ei - self.EF) / (Kb * np.log(self.p / self.Ni)))
                    self.result = self.T

                case 4:  # Solve for n or p
                    if self.Ni <= 0:
                        raise ValueError("Ni must be strictly greater than 0.")
                    if self.material_type == "N-type":
                        self.solve_for = "Solve for n"
                        self.n = float(self.Ni * np.exp((self.EF - self.Ei) / (Kb * self.T)))
                        self.result = self.n
                    else:
                        self.solve_for = "Solve for p"
                        self.p = float(self.Ni * np.exp((self.Ei - self.EF) / (Kb * self.T)))
                        self.result = self.p

                case 5:  # Solve for Ni
                    if (self.material_type == "N-type" and self.n <= 0) or (self.material_type == "P-type" and self.p <= 0):
                        raise ValueError("Carrier concentration (n or p) must be strictly greater than 0.")
                    self.solve_for = "Solve for Ni"
                    if self.material_type == "N-type":
                        self.Ni = float(self.n / np.exp((self.EF - self.Ei) / (Kb * self.T)))
                    else:
                        self.Ni = float(self.p / np.exp((self.Ei - self.EF) / (Kb * self.T)))
                    self.result = self.Ni

        else:  # EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n))
            match self.option:
                case 1:  # Solve for EF
                    if (self.material_type == "N-type" and (self.Nc <= 0 or self.n <= 0)) or (
                        self.material_type == "P-type" and (self.Nv <= 0 or self.p <= 0)
                    ):
                        raise ValueError("Densities of states (Nc, Nv) and carrier concentrations (n, p) must be strictly greater than 0.")
                    self.solve_for = "Solve for EF with Ev or Ec"
                    if self.material_type == "N-type":
                        self.EF = float(self.Ec - (Kb * self.T) * np.log(self.Nc / self.n))
                    else:
                        self.EF = float(self.Ev + (Kb * self.T) * np.log(self.Nv / self.p))
                    self.result = self.EF

                case 2:  # Solve for Ec or Ev
                    if (self.material_type == "N-type" and (self.Nc <= 0 or self.n <= 0)) or (
                        self.material_type == "P-type" and (self.Nv <= 0 or self.p <= 0)
                    ):
                        raise ValueError("Densities of states (Nc, Nv) and carrier concentrations (n, p) must be strictly greater than 0.")
                    if self.material_type == "N-type":
                        self.solve_for = "Solve for Ec"
                        self.Ec = float(self.EF + (Kb * self.T) * np.log(self.Nc / self.n))
                        self.result = self.Ec
                    else:
                        self.solve_for = "Solve for Ev"
                        self.Ev = float(self.EF - (Kb * self.T) * np.log(self.Nv / self.p))
                        self.result = self.Ev

                case 3:  # Solve for T
                    if (self.material_type == "N-type" and (self.Nc <= 0 or self.n <= 0)) or (
                        self.material_type == "P-type" and (self.Nv <= 0 or self.p <= 0)
                    ):
                        raise ValueError("Densities of states (Nc, Nv) and carrier concentrations (n, p) must be strictly greater than 0.")
                    if (self.material_type == "N-type" and self.Nc == self.n) or (
                        self.material_type == "P-type" and self.Nv == self.p
                    ):
                        raise ZeroDivisionError("Cannot solve for T when density of states equals carrier concentration (ln(1) = 0 causes division by zero).")
                    self.solve_for = "Solve for T"
                    if self.material_type == "N-type":
                        self.T = float((self.Ec - self.EF) / (Kb * np.log(self.Nc / self.n)))
                    else:
                        self.T = float((self.EF - self.Ev) / (Kb * np.log(self.Nv / self.p)))
                    self.result = self.T

                case 4:  # Solve for Nc or Nv
                    if (self.material_type == "N-type" and self.n <= 0) or (self.material_type == "P-type" and self.p <= 0):
                        raise ValueError("Carrier concentration (n or p) must be strictly greater than 0.")
                    if self.material_type == "N-type":
                        self.solve_for = "Solve for Nc"
                        self.Nc = float(self.n * np.exp((self.Ec - self.EF) / (Kb * self.T)))
                        self.result = self.Nc
                    else:
                        self.solve_for = "Solve for Nv"
                        self.Nv = float(self.p * np.exp((self.EF - self.Ev) / (Kb * self.T)))
                        self.result = self.Nv

                case 5:  # Solve for n or p
                    if (self.material_type == "N-type" and self.Nc <= 0) or (self.material_type == "P-type" and self.Nv <= 0):
                        raise ValueError("Effective density of states (Nc or Nv) must be strictly greater than 0.")
                    if self.material_type == "N-type":
                        self.solve_for = "Solve for n"
                        self.n = float(self.Nc / np.exp((self.Ec - self.EF) / (Kb * self.T)))
                        self.result = self.n
                    else:
                        self.solve_for = "Solve for p"
                        self.p = float(self.Nv / np.exp((self.EF - self.Ev) / (Kb * self.T)))
                        self.result = self.p

    def _report(self):
        format_result: str = ""
        super()._report()

        if self.option == 1 or self.option == 2:
            format_result = f"{round(float(self.result), 3)} eV"
        elif self.option == 3:
            format_result = f"{round(float(self.result), 3)} K"
        else:
            format_result = f"{self.result:.3e} cm^(-3)"

        if self.type == "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)":
            print(f"""
                Using {self.type}
                {self.solve_for} = {format_result}
                Values:
                   Ei (Intrinsic Fermi Energy level): {round(float(self.Ei), 3)} eV
                   Eg (Bandgap energy): {round(float(self.Eg), 3)} eV
                   T  (Absolute temperature): {round(float(self.T), 3)} K
                   Nc (Conduction Band effective density of states): {self.Nc:.3e} cm^(-3)
                   Nv (Valence Band effective density of states): {self.Nv:.3e} cm^(-3)""")
        elif self.type == "EF = Ei +- (Kb * T) * ln((n or p) / Ni)":
            if self.EF > self.Ei:
                self.M_type = "N-type"
            elif self.EF < self.Ei:
                self.M_type = "P-type"
            else:
                self.M_type = "Intrinsic"

            if self.material_type == "N-type":
                print(f"""
                    Using {self.type}
                    {self.solve_for} = {format_result}
                    Values:
                       EF (Fermi Energy level): {round(float(self.EF), 3)} eV
                       Ei (Intrinsic Fermi Energy level): {round(float(self.Ei), 3)} eV
                       T  (Absolute temperature): {round(float(self.T), 3)} K
                       n  (Electron carrier concentration): {self.n:.3e} cm^(-3)
                       Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
                       Material type: {self.M_type}""")
            else:
                print(f"""
                    Using {self.type}
                    {self.solve_for} = {format_result}
                    Values:
                       EF (Fermi Energy level): {round(float(self.EF), 3)} eV
                       Ei (Intrinsic Fermi Energy level): {round(float(self.Ei), 3)} eV
                       T  (Absolute temperature): {round(float(self.T), 3)} K
                       p  (Hole carrier concentration): {self.p:.3e} cm^(-3)
                       Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
                       Material type: {self.M_type}""")
        else:  # EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n))
            if (self.material_type == "N-type" and self.EF >= self.Ec) or (
                self.material_type == "P-type" and self.EF <= self.Ev
            ):
                print("""
                Degenerate Semiconductor Warning:
                The Boltzmann approximation breaks down due to degenerate doping.
                Result may not be accurate due to requirement of Fermi-Dirac integrals.
                """)

            if self.material_type == "N-type":
                print(f"""
                    Using {self.type}
                    {self.solve_for} = {format_result}
                    Values:
                       EF (Fermi Energy level): {round(float(self.EF), 3)} eV
                       Ec (Conduction Band edge energy): {round(float(self.Ec), 3)} eV
                       T  (Absolute temperature): {round(float(self.T), 3)} K
                       n  (Electron carrier concentration): {self.n:.3e} cm^(-3)
                       Nc (Conduction Band effective density of states): {self.Nc:.3e} cm^(-3)""")
            else:
                print(f"""
                    Using {self.type}
                    {self.solve_for} = {format_result}
                    Values:
                       EF (Fermi Energy level): {round(float(self.EF), 3)} eV
                       Ev (Valence Band edge energy): {round(float(self.Ev), 3)} eV
                       T  (Absolute temperature): {round(float(self.T), 3)} K
                       p  (Hole carrier concentration): {self.p:.3e} cm^(-3)
                       Nv (Valence Band effective density of states): {self.Nv:.3e} cm^(-3)""")
        press_enter_to_continue()

    def _redo(self):
        super()._redo()
        if self.redo_var == "1":
            return
        elif self.redo_var == "2":
            change: str = ""

            if self.type == "Ei = (Eg / 2) + (Kb * T / 2) * ln(Nv / Nc)":
                print(f"""Current values:
                    Ei: {round(float(self.Ei), 3)} eV
                    Eg: {round(float(self.Eg), 3)} eV
                    T:  {round(float(self.T), 3)} K
                    Nc: {self.Nc:.3e} cm^(-3)
                    Nv: {self.Nv:.3e} cm^(-3)""")
                press_enter_to_continue()
                while True:
                    var_change = input("""
                        Input for variable to change:
                            1.- Ei
                            2.- Eg
                            3.- T
                            4.- Nc
                            5.- Nv
                            0.- Exit
                            """).strip()
                    match var_change:
                        case "1":
                            self.Ei = get_float_input("Enter Ei: ", allow_zero=False)
                            break
                        case "2":
                            self.Eg = get_float_input("Enter Eg: ", allow_zero=False)
                            break
                        case "3":
                            self.T = get_float_input("Enter T: ", allow_zero=False)
                            break
                        case "4":
                            self.Nc = get_float_input("Enter Nc: ", allow_zero=False)
                            break
                        case "5":
                            self.Nv = get_float_input("Enter Nv: ", allow_zero=False)
                            break
                        case "0":
                            self.redo_var = ""
                            return
                        case _:
                            print("Invalid input")

                while True:
                    var_recalc = input("""
                Input for variable to calculate:
                    1.- Ei
                    2.- Eg
                    3.- T
                    4.- Nc
                    5.- Nv
                    0.- Exit
                    """).strip()
                    if var_change == var_recalc:
                        print("Cannot change and recalculate the same variable (results would not change)")
                        continue
                    match var_recalc:
                        case "1":
                            self.Ei = 0.0
                            break
                        case "2":
                            self.Eg = 0.0
                            break
                        case "3":
                            self.T = 0.0
                            break
                        case "4":
                            self.Nc = 0.0
                            break
                        case "5":
                            self.Nv = 0.0
                            break
                        case "0":
                            return
                        case _:
                            print("Invalid input")

                print(f"""New values:
                        Ei: {self.Ei:.3e}
                        Eg: {self.Eg:.3e}
                        T:  {self.T:.3e}
                        Nc: {self.Nc:.3e}
                        Nv: {self.Nv:.3e}""")
                press_enter_to_continue()

            elif self.type == "EF = Ei +- (Kb * T) * ln((n or p) / Ni)":
                change = ""
                if self.material_type == "N-type":
                    print(f"""Current values:
                        EF: {round(float(self.EF), 3)} eV
                        Ei: {round(float(self.Ei), 3)} eV
                        T:  {round(float(self.T), 3)} K
                        n:  {self.n:.3e} cm^(-3)
                        Ni: {self.Ni:.3e} cm^(-3)""")
                    while True:
                        change = input("Change to p instead of n (y/n): ").strip().lower()
                        if change in ("y", "n"):
                            if change == "y":
                                self.material_type = "P-type"
                            break
                        print("Invalid input")
                else:
                    print(f"""Current values:
                        EF: {round(float(self.EF), 3)} eV
                        Ei: {round(float(self.Ei), 3)} eV
                        T:  {round(float(self.T), 3)} K
                        p:  {self.p:.3e} cm^(-3)
                        Ni: {self.Ni:.3e} cm^(-3)""")
                    while True:
                        change = input("Change to n instead of p (y/n): ").strip().lower()
                        if change in ("y", "n"):
                            if change == "y":
                                self.material_type = "N-type"
                            break
                        print("Invalid input")

                while True:
                    var_change = input("""
                        Input for variable to change:
                            1.- EF
                            2.- Ei
                            3.- T
                            4.- p or n
                            5.- Ni
                            0.- Exit
                            """).strip()
                    match var_change:
                        case "1":
                            self.EF = get_float_input("Enter EF: ", allow_zero=False)
                            break
                        case "2":
                            self.Ei = get_float_input("Enter Ei: ", allow_zero=False)
                            break
                        case "3":
                            self.T = get_float_input("Enter T: ", allow_zero=False)
                            break
                        case "4":
                            if self.material_type == "N-type":
                                self.n = get_float_input("Enter n: ", allow_zero=False)
                            else:
                                self.p = get_float_input("Enter p: ", allow_zero=False)
                            break
                        case "5":
                            self.Ni = get_float_input("Enter Ni: ", allow_zero=False)
                            break
                        case "0":
                            self.redo_var = ""
                            return
                        case _:
                            print("Invalid input")

                while True:
                    var_recalc = input("""
                Input for variable to calculate:
                    1.- EF
                    2.- Ei
                    3.- T
                    4.- n or p
                    5.- Ni
                    0.- Exit
                    """).strip()
                    if var_change == var_recalc:
                        print("Cannot change and recalculate the same variable (results would not change)")
                        continue
                    match var_recalc:
                        case "1":
                            self.EF = 0.0
                            break
                        case "2":
                            self.Ei = 0.0
                            break
                        case "3":
                            self.T = 0.0
                            break
                        case "4":
                            if self.material_type == "N-type":
                                self.n = 0.0
                            else:
                                self.p = 0.0
                            break
                        case "5":
                            self.Ni = 0.0
                            break
                        case "0":
                            return
                        case _:
                            print("Invalid input")

                if self.material_type == "N-type":
                    print(f"""New values:
                        EF: {self.EF:.3e}
                        Ei: {self.Ei:.3e}
                        T:  {self.T:.3e}
                        n:  {self.n:.3e}
                        Ni: {self.Ni:.3e}""")
                else:
                    print(f"""New values:
                        EF: {self.EF:.3e}
                        Ei: {self.Ei:.3e}
                        T:  {self.T:.3e}
                        p:  {self.p:.3e}
                        Ni: {self.Ni:.3e}""")

                press_enter_to_continue()

            else:  # EF = (Ev or Ec) +- (Kb * T) * ln((Nv or Nc) / (p or n))
                change = ""
                if self.material_type == "N-type":
                    print(f"""Current values:
                        EF: {round(float(self.EF), 3)} eV
                        Ec: {round(float(self.Ec), 3)} eV
                        T:  {round(float(self.T), 3)} K
                        n:  {self.n:.3e} cm^(-3)
                        Nc: {self.Nc:.3e} cm^(-3)""")
                    while True:
                        change = input("Change to Ev, Nv, and p instead of Ec, Nc, and n (y/n): ").strip().lower()
                        if change in ("y", "n"):
                            if change == "y":
                                self.material_type = "P-type"
                            break
                        print("Invalid input")
                else:
                    print(f"""Current values:
                        EF: {round(float(self.EF), 3)} eV
                        Ev: {round(float(self.Ev), 3)} eV
                        T:  {round(float(self.T), 3)} K
                        p:  {self.p:.3e} cm^(-3)
                        Nv: {self.Nv:.3e} cm^(-3)""")
                    while True:
                        change = input("Change to Ec, Nc, and n instead of Ev, Nv, and p (y/n): ").strip().lower()
                        if change in ("y", "n"):
                            if change == "y":
                                self.material_type = "N-type"
                            break
                        print("Invalid input")

                while True:
                    var_change = input("""
                        Input for variable to change:
                            1.- EF
                            2.- Ec or Ev
                            3.- T
                            4.- p or n
                            5.- Nc or Nv
                            0.- Exit
                            """).strip()
                    match var_change:
                        case "1":
                            self.EF = get_float_input("Enter EF: ", allow_zero=False)
                            break
                        case "2":
                            if self.material_type == "N-type":
                                self.Ec = get_float_input("Enter Ec: ", allow_zero=False)
                            else:
                                self.Ev = get_float_input("Enter Ev: ", allow_zero=False)
                            break
                        case "3":
                            self.T = get_float_input("Enter T: ", allow_zero=False)
                            break
                        case "4":
                            if self.material_type == "N-type":
                                self.n = get_float_input("Enter n: ", allow_zero=False)
                            else:
                                self.p = get_float_input("Enter p: ", allow_zero=False)
                            break
                        case "5":
                            if self.material_type == "N-type":
                                self.Nc = get_float_input("Enter Nc: ", allow_zero=False)
                            else:
                                self.Nv = get_float_input("Enter Nv: ", allow_zero=False)
                            break
                        case "0":
                            self.redo_var = ""
                            return
                        case _:
                            print("Invalid input")

                while True:
                    var_recalc = input("""
                Input for variable to calculate:
                    1.- EF
                    2.- Ec or Ev
                    3.- T
                    4.- n or p
                    5.- Nc or Nv
                    0.- Exit
                    """).strip()
                    if var_change == var_recalc:
                        print("Cannot change and recalculate the same variable (results would not change)")
                        continue
                    match var_recalc:
                        case "1":
                            self.EF = 0.0
                            break
                        case "2":
                            if self.material_type == "N-type":
                                self.Ec = 0.0
                                if change == "y":
                                    self.n = get_float_input("Enter n: ", allow_zero=False)
                                    self.Nc = get_float_input("Enter Nc: ", allow_zero=False)
                            else:
                                self.Ev = 0.0
                                if change == "y":
                                    self.p = get_float_input("Enter p: ", allow_zero=False)
                                    self.Nv = get_float_input("Enter Nv: ", allow_zero=False)
                            break
                        case "3":
                            self.T = 0.0
                            break
                        case "4":
                            if self.material_type == "N-type":
                                self.n = 0.0
                                if change == "y":
                                    self.Ec = get_float_input("Enter Ec: ", allow_zero=False)
                                    self.Nc = get_float_input("Enter Nc: ", allow_zero=False)
                            else:
                                self.p = 0.0
                                if change == "y":
                                    self.Ev = get_float_input("Enter Ev: ", allow_zero=False)
                                    self.Nv = get_float_input("Enter Nv: ", allow_zero=False)
                            break
                        case "5":
                            if self.material_type == "N-type":
                                self.Nc = 0.0
                                if change == "y":
                                    self.Ec = get_float_input("Enter Ec: ", allow_zero=False)
                                    self.n = get_float_input("Enter n: ", allow_zero=False)
                            else:
                                self.Nv = 0.0
                                if change == "y":
                                    self.Ev = get_float_input("Enter Ev: ", allow_zero=False)
                                    self.p = get_float_input("Enter p: ", allow_zero=False)
                            break
                        case "0":
                            return
                        case _:
                            print("Invalid input")

                if self.material_type == "N-type":
                    print(f"""New values:
                        EF: {self.EF:.3e}
                        Ec: {self.Ec:.3e}
                        T:  {self.T:.3e}
                        n:  {self.n:.3e}
                        Nc: {self.Nc:.3e}""")
                else:
                    print(f"""New values:
                        EF: {self.EF:.3e}
                        Ev: {self.Ev:.3e}
                        T:  {self.T:.3e}
                        p:  {self.p:.3e}
                        Nv: {self.Nv:.3e}""")

                press_enter_to_continue()
        else:
            return
