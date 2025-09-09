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

MAX_VALUE = 1e12
my_graph = Graph()
total_dis = 0

n, m = map(int, input().split())
list_vertex = []
for i in range(n):
    new_v = Vertex(i+1, MAX_VALUE)
    my_graph.insert_vertex(new_v)
    list_vertex.append(new_v)

for i in range(m):
    u, v, w = map(int, input().split())
    my_graph.insert_edge(list_vertex[u-1], list_vertex[v-1], w)

lst_e_of_spanning_tree = []
list_vertex[0].set_value(0)

pq = PriorityQueue()
pq.push(0, (list_vertex[0], list_vertex[0]))
while not pq.is_empty():
    dis, (v, pre_v) = pq.pop()
    if dis != v.get_value(): continue
    total_dis += dis
    if v != pre_v: lst_e_of_spanning_tree.append(my_graph.get_edge(pre_v, v))
    v.set_value(-1)
    for vertex in my_graph.incident_vertex(v):
        if vertex.get_value() > my_graph.get_edge(v, vertex).get_element():
            vertex.set_value(my_graph.get_edge(v, vertex).get_element())
            pq.push(vertex.get_value(), (vertex, v))

print(total_dis)
for edge in lst_e_of_spanning_tree:
    print(edge)
