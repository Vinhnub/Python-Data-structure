class Node():
    def __init__(self, data, element, parentNode=None, leftNode=None, rightNode=None):
        self.__data = data
        self.__element = element
        self.__left = leftNode
        self.__right = rightNode
        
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
    
class BinarySearchTree():
    def __init__(self):
        self.__root = None
    
    def search(self, oNode, element):
        if oNode == None: return None
        if element == oNode.get_element():
            return oNode
        if element < oNode.get_element() and oNode.get_left() != None:
            return self.search(oNode.get_left(), element)
        elif oNode.get_element() < element and oNode.get_right() != None:
            return self.search(oNode.get_right(), element)
        return oNode
    
    def search_element(self, element):
        res = self.search(self.__root, element)
        if res is None:
            return None
        return res.get_data()
            
    def insert(self, oNode, data, element):
        if oNode == None:
            return Node(data, element)
        if oNode.get_element() > element:
            oNode.set_left(self.insert(oNode.get_left(), data, element))
        elif oNode.get_element() < element:
            oNode.set_right(self.insert(oNode.get_right(), data, element))
        elif element == oNode.get_element():
            oNode.set_data(data)
            return oNode
            
        return oNode
            
    def insert_element(self, data, element):
        self.__root = self.insert(self.__root, data, element)
        
    def _node_to_replace(self, oNode):
        while oNode.get_left() != None:
            oNode = oNode.get_left()
        return oNode
                
    def remove_element(self, element):
        self.__root = self.remove(self.__root, element)
        
    def remove(self, oNode, element):
        if oNode == None:
            return None
        if oNode.get_element() > element:
            oNode.set_left(self.remove(oNode.get_left(), element))
        elif oNode.get_element() < element:
            oNode.set_right(self.remove(oNode.get_right(), element))
        else:
            if oNode.get_left() == None:
                return oNode.get_right()
            elif oNode.get_right() == None:
                return oNode.get_left()
            min_node = self._node_to_replace(oNode.get_right())
            oNode.set_element(min_node.get_element())
            oNode.set_right(self.remove(oNode.get_right(), min_node.get_element()))
            
        return oNode
        
    def in_order_traversal(self):
        if self.__root == None:
            print("Tree is empty")
            return
        self.in_order(self.__root)
        
    def in_order(self, oNode):
        if oNode.get_left(): self.in_order(oNode.get_left())
        print(oNode.get_element())
        if oNode.get_right(): self.in_order(oNode.get_right())

    def __str__(self):
        return str(self.__root)

T = BinarySearchTree()
my_list = [3, 4, 2, 1]
T.search_element(0)
T.in_order_traversal()
print(T)

        
        
        