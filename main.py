from calculator import Calculator
from Ni_calculator import Ni_temp_dependant, major_minor_calculator


#Checks for the loop:
def chk_for_yn_answer():
    chk = True
    while True:
        print("Is this the calculator you need?")
        y_n = input("Input y to start calculator: ").lower()
        if y_n == "y":
            break
        else:
            chk = False
            break
    return chk

def chk_for_exit():
    exit = 1
    chk = input("""
        #######################################
        Input anything to select an calculator
        input x to exit program
        """)
    if chk == "x":
        exit = 0
    return exit

#Calculator selector
def select():
    calc = Calculator()

    print(""""
        select an calculator:
        1.- Majority and minority calculator (nᵢ^2 = (n * p) and  P + Nd = n + Na)
        2.- Ni_temp_dependant (nᵢ = √(Nc·Nv) · exp(-Eg / (2·kB·T)))
        0.- Exit
        """)
    option = input("input as number: ")
    match option:
        case "1":
            calc = major_minor_calculator()

        case "2":
            calc = Ni_temp_dependant()

        case "0":
            return 0

        case _:
            print("invalid option\n")

    calc.info()
    chk = chk_for_yn_answer()
    if chk == False:
        return 0
    calc.options()
    calc.database()
    calc.calculate()
    calc.report()

#main loop
def main():
    while True:
        select()
        code = chk_for_exit()
        if code == 0:
            break
    print("thanks or using the calculator :D")

main()
