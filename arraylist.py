# arquivo: arraylist.py

class ArrayList:
    def __init__(self):
        self.MEMORY_SPACE = 10
        self.lastPosition = 0
        self.array = [None] * self.MEMORY_SPACE

    def get(self, position: int):
        if position < 0 or position > (self.size() - 1):
            raise IndexError("Index out of bounds exception")
        return self.array[position]

    def updateRemoveArray(self, start: int, end: int):
        for index in range(start, end):
            self.array[index] = self.array[index + 1]
        self.lastPosition -= 1

    def updateInsertArray(self, start: int, end: int):
        for index in range(start, end, -1):
            self.array[index] = self.array[index - 1]
        self.lastPosition += 1

    def removeAll(self):
        self.lastPosition = 0

    def add(self, value):
        if self.lastPosition == self.capacity():
            self.resizeMemory()
        self.array[self.lastPosition] = value
        self.lastPosition += 1

    def insertAt(self, value, position: int):
        if position < 0 or position > self.lastPosition:
            raise IndexError("Index out of bounds exception")

        if self.lastPosition == self.capacity():
            self.resizeMemory()

        self.updateInsertArray(self.lastPosition, position)
        self.array[position] = value

    def removeAt(self, position: int):
        if position < 0 or position > (self.size() - 1):
            raise IndexError("Index out of bounds exception")

        copy = self.array[position]
        self.updateRemoveArray(position, self.size() - 1)
        return copy

    def remove(self):
        if self.lastPosition == 0:
            raise IndexError("Lista vazia")

        last = self.array[self.lastPosition - 1]
        self.lastPosition -= 1
        return last

    def capacity(self):
        return len(self.array)

    def size(self):
        return self.lastPosition

    def resizeMemory(self):
        print("Lista expandida (mais espaço disponível)")

        newArray = [None] * (self.capacity() * 2)

        for position in range(self.capacity()):
            newArray[position] = self.array[position]

        self.array = newArray

    def is_empty(self):
        return self.lastPosition == 0

    def __iter__(self):
        for i in range(self.lastPosition):
            yield self.array[i]