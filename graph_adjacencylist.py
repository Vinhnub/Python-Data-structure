class Vertex():
    def __init__(self, element, value=0):
        self.__element = element
        self.__value = value
        self.__pointer = None
    
    def get_pointer(self):
        return self.__pointer
    
    def set_pointer(self, new_pointer):
        self.__pointer = new_pointer
            
    def get_element(self):
        return self.__element
    
    def set_value(self, new_value):
        self.__value = new_value
        
    def get_value(self):
        return self.__value
           
    def __str__(self):
        return str(self.__element)
    
    
class Edge():
    def __init__(self, origin, destination, element, value=0):
        self.__element = element
        self.__origin = origin
        self.__destination = destination
        self.__value = value
        
    def get_element(self):
        return self.__element
    
    def get_origin(self):
        return self.__origin
    
    def get_destination(self):
        return self.__destination
    
    def get_value(self):
        return self.__value
    
    def set_value(self, new_value):
        self.__value = new_value
    
    def __str__(self):
        return str(self.__origin) + " " + str(self.__destination) + " " + str(self.__element)
        
class Graph():
    def __init__(self, directed=False):
        self.__source = {}
        self.__directed = directed
    
    def is_directed(self):
        return self.__directed
    
    def vertices(self):
        return self.__source.keys()
    
    def vertex_count(self):
        return len(self.__source)
    
    def edge_count(self):
        result =  sum(len(self.__source[v]) for v in self.__source)
        return result if self.__directed else result//2
    
    def get_edge(self, u, v):
        return self.__source[u][v]
    
    def degree(self, v):
        return len(self.__source[v])
    
    def insert_vertex(self, v):
        self.__source[v] = {}
        return v
    
    def insert_edge(self, u, v, element):
        e = Edge(u, v, element)
        self.__source[u][v] = e
        if not self.__directed:
            new_e = Edge(v, u, element)
            self.__source[v][u] = new_e
        return e
        
    def incident_edge(self, v):
        lst = []
        for edge in self.__source[v].values():
            lst.append(edge)
        return lst
    
    def incident_vertex(self, v):
        for vertex in self.__source[v].keys():
            yield vertex
       
    
    