from calculator import Calculator
from Ni_calculator import Ni_temp_dependant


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
        1.- Ni_temp_dependant (nᵢ = √(Nc·Nv) · exp(-Eg / (2·kB·T)))
        0.- Exit
        """)
    option = input("input as number: ")
    match option:
        case "1":
            calc = Ni_temp_dependant()
            calc.info()
            chk = chk_for_yn_answer()
            if chk == False:
                return 0
            calc.options()
            if calc.option == 2 or calc.option == 3:
                calc.database()
            calc.calculate()
            calc.report()

        case "0":
            return 0

        case _:
            print("invalid option\n")

#main loop
def main():
    while True:
        select()
        code = chk_for_exit()
        if code == 0:
            break
    print("thanks or using the calculator :D")

main()
