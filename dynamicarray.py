import ctypes

class DynamicArray():
    def __init__(self):
        self._size = 0
        self._capacity = 1
        self._A = self._make_array(self._capacity)
        
    def __len__(self):
        return self._size
    
    def __getitem__(self, index):
        if 0 <= index and index < self._size:
            return self._A[index]
        else:
            raise IndexError('invalid index')
        
    def _resize(self, capacity):
        B = self._make_array(capacity)
        for i in range(self._size): 
            B[i] = self._A[i]
        self._capacity = capacity
        return B
        
        
    def append(self, element):
        if self._size == self._capacity:
            self._A = self._resize(2 * self._capacity)
    
        self._A[self._size] = element
        self._size += 1
    
    def _make_array(self, capacity):
        return (capacity * ctypes.py_object)()
