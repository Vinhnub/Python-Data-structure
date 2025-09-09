
import csv
import time

class Node():
    def __init__(self, data, element, parentNode=None, leftNode=None, rightNode=None):
        self.__data = data
        self.__element = element
        self.__left = leftNode
        self.__right = rightNode
        self.__height = 1
        self.__balance_factor = 0
        
    def _update_balance_factor(self):
        self.__balance_factor = self.get_height_of(self.__left) - self.get_height_of(self.__right)
    
    def update_height(self):
        self.__height = 1 + max(self.get_height_of(self.__left), self.get_height_of(self.__right))
        
    def get_balance_factor(self):
        self._update_balance_factor()
        return self.__balance_factor
        
    def get_height_of(self, oNode):
        if oNode == None:
            return 0
        return oNode.get_height()
        
    def get_height(self):
        return self.__height
    
    def set_height(self, newHeight):
        self.__height = newHeight
        
    def get_data(self):
        return self.__data
    
    def set_data(self, newdata):
        self.__data = newdata
        
    def get_element(self):
        return self.__element
    
    def set_element(self, newElement):
        self.__element = newElement
        
    def get_right(self):
        return self.__right
    
    def set_right(self, newRight):
        self.__right = newRight
        
    def get_left(self):
        return self.__left
    
    def set_left(self, newLeft):
        self.__left = newLeft
        
    def __str__(self):
        return "(" + str(self.__left) + "-" + str(self.__element) + "-" + str(self.__right) + ")"
        
class AvlTree():
    def __init__(self):
        self.__root = None
    
    def _node_to_replace(self, oNode):
        while oNode.get_left() != None:
            oNode = oNode.get_left()
        return oNode
    
    def left_ronate(self, oNode):
        new_node = oNode.get_right()
        oNode.set_right(new_node.get_left())
        new_node.set_left(oNode)
        
        oNode.update_height()
        new_node.update_height()
        
        return new_node
    
    def right_ronate(self, oNode):
        new_node = oNode.get_left()
        oNode.set_left(new_node.get_right())
        new_node.set_right(oNode)
        
        oNode.update_height()
        new_node.update_height()
        
        return new_node
    
    def replace(self, oNode, element, new_data):
        if oNode.get_element() == element:
            oNode.set_data(new_data)
        else:
            if oNode.get_element() > element:
                self.replace(oNode.get_left(), element, new_data)
            else:
                self.replace(oNode.get_right(), element, new_data)

    def replace_element(self, element, new_data):
        self.replace(self.__root, element, new_data)
    
    def insert_element(self, data, element):
        self.__root = self.insert(self.__root, data, element)
            
    def search(self, oNode, element):
        if oNode is None: return None
        if oNode.get_element() == element:
            return oNode
        if oNode.get_element() > element:
            return self.search(oNode.get_left(), element)
        else:
            return self.search(oNode.get_right(), element)
    
    def search_element(self, element):
        res = self.search(self.__root, element)
        if res is not None:
            return res.get_data()
        else: 
            return None
        
    def insert(self, oNode, data, element):
        if oNode == None:
            return Node(data, element)
        if element < oNode.get_element():
            oNode.set_left(self.insert(oNode.get_left(), data, element))
        elif element > oNode.get_element():
            oNode.set_right(self.insert(oNode.get_right(), data, element))
            
        oNode.update_height()
        balance_factor = oNode.get_balance_factor()
        if balance_factor < -1 or balance_factor > 1:
            # right-right
            if balance_factor < -1 and oNode.get_right().get_element() < element:
                return self.left_ronate(oNode)
            # left-left
            if balance_factor > 1 and oNode.get_left().get_element() > element:
                return self.right_ronate(oNode)
            # right-left
            if balance_factor < -1 and oNode.get_right().get_element() > element:
                oNode.set_right(self.right_ronate(oNode.get_right()))
                return self.left_ronate(oNode)
            # left-right
            if balance_factor > 1 and oNode.get_left().get_element() < element:
                oNode.set_left(self.left_ronate(oNode.get_left()))
                return self.right_ronate(oNode)
            
        return oNode
    
    def remove_element(self, element):
        self.__root = self.remove(self.__root, element)
    
    def remove(self, oNode, element):
        if oNode == None:
            return oNode
        if oNode.get_element() < element:
            oNode.set_right(self.remove(oNode.get_right(), element))
        elif oNode.get_element() > element:
            oNode.set_left(self.remove(oNode.get_left(), element))
        else:
            if oNode.get_left() == None:
                return oNode.get_right()
            elif oNode.get_right() == None:
                return oNode.get_left()
            min_node = self._node_to_replace(oNode.get_right())
            oNode.set_element(min_node.get_element())
            oNode.set_right(self.remove(oNode.get_right(), min_node.get_element()))
            
        oNode.update_height()
        balance_factor = oNode.get_balance_factor()
        if balance_factor < -1 or balance_factor > 1:        
            # right - right
            if balance_factor < -1 and oNode.get_right().get_balance_factor() <= 0:
                return self.left_ronate(oNode)
            # left - left
            if balance_factor > 1 and oNode.get_left().get_balance_factor() >= 0:
                return self.right_ronate(oNode)
            # right - left
            if balance_factor < -1 and oNode.get_right().get_balance_factor() >= 0:
                oNode.set_right(self.right_ronate(oNode.get_right()))
                return self.left_ronate(oNode)
            # left - right
            if balance_factor > 1 and oNode.get_left().get_balance_factor() <= 0:
                oNode.set_left(self.left_ronate(oNode.get_left()))
                return self.right_ronate(oNode)
        
        return oNode
    
    def get_root(self):
        return self.__root
                
    def in_order_traversal(self):
        self.in_order(self.__root)
        
    def in_order(self, oNode):
        if oNode.get_left(): self.in_order(oNode.get_left())
        print(oNode.get_element())
        if oNode.get_right(): self.in_order(oNode.get_right())
    
    def __str__(self):
        return str(self.__root)

