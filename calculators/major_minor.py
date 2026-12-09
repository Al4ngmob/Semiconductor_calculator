import numpy as np
from utils import get_float_input, press_enter_to_continue

from calculators.base import Calculator


class major_minor_calculator(Calculator):
    def __init__(self) -> None:
        super().__init__()
        self.type = "nᵢ^2 = (n * p) and  P + Nd = n + Na"
        self.material_type = ""
        self.material: str = ""
        self.Ni: float = 0.0
        self.Nd: float = 0.0
        self.Na: float = 0.0
        self.p: float = 0.0
        self.n: float = 0.0

    def _info(self):
        super()._info()
        print("""
            Chose 1 formula to use:
            Ni (Intrinsic carrier concentration) as format 1.0e10 in unit cm^(-3)
            Nd (Donor doping concentration) as format 1.0e10 in unit cm^(-3)
            Na (Acceptor doping concentration) as format 1.0e10 in unit cm^(-3)
            n (Electron carrier concentration) as format 1.0e10 in unit cm^(-3)
            p (Hole carrier concentration) as format 1.0e10 in unit cm^(-3)""")

    def _choose_form(self):
        while True:
            form = input("""
                Select formula:
                Enter 1 for nᵢ^2 = (n * p):
                    Need 2 out of 3:
                        Ni (Intrinsic carrier concentration)
                        n (Electron carrier concentration)
                        p (Hole carrier concentration)
                Enter 2 for nᵢ^2 = (n * p) and  P + Nd = n + Na:
                    Need all of the following:
                        Ni (Intrinsic carrier concentration)
                        Nd (Donor doping concentration)
                        Na (Acceptor doping concentration)
                    And calculates the following:
                        n (Electron carrier concentration)
                        p (Hole carrier concentration)
                        """).strip()
            if form == "1":
                self.type = "nᵢ^2 = (n * p)"
                break
            elif form == "2":
                self.type = "nᵢ^2 = (n * p) and  P + Nd = n + Na"
                break
            else:
                print("Invalid input")

    def _process(self):
        if not self.var_change:
            self._choose_form()
        print("selected: major_minor_calculator")
        print(f"Formula {self.type}")
        super()._process()

    def _database(self) -> None:
        super()._database()
        while True:
            print("""select material (only at 300k) if not select 0:
            1.- Silicon (Si): ni = 1.5e10
            2.- Germanium (Ge): ni = 2.4e13
            3.- Gallium arsenide (GaAs): ni = 2.1e6
            4.- Indium Phosphide (InP): ni = 1.3e7
            0.- other:""")
            material = input("Input option: ").strip()
            match material:
                case "1":
                    self.Ni = 1.5e10
                    self.material = "Silicon"
                    break

                case "2":
                    self.Ni = 2.4e13
                    self.material = "Germanium"
                    break

                case "3":
                    self.Ni = 2.1e6
                    self.material = "GaAs"
                    break

                case "4":
                    self.Ni = 1.3e7
                    self.material = "InP"
                    break

                case "0":
                    self.material = "other"
                    break

                case _:
                    print("invalid option\n")

    def _inputs(self) -> None:
        self.material = "other"
        self.material_type = ""
        super()._inputs()
        if self.type == "nᵢ^2 = (n * p) and  P + Nd = n + Na":
            if self.material == "other":
                self.Ni = self.Ni = get_float_input("Enter Ni: ", allow_zero=False)
            self.Nd = get_float_input("Enter Nd: ", allow_zero=False)
            self.Na = get_float_input("Enter Na: ", allow_zero=False)
        else:
            if self.material == "other":
                self.Ni = get_float_input("Enter Ni (or press Enter for 0): ")
            self.n = get_float_input("Enter n (or press Enter for 0): ")
            self.p = get_float_input("Enter p (or press Enter for 0): ")

    def _chk_for_var(self):
        if self.type == "nᵢ^2 = (n * p) and  P + Nd = n + Na":
            select_var = {1: self.Ni, 2: self.Nd, 3: self.Na}
            zero_options = [key for key, val in select_var.items() if val == 0.0]
            if len(zero_options) > 0:
                print("All variables must be var > 0")
                self.var_change = False
                self._process()
            else:
                self.option = 4
        else:
            select_var = {1: self.Ni, 2: self.n, 3: self.p}
            zero_options = [key for key, val in select_var.items() if val == 0.0]

            if len(zero_options) == 1:
                self.option = zero_options[0]
            elif len(zero_options) > 1:
                print("Only one variable can be 0")
                self.var_change = False
                self._process()
            else:
                print("At least one variable must be 0")
                self.var_change = False
                self._process()

    def _calculate(self):
        super()._calculate()

        match self.option:
            case 1:  # Solve for ni
                self.solve_for = "Solve for ni"
                self.Ni = float(np.sqrt(self.p * self.n))
                self.result = self.Ni

            case 2:  # Solve for n
                self.solve_for = "Solve for n"
                self.n = float(self.Ni**2 / self.p)
                self.result = self.n

            case 3:  # Solve for p
                self.solve_for = "Solve for p"
                self.p = float(self.Ni**2 / self.n)
                self.result = self.p

            case 4:  # Solve for n and p
                self.solve_for = "Solve for n and p"
                net_doping = self.Nd - self.Na
                if net_doping >= 0:
                    if net_doping == 0:
                        self.material_type = "Intrinsic"
                    else:
                        self.material_type = "N-type"
                    self.n = float(net_doping / 2 + np.sqrt((net_doping / 2)**2 + self.Ni**2))
                    self.p = float(self.Ni**2 / self.n)
                else:
                    self.material_type = "P-type"
                    self.p = float(-net_doping / 2 + np.sqrt((-net_doping / 2)**2 + self.Ni**2))
                    self.n = float(self.Ni**2 / self.p)

        if self.option in (1, 2, 3):
            if self.n > self.p:
                self.material_type = "N-type"
            elif self.p > self.n:
                self.material_type = "P-type"
            else:
                self.material_type = "Intrinsic"

    def _report(self):
        format_result: str = ""
        super()._report()
        if self.material == "other" and self.Ni == 1.5e10:
            self.material = "detected as: Silicon"
        elif self.material == "other" and self.Ni == 2.4e13:
            self.material = "detected as: Germanium"
        elif self.material == "other" and self.Ni == 2.1e6:
            self.material = "detected as: GaAs"
        elif self.material == "other" and self.Ni == 1.3e7:
            self.material = "detected as: InP"

        if self.option == 4:
            print(f"Using {self.type}")
            print(f"{self.solve_for} = \n")
            self.result = self.n
            format_result = f"{self.result:.3e} cm^(-3) electrons (n)"
            print(format_result)
            self.result = self.p
            format_result = f"{self.result:.3e} cm^(-3) holes (p)"
            print(format_result)
            print(f"""
                Material type: {self.material_type}
                Values:
                   Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
                   Na (Acceptor doping concentration): {self.Na:.3e} cm^(-3)
                   Nd (Donor doping concentration): {self.Nd:.3e} cm^(-3)
                   p (Holes): {self.p:.3e} cm^(-3)
                   n (Electrons): {self.n:.3e} cm^(-3)""")
        else:
            format_result = f"{self.result:.3e} cm^(-3)"
            print(f"""
                Using {self.type}
                {self.solve_for} = {format_result}
                Material type: {self.material_type}
                Values:
                   Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
                   p (Holes): {self.p:.3e} cm^(-3)
                   n (Electrons): {self.n:.3e} cm^(-3)""")
        press_enter_to_continue()

    def _redo(self):
        super()._redo()
        if self.redo_var == "1":
            return
        elif self.redo_var == "2":
            if self.type == "nᵢ^2 = (n * p) and  P + Nd = n + Na":
                print(f"""Current values:
                    Ni: {self.Ni:.3e}
                    Na: {self.Na:.3e}
                    Nd: {self.Nd:.3e}
                    p: {self.p:.3e}
                    n: {self.n:.3e}""")
                press_enter_to_continue()
                while True:
                    var_change = input("""
                        Input for variable to change:
                            1.- Ni
                            2.- Na
                            3.- Nd
                            0.- Exit
                            """).strip()
                    match var_change:
                        case "1":
                            self.Ni = get_float_input("Enter Ni: ", allow_zero=False)
                            break
                        case "2":
                            self.Na = get_float_input("Enter Na: ", allow_zero=False)
                            break
                        case "3":
                            self.Nd = get_float_input("Enter Nd: ", allow_zero=False)
                            break
                        case "0":
                                self.redo_var = ""
                                return
                        case _:
                            print("Invalid input")

                    print(f"""New values:
                        Ni: {self.Ni:.3e}
                        Na: {self.Na:.3e}
                        Nd: {self.Nd:.3e}
                        p: {self.p:.3e}
                        n: {self.n:.3e}""")
                    press_enter_to_continue()
            else:
                print(f"""Current values:
                    Ni: {self.Ni:.3e}
                    p: {self.p:.3e}
                    n: {self.n:.3e}""")
                press_enter_to_continue()
                while True:
                    var_change = input("""
                        Input for variable to change:
                            1.- Ni
                            2.- n
                            3.- p
                            0.- Exit
                            """).strip()
                    match var_change:
                        case "1":
                            self.Ni = get_float_input("Enter Ni (or press Enter for 0): ")
                            break
                        case "2":
                            self.n = get_float_input("Enter n (or press Enter for 0): ")
                            break
                        case "3":
                            self.p = get_float_input("Enter p (or press Enter for 0): ")
                            break
                        case "0":
                            self.redo_var = ""
                            return
                        case _:
                            print("Invalid input")

                while True:
                    var_recalc = input("""
                        Input for variable to calculate:
                            1.- Ni
                            2.- n
                            3.- p
                            0.- Exit
                            """).strip()
                    if var_change == var_recalc:
                        print("cannot change and recalculate the same variable (results would not change)")
                        continue
                    match var_recalc:
                        case "1":
                            self.Ni = 0.0
                            break
                        case "2":
                            self.n = 0.0
                            break
                        case "3":
                            self.p = 0.0
                            break
                        case "0":
                            self.redo_var = ""
                            return
                        case _:
                            print("Invalid input")

                print(f"""New values:
                    Ni: {self.Ni:.3e}
                    p: {self.p:.3e}
                    n: {self.n:.3e}""")
                press_enter_to_continue()
        else:
            return
