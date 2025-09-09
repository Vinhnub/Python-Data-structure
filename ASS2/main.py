import csv
# question 1
class Typhoon():
    def __init__(self, name, country):
        self.__name = name
        self.__country = country

    def get_name(self):
        return self.__name
    
    def get_country(self):
        return self.__country

    def set_name(self, new_name):
        self.__name = new_name

    def set_country(self, new_country):
        self.__country = new_country
    
    def __str__(self):
        return "Typhoon's Name: " + str(self.__name) + ", Country: " + str(self.__country)
    
class Node_1():
    def __init__(self, element, next_n=None):
        self.__element = element
        self.__next_n = next_n
        
    def set_next_n(self, oNode):
        self.__next_n = oNode
        
    def get_element(self):
        return self.__element
    
    def get_next_n(self):
        return self.__next_n
    
class TyphoonLinkedList():
    def __init__(self):
        self.__header = None
        self.__size = 0

    def push(self, o_typhoon):
        new_node = Node_1(o_typhoon, self.__header)
        self.__header = new_node
        self.__size += 1

    def pop(self):
        res_node = self.__header
        self.__header = self.__header.get_next_n()
        self.__size -= 1
        return res_node.get_element()
    
    def travel(self):
        pointer = self.__header
        while pointer != None:
            yield pointer.get_element()
            pointer = pointer.get_next_n()

    def __len__(self):
        return self.__size
    
def load_typhoon_data(filename):
    o_typhoonLL = TyphoonLinkedList()
    with open(filename, "r") as file:
        next(file)
        all_data = csv.reader(file)
        for line in all_data:
            for i in range(1, 6):
                new_typhoon = Typhoon(line[i], line[0])
                o_typhoonLL.push(new_typhoon)

    return o_typhoonLL

# comment
# question 1
# advantage: can insert and delete with O(1)
# disavantage: searching with O(n), spending more memory to store next pointer in each node
# question 2

class Node_2():
    def __init__(self, data, element, leftNode=None, rightNode=None):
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
        return str(self.__element)
    
class TyphoonBST():
    def __init__(self):
        self.__root = None
    
    def search(self, oNode, element):
        if oNode == None: return None
        if element == oNode.get_element():
            return oNode
        if element < oNode.get_element():
            return self.search(oNode.get_left(), element)
        elif oNode.get_element() < element:
            return self.search(oNode.get_right(), element)
        return oNode
    
    def search_element(self, element):
        res = self.search(self.__root, element)
        if res == None: return None
        return self.search(self.__root, element).get_data()
            
    def insert(self, oNode, element, data):
        if oNode == None:
            return Node_2(data, element)
        if oNode.get_element() > element:
            oNode.set_left(self.insert(oNode.get_left(), element, data))
        elif oNode.get_element() < element:
            oNode.set_right(self.insert(oNode.get_right(), element, data))
            
        return oNode
            
    def insert_element(self, element, data):
        self.__root = self.insert(self.__root, element, data)
        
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

    def __str__(self):
        return str(self.__root)
    
    def preorder_traversal(self):
        self.preorder(self.__root)
    
    def preorder(self, node):
        print(node.get_data())
        if node.get_left() != None: self.preorder(node.get_left())
        if node.get_right() != None: self.preorder(node.get_right())

# question 3
class Node():
    def __init__(self, data, element, leftNode=None, rightNode=None):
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
        return str(self.__element)
        
class AvlTree():
    def __init__(self):
        self.__root = None
    
    def _node_to_replace(self, oNode):
        while oNode.get_left() != None:
            oNode = oNode.get_left()
        return oNode
    
    def left_rotate(self, oNode):
        new_node = oNode.get_right()
        oNode.set_right(new_node.get_left())
        new_node.set_left(oNode)
        
        oNode.update_height()
        new_node.update_height()
        
        return new_node
    
    def right_rotate(self, oNode):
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

    def insert_element(self, element, data):
        self.__root = self.insert(self.__root, element, data)

    def insert(self, oNode, element, data):
        if oNode == None:
            return Node(data, element)
        if element < oNode.get_element():
            oNode.set_left(self.insert(oNode.get_left(), element, data))
        elif element > oNode.get_element():
            oNode.set_right(self.insert(oNode.get_right(), element, data))
            
        oNode.update_height()
        balance_factor = oNode.get_balance_factor()
        if balance_factor < -1 or balance_factor > 1:
            # right-right
            if balance_factor < -1 and oNode.get_right().get_element() < element:
                return self.left_rotate(oNode)
            # left-left
            if balance_factor > 1 and oNode.get_left().get_element() > element:
                return self.right_rotate(oNode)
            # right-left
            if balance_factor < -1 and oNode.get_right().get_element() > element:
                oNode.set_right(self.right_rotate(oNode.get_right()))
                return self.left_rotate(oNode)
            # left-right
            if balance_factor > 1 and oNode.get_left().get_element() < element:
                oNode.set_left(self.left_rotate(oNode.get_left()))
                return self.right_rotate(oNode)
            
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
                return self.left_rotate(oNode)
            # left - left
            if balance_factor > 1 and oNode.get_left().get_balance_factor() >= 0:
                return self.right_rotate(oNode)
            # right - left
            if balance_factor < -1 and oNode.get_right().get_balance_factor() >= 0:
                oNode.set_right(self.right_rotate(oNode.get_right()))
                return self.left_rotate(oNode)
            # left - right
            if balance_factor > 1 and oNode.get_left().get_balance_factor() <= 0:
                oNode.set_left(self.left_rotate(oNode.get_left()))
                return self.right_rotate(oNode)
        
        return oNode
    
    def get_root(self):
        return self.__root
                
    def preorder_traversal(self):
        self.preorder(self.__root)
        
    def preorder(self, oNode):
        print(oNode.get_data())
        if oNode.get_left(): self.preorder(oNode.get_left())
        if oNode.get_right(): self.preorder(oNode.get_right())
    
    def __str__(self):
        return str(self.__root)
    
# question 3:
# advantage: can search with O(logn) with all case compare to BST search with O(n) in worst case because BST can lost balance which cause worst case.
# disadvantage: AVL spend more time to build tree than BST because AVL take more time to rebalance tree after insert or delete.

# question 4
def main():
    o_typhoonLL = load_typhoon_data("typhoon_data.csv")
    o_BST = TyphoonBST()
    o_AVL = AvlTree()
    for typhoon in o_typhoonLL.travel():
        o_BST.insert_element(typhoon.get_name(), typhoon)
        o_AVL.insert_element(typhoon.get_name(), typhoon)
    print("BST PREORDER:")
    o_BST.preorder_traversal()
    print("===================================")
    print("AVL PREORDER:")
    o_AVL.preorder_traversal()
    print("=================================== Searching")
    list_typhoon_names = ["Sepat", "Maliksi", "Maysak", "Talim", "Songda", "Sanvu", "Prapiroon", "Yinxing", "Bolaven", "Nari", "A"]
    for typhoon_name in list_typhoon_names:
        res = o_AVL.search_element(typhoon_name)
        if res == None:
            print("Can't found typhoon")
        else:
            print(o_AVL.search_element(typhoon_name))
main()

