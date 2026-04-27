class Kitob:
    def __init__(self, nomi):
        self.nomi = nomi

    def info(self):
        print(f"Nomi: {self.nomi}")


class Darslik(Kitob):
    def __init__(self, nomi, fan):
        super().__init__(nomi)
        self.fan = fan

    def info(self):
        super().info()
        print(f"Fan: {self.fan}")


d = Darslik("Algebra", "Matematika")
d.info()


class Avto:
    def __init__(self, nomi):
        self.nomi = nomi

    def yurish(self):
        print(f"Nomi: {self.nomi}")


class ElektroAvto(Avto):
    def __init__(self, nomi, quvvat):
        super().__init__(nomi)
        self.quvvat = quvvat

    def yurish(self):
        super().yurish()
        print(f"Quvvat: {self.quvvat}")


e = ElektroAvto("Tesla", "100kW")
e.yurish()
