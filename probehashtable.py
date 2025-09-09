class ProbeHashTable(): # Linear probing
    def __init__(self, cap, a=2654435761, b=1205, m=1000003):
        self.__data = cap * [None] 
        self.__cap = cap
        self.__size = 0
        self.__mod = m
        self.__scale = a
        self.__shift = b
        self.__number_col = 0
        self.__DELETED = object()  

    def _hash_key(self, key):  
        return id(key)

    def _hash_function(self, key):
        return (self._hash_key(key) * self.__scale + self.__shift) % self.__mod % self.__cap

    def __len__(self):
        return self.__size

    def __setitem__(self, key, value):
        self._bucket_setitem(self._hash_function(key), key, value)

    def __getitem__(self, key):
        return self._bucket_getitem(self._hash_function(key), key)

    def __delitem__(self, key):
        self._bucket_delitem(self._hash_function(key), key)

    def _bucket_setitem(self, j, key, value):
        first_deleted = None
        for i in range(self.__cap):
            idx = (j + i) % self.__cap
            item = self.__data[idx]
            if item is None:
                if first_deleted is not None:
                    self.__data[first_deleted] = (key, value)
                else:
                    self.__data[idx] = (key, value)
                self.__size += 1
                return
            elif item is self.__DELETED:
                if first_deleted is None:
                    first_deleted = idx
            elif item[0] == key:
                self.__data[idx] = (key, value)
                return
            else:
                self.__number_col += 1 
        print("Key not found")

    def _bucket_getitem(self, j, key):
        for i in range(self.__cap):
            idx = (j + i) % self.__cap
            item = self.__data[idx]
            if item is None:
                break
            elif item is not self.__DELETED and item[0] == key:
                return item[1]
        print("Key not found")

    def _bucket_delitem(self, j, key):
        for i in range(self.__cap):
            idx = (j + i) % self.__cap
            item = self.__data[idx]
            if item is None:
                break
            elif item is not self.__DELETED and item[0] == key:
                self.__data[idx] = self.__DELETED
                self.__size -= 1
                return
        print("Key not found")

    def get_number_collision(self):
        return self.__number_col
    
my_map = ProbeHashTable(10000)
my_map[1] = 2
my_map[1] = 3
del my_map[1]
print(my_map[1])
