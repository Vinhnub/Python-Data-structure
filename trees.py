class Node():
    def __init__(self, element, parentNode=None, leftNode=None, rightNode=None):
        self.__element = element
        self.__parent = parentNode
        self.__left = leftNode
        self.__right = rightNode
        
    def get_element(self):
        return self.__element
    
    def set_element(self, newElement):
        self.__element = newElement
        
    def get_parent(self):
        return self.__parent
    
    def set_parent(self, newParent):
        self.__parent = newParent
        
    def get_right(self):
        return self.__right
    
    def set_right(self, newRight):
        self.__right = newRight
        
    def get_left(self):
        return self.__left
    
    def set_left(self, newLeft):
        self.__left = newLeft
        
class Tree():
    def __init__(self, root=None):
        self.__root = root
        
    def set_root(self, oNode):
        self.__root = oNode
        
    def pre_order_traversal(self):
        self.pre_order(self.__root)
        
    def pre_order(self, oNode):
        print(oNode.get_element())
        if oNode.get_left(): self.pre_order(oNode.get_left())
        if oNode.get_right(): self.pre_order(oNode.get_right())
        
    def post_order_traversal(self):
        self.post_order(self.__root)
        
    def post_order(self, oNode):
        if oNode.get_left(): self.post_order(oNode.get_left())
        if oNode.get_right(): self.post_order(oNode.get_right())
        print(oNode.get_element())
        
    def in_order_traversal(self):
        self.in_order(self.__root)
        
    def in_order(self, oNode):
        if oNode.get_left(): self.in_order(oNode.get_left())
        print(oNode.get_element())
        if oNode.get_right(): self.in_order(oNode.get_right())
        

nA = Node('A')
nD = Node('D')
nE = Node('E')
nB = Node('B')
nC = Node('C')
nF = Node('F')
nG = Node('G')

oTree = Tree(nA)

nA.set_left(nB)
nA.set_right(nC)
nB.set_left(nD)
nB.set_right(nE)
nC.set_right(nF)
nF.set_left(nG)

oTree.post_order_traversal()