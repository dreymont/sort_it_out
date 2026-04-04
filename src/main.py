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


class CharSorter:

    def __init__(self):
        self.slots = [0] * 26

    def add(self, letter):
        index = ord(letter) - ord('a')
        self.slots[index] += 1

    def add_text(self, text):
        for char in text:
            if char.isalpha():
                self.add(char.lower())

    @property
    def letters(self):
        result = ''
        for i in range(26):
            result += chr(i + ord('a')) * self.slots[i]
        return result
