class Calculator:
    def __init__(self) -> None:
        self.type = "calculator"
        self.solve_for: str = ""
        self.option: int = 0
        self.result: float = 0.0
        self.var_change: bool = False
        self.redo_var: str = ""

    def run(self):
        while True:
            self._process()
            self._redo()
            if self.redo_var == "1":
                self.var_change = False
            elif self.redo_var == "2":
                self.var_change = True
            else:
                break

    def _info(self):
        print("""
        #######################################
        Calculator takes:""")

    def _process(self):
        if not self.var_change:
            self._inputs()
        self._chk_for_var()
        self._calculate()
        self._report()

    def _database(self):
        print("""
        #######################################
        Stored materials:""")

    def _inputs(self):
        x = input("""
            Input "y" if you want to use any of the stored materials/data
            input anything else if no: """).strip().lower()
        if x == "y":
            self._database()

    def _chk_for_var(self):
        pass

    def _calculate(self):
        pass

    def _report(self):
        print("""
        #######################################
        Report of results:""")

    def _redo(self):
        self.redo_var = input("""
            Input:
                1.- to use again the calculator
                2.- to change only 1 variable and calculate again
                Enter or anything else to close the calculator
                """).strip()
