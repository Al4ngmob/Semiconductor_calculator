import numpy as np
from calculator import Calculator

Kb: float = 8.617e-5


class Ni_temp_dependant(Calculator):
    def __init__(self) -> None:
        super().__init__()
        self.type = "nᵢ = √(Nc·Nv) · exp(-Eg / (2·kB·T)"
        self.result: float = 0.0
        self.material: str = ""
        self.solve_for: str = ""
        self.option: int = 0
        self.Ni: float = 0.0
        self.Nc: float = 0.0
        self.Nv: float = 0.0
        self.Eg: float = 0.0
        self.temp: float = 0.0

    def info(self):
        super().info()
        print(f"""Ni (Intrinsic carrier concentration) as format 1.0e10 in unit cm^(-3)
            Nc (Conduction band effective density of states) as format 1.0e10 in unit cm^(-3)
            Nv (Valence band effective density of states) as format 1.0e10 in unit cm^(-3)
            Eg (Bandgap energy) as format 2.123 in units eV
            T (Temperature) 300.123 in kelvin
            It also has Boltzmann constant (Kb) as {Kb} eV
            While it accepts negative values those wouldnt be correct values""")

    def options(self) -> None:
        while True:
            print("Solve for:")
            print("1.- Ni")
            print("2.- Nc")
            print("3.- Nv")
            print("4.- Eg")
            print("5.- T")
            option = input("input as number: ").strip()
            if option in ("1", "2", "3", "4", "5"):
                self.option = int(option)
                break
            print("invalid option")

    def database(self) -> None:
        if self.option != 2 and self.option != 3:
            return
        super().database()
        while True:
            material = input("""select material (only at 300k) if not select 0:
            1.- Silicon (Si): ni = 1.5e10, Eg = 1.12 eV
            2.- Germanium (Ge): ni = 2.4e13, Eg = 0.66 eV
            3.- Gallium arsenide (GaAs): ni = 2.1e6, Eg = 1.43 eV
            4.- Indium Phosphide (InP): ni = 1.3e7, Eg = 1.34 ev
            0.- other:
                """).strip()
            if material in ("1", "2", "3", "4"):
                self.temp = 300.0
            match material:
                case "1":
                    self.Ni = 1.5e10
                    self.Eg = 1.12
                    self.material = "Silicon"
                    break

                case "2":
                    self.Ni = 2.4e13
                    self.Eg = 0.66
                    self.material = "Germanium"
                    break

                case "3":
                    self.Ni = 2.1e6
                    self.Eg = 1.43
                    self.material = "GaAs"
                    break

                case "4":
                    self.Ni = 1.3e7
                    self.Eg = 1.34
                    self.material = "InP"
                    break

                case "0":
                    self.material = "Other"
                    print("You will need to input Ni, Eg, T")
                    break

                case _:
                    print("invalid option\n")

    def calculate(self):
        super().calculate()

        match self.option:
            case 1:  # Solve for Ni
                self.solve_for = "Solve for Ni"
                self.Nc = float(input("Input for Nc: "))
                self.Nv = float(input("Input for Nv: "))
                self.Eg = float(input("Input for Eg (in eV): "))
                self.temp = float(input("Input for Temp (in K): "))
                self.Ni = float(np.sqrt(self.Nc * self.Nv) * np.exp(-self.Eg / (2 * Kb * self.temp)))
                self.result = self.Ni

            case 2:  # Solve for Nc
                self.solve_for = "Solve for Nc"
                if self.material == "Other":
                    self.Ni = float(input("Input for Ni: "))
                    self.Eg = float(input("Input for Eg (in eV): "))
                    self.temp = float(input("Input for Temp (in K): "))
                self.Nv = float(input("Input for Nv: "))
                self.Nc = float((self.Ni**2 / self.Nv) * np.exp(self.Eg / (Kb * self.temp)))
                self.result = self.Nc

            case 3:  # Solve for Nv
                self.solve_for = "Solve for Nv"
                if self.material == "Other":
                    self.Ni = float(input("Input for Ni: "))
                    self.Eg = float(input("Input for Eg (in eV): "))
                    self.temp = float(input("Input for Temp (in K): "))
                self.Nc = float(input("Input for Nc: "))
                self.Nv = float((self.Ni**2 / self.Nc) * np.exp(self.Eg / (Kb * self.temp)))
                self.result = self.Nv

            case 4:  # Solve for Eg
                self.solve_for = "Solve for Eg"
                self.Ni = float(input("Input for Ni: "))
                self.Nc = float(input("Input for Nc: "))
                self.Nv = float(input("Input for Nv: "))
                self.temp = float(input("Input for Temp (in K): "))
                self.Eg = float(Kb * self.temp * np.log((self.Nc * self.Nv) / (self.Ni**2)))
                self.result = self.Eg

            case 5:  # Solve for Temp
                self.solve_for = "Solve for Temp"
                self.Ni = float(input("Input for Ni: "))
                self.Nc = float(input("Input for Nc: "))
                self.Nv = float(input("Input for Nv: "))
                self.Eg = float(input("Input for Eg (in eV): "))
                self.temp = float(self.Eg / (Kb * np.log((self.Nc * self.Nv) / self.Ni**2)))
                self.result = self.temp

    def report(self):
        format_result: str = ""

        super().report()

        if self.option <= 3:
            format_result = f"{self.result:.3e} cm^(-3)"
        elif self.option == 4:
            format_result = f"{round(float(self.result), 3)} eV"
        else:
            format_result = f"{round(float(self.result), 3)} k"

        print(f"""Using {self.type}
            {self.solve_for} = {format_result}
            Values:
               Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
               Nc (Conduction band effective density of states): {self.Nc:.3e} cm^(-3)
               Nv (Valence band effective density of states): {self.Nv:.3e} cm^(-3)
               Eg (Bandgap energy): {round(float(self.Eg), 3)} eV
               T (Temperature): {round(float(self.temp), 3)} k
            """)

