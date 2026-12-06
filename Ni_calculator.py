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

    def options(self) -> None:
        while True:
            print("Solve for:")
            print("1.- Ni")
            print("2.- Nc")
            print("3.- Nv")
            print("4.- Eg")
            print("5.- T\n")
            option = input().strip()
            if option in ("1", "2", "3", "4", "5"):
                self.option = int(option)
                break
            print("invalid option\n")

    def database(self) -> None:
        while True:
            print("select material only at 300k")
            print("1.- Silicon (Si): ni = 1.5e10, Eg = 1.12 eV")
            print("2.- Germanium (Ge): ni = 2.4e13, Eg = 0.66 eV")
            print("3.- Gallium arsenide (GaAs): ni = 2.1e6, Eg = 1.43 eV")
            print("4.- other")
            option = input().strip()
            if option in ("1", "2", "3"):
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
                    self.material = "Other"
                    print("You will need to input Ni, Eg, T")
                    break
                case _:
                    print("invalid option\n")

    def calculate(self, option: int) -> str:
        format_result: str = ""
        match option:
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

        if option > 3:
            format_result = f"{round(float(self.result), 3)}"
        else:
            format_result = f"{self.result:.3e}"
        return format_result
