class PriorityQueue:
    def __init__(self):
        self.__heap = []

    def push(self, priority, item):
        self.__heap.append((priority, item))
        self._heapify_up(len(self.__heap) - 1)

    def pop(self):
        if not self.__heap:
            return None
        top = self.__heap[0]
        last = self.__heap.pop()
        if self.__heap:
            self.__heap[0] = last
            self._heapify_down(0)
        return top

    def top(self):
        return self.__heap[0] if self.__heap else None

    def is_empty(self):
        return len(self.__heap) == 0

    def _heapify_up(self, index):
        while index > 0:
            parent = (index - 1) // 2
            if self.__heap[index][0] < self.__heap[parent][0]:
                self.__heap[index], self.__heap[parent] = self.__heap[parent], self.__heap[index]
                index = parent
            else:
                break

    def _heapify_down(self, index):
        n = len(self.__heap)
        while True:
            smallest = index
            left = 2 * index + 1
            right = 2 * index + 2
            if left < n and self.__heap[left][0] < self.__heap[smallest][0]:
                smallest = left
            if right < n and self.__heap[right][0] < self.__heap[smallest][0]:
                smallest = right
            if smallest != index:
                self.__heap[index], self.__heap[smallest] = self.__heap[smallest], self.__heap[index]
                index = smallest
            else:
                break