class major_minor_calculator(Calculator):
    def __init__(self) -> None:
        super().__init__()
        self.type = "nᵢ^2 = (n * p) and  P + Nd = n + Na"
        self.material_type = ""
        self.result: float | list[float]
        self.material: str = ""
        self.solve_for: str = ""
        self.option: int = 0
        self.Ni: float = 0.0
        self.Nd: float = 0.0
        self.Na: float = 0.0
        self.p: float = 0.0
        self.n: float = 0.0

    def info(self):
        super().info()
        print("""Ni (Intrinsic carrier concentration) as format 1.0e10 in unit cm^(-3)
        Nd (Donor doping concentration) as format 1.0e10 in unit cm^(-3)
        Na (Acceptor doping concentration) as format 1.0e10 in unit cm^(-3)
        n (Electron carrier concentration) as format 1.0e10 in unit cm^(-3)
        p (Hole carrier concentration) as format 1.0e10 in unit cm^(-3)
        While it accepts negative values those wouldnt be correct values""")

    def options(self) -> None:
        while True:
            option = input("""Solve for:
                1.- n with nᵢ^2 = (n * p)
                2.- p with nᵢ^2 = (n * p)
                3.- n and p with nᵢ^2 = (n * p) and  P + Nd = n + Na
                4.- ni with nᵢ^2 = (n * p)
                """).strip()
            if option in ("1", "2", "3", "4"):
                self.option = int(option)
                break
            print("invalid option")

    def database(self) -> None:
        if self.option == 4:
            return
        super().database()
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
                    self.material = "Other"
                    print("You will need to input Ni")
                    break

                case _:
                    print("invalid option\n")

    def calculate(self):
        super().calculate()

        match self.option:
            case 1:  #Solve for n with nᵢ^2 = (n * p)
                self.solve_for = "Solve for n with nᵢ^2 = (n * p)"
                if self.material == "Other":
                    self.Ni = float(input("Input for Ni: "))
                self.p = float(input("Input for p: "))
                if self.p == 0:
                    raise ZeroDivisionError("0 is an invalid input for this case")
                self.n = float(self.Ni**2 / self.p)
                self.result = self.n

            case 2:  # Solve for p
                self.solve_for = "Solve for p with nᵢ^2 = (n * p)"
                if self.material == "Other":
                    self.Ni = float(input("Input for Ni: "))
                self.n = float(input("Input for n: "))
                if self.n == 0:
                    raise ZeroDivisionError("0 is an invalid input for this case")
                self.p = float(self.Ni**2 / self.n)
                self.result = self.p

            case 3:  # Solve for n and p with nᵢ^2 = (n * p) and  p + Nd = n + Na
                self.solve_for = "Solve for n and p with nᵢ^2 = (n * p) and  p + Nd = n + Na"
                if self.material == "Other":
                    self.Ni = float(input("Input for Ni: "))
                self.Nd = float(input("Input for Nd: "))
                self.Na = float(input("Input for Na: "))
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


            case 4:  #Solve for ni with nᵢ^2 = (n * p)
                self.solve_for = "Solve for ni with nᵢ^2 = (n * p)"
                self.p = float(input("Input for p: "))
                self.n = float(input("Input for n: "))
                self.Ni = float(np.sqrt(self.p * self.n))
                self.result = self.Ni

    def report(self):
        format_result: str = ""

        super().report()

        if self.option == 3:
            print(f"Using {self.type}")
            print(f"{self.solve_for} = \n")
            self.result = self.n
            format_result = f"{self.result:.3e} cm^(-3) donors (n)"
            print(format_result)
            self.result = self.p
            format_result = f"{self.result:.3e} cm^(-3) aceptors (p)"
            print(format_result)
            print(f"""
                Material type: {self.material_type}
                Values:
                   Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
                   Na (Aceptors effective density of states): {self.Na:.3e} cm^(-3)
                   Nd (Donors effective density of states): {self.Nd:.3e} cm^(-3)
                   p (Aceptors): {self.p:.3e} cm^(-3)
                   n (Donors): {self.n:.3e} cm^(-3)""")
        else:
            format_result = f"{self.result:.3e} cm^(-3)"
            if self.p > self.n:
                self.material_type = "P-type"
            elif self.p < self.n:
                self.material_type = "N-type"
            else:
                self.material_type = "Intrinsic"
            print(f"""
                Using {self.type}
                {self.solve_for} = {format_result}
                Material type: {self.material_type}
                Values:
                   Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
                   p (Aceptors): {self.p:.3e} cm^(-3)
                   n (Donors): {self.n:.3e} cm^(-3)""")
