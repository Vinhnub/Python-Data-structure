class Node():
    def __init__(self, element, pre_n=None, next_n=None):
        self.__element = element
        self.__pre_n = pre_n
        self.__next_n = next_n
        
    def set_next_n(self, oNode):
        self.__next_n = oNode
        
    def set_pre_n(self, oNode):
        self.__pre_n = oNode
        
    def get_element(self):
        return self.__element
    
    def get_next_n(self):
        return self.__next_n
    
    def get_pre_n(self):
        return self.__pre_n
    
#     def __str__(self):
#         return str(self.__pre_n) + str(self.__element) + str(self.__next_n)
        
class LinkedList():
    def __init__(self):
        self.__tail = None
        self.__header = None
        self.__size = 0
        
    def push_front(self, element):
        if self.__size == 0:
            new_node = Node(element)
            self.__header = new_node
            self.__tail = new_node
        else:
            new_header = Node(element, next_n=self.__header)
            self.__header.set_pre_n(new_header)
            self.__header = new_header
        self.__size += 1
        return self.__header
        
    def pop_front(self):
        if self.__header.get_next_n() != None:
            self.__header = self.__header.get_next_n()
            self.__header.set_pre_n(None)
        
    def push_back(self, element):
        if self.__size == 0:
            new_node = Node(element)
            self.__header = new_node
            self.__tail = new_node
        else:
            new_tail = Node(element, pre_n=self.__tail)
            self.__tail.set_next_n(new_tail)
            self.__tail = new_tail
        self.__size += 1
        return self.__tail
        
    def pop_back(self):
        if self.__tail.get_pre_n() != None:
            self.__tail = self.__tail.get_pre_n()
            self.__tail.set_next_n(None)
            
    def push_between(self, element, oNode1, oNode2):
        new_node = Node(element, pre_n=oNode1, next_n=oNode2)
        oNode1.set_next_n(new_node)
        oNode2.set_pre_n(new_node)
        return new_node
    
    def push_after(self, element, oNode):
        new_node = Node(element, pre_n=oNode, next_n=oNode.get_next_n())
        oNode.get_next_n().set_pre_n(new_node)
        oNode.set_next_n(new_node)
        return new_node
    
    def push_before(self, element, oNode):
        new_node = Node(element, pre_n=oNode.get_pre_n(), next_n=oNode)
        oNode.get_pre_n().set_next_n(new_node)
        oNode.set_pre_n(new_node)
        return new_node
    
    def pop(self, oNode):
        oNode.get_pre_n().set_next_n(oNode.get_next_n())
        oNode.get_next_n().set_pre_n(oNode.get_pre_n())
        
    def __len__(self):
        return self.__size
        
    def set_header(self, oNode):
        self.__header = oNode
        
    def get_header(self):
        return self.__header
    
    def set_tail(self, oNode):
        self.__tail = oNode
    
    def get_tail(self):
        return self.__tail
    
    def print_element(self):
        oNode = self.get_header()
        while oNode != None:
            print(oNode.get_element(), end=" ")
            oNode = oNode.get_next_n()
        print()

oLinkedlist = LinkedList()
oLinkedlist.push_front(1)
oLinkedlist.push_front(2)
c = oLinkedlist.push_front(3)
oLinkedlist.push_front(4)
oLinkedlist.push_back(5)
a = oLinkedlist.push_back(6)
b = oLinkedlist.push_back(7)
oLinkedlist.push_back(8)
oLinkedlist.push_back(9)
oLinkedlist.push_between("v", a, b)
oLinkedlist.print_element()
oLinkedlist.pop(c)
oLinkedlist.print_element()
oLinkedlist.push_after("i", a)
oLinkedlist.print_element()
oLinkedlist.push_before("n", a)
oLinkedlist.print_element()




