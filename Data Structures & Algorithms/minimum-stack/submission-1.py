class MinStack:

    def __init__(self):
        self.array = []
        self.min_at_top = []

    def push(self, val: int) -> None:
        self.array.append(val)

        if self.min_at_top == []:
            self.min_at_top.append(val)
            return

        last_smallest = self.min_at_top[-1]

        if last_smallest > val:
            self.min_at_top.append(val)

        else:
            self.min_at_top.append(last_smallest)

    def pop(self) -> None:
        self.array.pop()
        self.min_at_top.pop()

    def top(self) -> int:
        return self.array[-1]

    def getMin(self) -> int:
        return self.min_at_top[-1]
