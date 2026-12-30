from calculators import Ni_temp_dependant, major_minor_calculator, fermi_level_calculator


def chk_for_yn_answer() -> bool:
    y_n = input("""
        Is this the calculator you need?
        Input y to start calculator: """).strip().lower()
    return y_n == "y"


def chk_for_exit() -> int:
    chk = input("""
        #######################################
        Input anything to select a calculator
        Input x to exit program: """).strip().lower()
    return 0 if chk == "x" else 1


def select():
    print("""
        Select a calculator:
        1.- Majority and minority calculator (nᵢ^2 = (n * p) and P + Nd = n + Na)
        2.- Ni_temp_dependant (nᵢ = √(Nc·Nv) · exp(-Eg / (2·kB·T)))
        3.- Fermi level calculator (Ei = (Eg / 2) 2 + (Kb * T / 2) * ln(Nv / Nc),
        		EF = Ei + (Kb * T) * ln((n or p) / Ni)
            EF = (Ev or EC) +- (Kb * T) * ln((Nv for Ev or Nc for Ec) / (p for Ev and n for Ec))) 
        0.- Exit
        """)
    option = input("Input as number: ").strip()
    match option:
        case "1":
            calc = major_minor_calculator()
        case "2":
            calc = Ni_temp_dependant()
        case"3":
        		calc = fermi_level_calculator()
        case "0":
            return 0
        case _:
            print("Invalid option\n")
            return 1

    calc._info()
    if not chk_for_yn_answer():
        return 1

    while True:
        calc._process()
        calc._redo()
        if calc.redo_var == "1":
            calc.var_change = False
        elif calc.redo_var == "2":
            calc.var_change = True
        else:
            break


def main():
    while True:
        status = select()
        if status == 0:
            break
        code = chk_for_exit()
        if code == 0:
            break
    print("Thanks for using the calculator :D")


if __name__ == "__main__":
    main()
