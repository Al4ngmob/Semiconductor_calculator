
class Calculator:
    def database(self):
        raise NotImplementedError("child should overwrite")

    def options(self):
        raise NotImplementedError("child should overwrite")

    def inputs(self):
        raise NotImplementedError("child should overwrite")

    def calculate(self, option: int):
        raise NotImplementedError("child should overwrite")
