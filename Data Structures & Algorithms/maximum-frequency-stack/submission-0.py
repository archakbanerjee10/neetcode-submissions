class FreqStack:

    def __init__(self):
        self.stack = []
        self.dictionary = {}

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.dictionary[val] = self.dictionary.get(val, 0) + 1

    def pop(self) -> int:
        if not self.stack:
            return 
        max_freq = max(self.dictionary.values())
        for i in range(len(self.stack) - 1, -1, -1):
            val = self.stack[i]
            if self.dictionary[val] == max_freq:
                del self.stack[i]
                self.dictionary[val] -= 1
                if self.dictionary[val] == 0:
                    del self.dictionary[val]
                return val