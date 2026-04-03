class Rack:

    def __init__(self):
        self.slots = [False] * 60

    def add(self, ball):
        self.slots[ball] = True

    @property
    def balls(self):
        result = []
        for i in range(60):
            if self.slots[i]:
                result.append(i)

        return result
