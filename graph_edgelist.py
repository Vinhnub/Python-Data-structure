class Vertex():
    def __init__(self, element, id=0):
        self.__element = element
        self.__id = id
        self.__inMSTree = False

    def switch_status(self):
        self.__inMSTree = 1 - self.__inMSTree

    def get_status(self):
        return self.__inMSTree
        
    def get_element(self):
        return self.__element
        
    def set_id(self, new_id):
        self.__id = new_id
    
    def get_id(self):
        return self.__id
        
        
class Edge():
    def __init__(self, element, origin, destination, id=0):
        self.__element = element
        self.__origin = origin
        self.__destination = destination
        self.__id = id
        
    def get_element(self):
        return self.__element
    
    def get_origin(self):
        return self.__origin
    
    def get_destination(self):
        return self.__destination
    
    def get_id(self):
        return self.__id
    
    def set_id(self, new_id):
        self.__id = new_id

class Graph():
    def __init__(self):
        self.__list_vertexs = []
        self.__list_edges = []
    
    def insert_vertex(self, vertex):
        self.__list_vertexs.append(vertex)
        
    def insert_edges(self, edge):
        self.__list_edges.append(edge)
            
    def vertex_count(self):
        return len(self.__list_vertexs)
    
    def vertices(self):
        return self.__list_vertexs
    
    def edge_count(self):
        return len(self.__list_edges)
    
    def edges(self):
        return self.__list_edges
    
    
# vertex_v = Vertex("V")
# vertex_u = Vertex("U")
# vertex_w = Vertex("W")
# vertex_z = Vertex("Z")
# my_graph = Graph()
# my_graph.insert_vertex(vertex_v)
# print(my_graph.vertices())




    
    
    