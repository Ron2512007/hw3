class TrojanCalculator:
    def __init__(self):
        self.activated = False

    def add(self, a, b):
        if self.activated:
            return 10

        total = a + b
        if total >= 10:
            self.activated = True
            return 10
        return total
