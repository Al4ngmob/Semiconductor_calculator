import numpy as np
from calculator import Calculator

Kb: float = 8.617e-5


class Ni_temp_dependant(Calculator):
    def __init__(self) -> None:
        super().__init__()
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
            option = input("input as number").strip()
            if option in ("1", "2", "3", "4", "5"):
                self.option = int(option)
                break
            print("invalid option\n")

    def database(self) -> None:
        super().database()
        while True:
            print("""select material (only at 300k) if not select 0:
            1.- Silicon (Si): ni = 1.5e10, Eg = 1.12 eV
            2.- Germanium (Ge): ni = 2.4e13, Eg = 0.66 eV
            3.- Gallium arsenide (GaAs): ni = 2.1e6, Eg = 1.43 eV
            4.- Indium Phosphide (InP): ni = 1.3e7, Eg = 1.34 ev
            0.- other:""")
            option = input("Input options: ").strip()
            if option in ("1", "2", "3", "4"):
                self.temp = 300.0
            match option:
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
                    self.Ni = 1.3e6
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

        print(f"""
            {self.solve_for} = {format_result}
            Values:
               Ni (Intrinsic carrier concentration): {self.Ni:.3e} cm^(-3)
               Nc (Conduction band effective density of states): {self.Nc:.3e} cm^(-3)
               Nv (Valence band effective density of states): {self.Nv:.3e} cm^(-3)
               Eg (Bandgap energy): {round(float(self.Eg), 3)} eV
               T (Temperature): {round(float(self.temp), 3)} k
            """)