class ChainHashTable(): # use avlt tree as bucket
    def __init__(self, cap, a=2654435761, b=1205, m=1000003):
        self.__data = cap*[None]
        self.__cap = cap
        self.__size = 0
        self.__mod = m
        self.__scale = a
        self.__number_col = 0 # number of collisions
        self.__shift = b
    
    def _hash_key(self, key): # hash with object's address
        return id(key)

    def _hash_function(self, key):
        return (self._hash_key(key)*self.__scale + self.__shift) % self.__mod % self.__cap # f(x) = (ax + b) % m
    
    def __len__(self):
        return self.__size
    
    def __setitem__(self, key, value):
        key_hashed = self._hash_function(key)
        self._bucket_setitem(key_hashed, key, value)
        
    def __getitem__(self, key):
        key_hashed = self._hash_function(key)
        return self._bucket_getitem(key_hashed, key)
        
    def __delitem__(self, key):
        key_hashed = self._hash_function(key)
        self._bucket_delitem(key_hashed, key)
        
    def _bucket_setitem(self, j, key, value):
        if self.__data[j] == None:
            self.__data[j] = AvlTree()
            self.__data[j].insert_element(value, key)
            self.__size += 1
        else:
            key_searched = self.__data[j].search_element(key)
            if key_searched is not None:
                self.__data[j].replace_element(key, value)
            else:                
                self.__data[j].insert_element(value, key)
                self.__number_col += 1
            
    def _bucket_getitem(self, j, key):
        bucket = self.__data[j]
        value = bucket.search_element(key)
        return value
    
    def _bucket_delitem(self, j, key):
        bucket = self.__data[j]
        bucket.remove_element(key)
        if bucket.get_root() == None:
            self.__data[j] = None
            self.__size -= 1

    def get_number_collision(self):
        return self.__number_col
    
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

        raise Exception("HashTable is full")

    def _bucket_getitem(self, j, key):
        for i in range(self.__cap):
            idx = (j + i) % self.__cap
            item = self.__data[idx]
            if item is None:
                break
            elif item is not self.__DELETED and item[0] == key:
                return item[1]
        raise KeyError("Key not found")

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
        raise KeyError("Key not found")

    def get_number_collision(self):
        return self.__number_col

data = []
num_skip = 1
with open("databooks.csv", "r", encoding="utf-8") as file:
    reader_csv = csv.reader(file)
    for line in reader_csv:
        if num_skip > 0:
            num_skip -= 1
            continue
        data.append(line)

my_map1 = ChainHashTable(1000000)
start = time.time()
for line in data:
    my_map1[line[0]] = line
print("Time build ChainHashTable:", time.time() - start)
print("Number collision:", my_map1.get_number_collision())
start = time.time()
for line in data:
    val = my_map1[line[0]]
print("Avg Searching time:", time.time()-start)
# ChainHashTable
# Cap = 500000
# Time build ChainHashTable: 0.6227090358734131
# Number collision: 56410
# Avg searching time (all item):  0.1535956859588623
# Cap = 1000000
# Time build ChainHashTable:  0.6276748180389404
# Number collision: 26391
# Avg Searching time (all item):  0.15157413482666016
my_map2 = ProbeHashTable(1000000)
start = time.time()
for line in data:
    my_map2[line[0]] = line
print("Time build ChainHashTable:", time.time() - start)
print("Number collision:", my_map2.get_number_collision())
start = time.time()
for line in data:
    val = my_map2[line[0]]
print("Avg Searching time:", time.time()-start)
# ProbeHashTable
# Cap = 500000
# Time build ChainHashTable: 0.4782545566558838
# Number collision: 140640
# Avg searching time:  0.19779706001281738
# Cap = 1000000
# Time build ChainHashTable: 0.409984827041626
# Number collision: 38081
# Avg Searching time:  0.2094717025756836
    
        
    
    
    