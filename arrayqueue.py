class ArrayQueue():
    DEFAULT_CAPACITY = 10
    def __init__(self):
        self.__data = [None] * ArrayQueue.DEFAULT_CAPACITY
        self.__left = 0
        self.__size = 0
    
    def __len__(self):
        return self.__size
    
    def is_empty(self):
        return self.__size == 0
    
    def enqueue(self, value):
        if len(self) == len(self.__data):
            self._resize(len(self.__data) * 2)
        self.__data[(self.__left + self.__size) % len(self.__data)] = value # (self.__left + self.__size) % len(self.__data) can replace with self.__right
        self.__size += 1
        
    def dequeue(self):
        if self.is_empty():
            raise IndexError('Queue is empty')
        else:
            first = self.__data[self.__left]
            self.__data[self.__left] = None
            self.__left += 1
            self.__size -= 1
            return first
    
    def first(self):
        if self.is_empty():
            raise IndexError('Queue is empty')
        else:
            return self.__data[self.__left]
        
    def _resize(self, capacity):
        pre_data = self.__data
        self.__data = [None] * capacity
        pos = self.__left
        for i in range(len(pre_data)):
            self.__data[i] = pre_data[pos]
            pos = (pos + 1) % len(pre_data)
        self.__left = 0
    

oQueue = ArrayQueue()
oQueue.enqueue(1)
oQueue.enqueue(2)
oQueue.enqueue(3)
oQueue.enqueue(4)
oQueue.enqueue(5)
oQueue.enqueue(6)
print(len(oQueue))
print(oQueue.dequeue())
print(oQueue.dequeue())
print(oQueue.dequeue())
print(oQueue.dequeue())
print(oQueue.dequeue())
oQueue.enqueue('a')
oQueue.enqueue('b')
print(oQueue.dequeue())
print(oQueue.dequeue())
print(oQueue.first())