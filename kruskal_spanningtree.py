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
    def __init__(self, element, id=0):
        self.__element = element
        self.__id = id 
        self.__inMSTree = False
        self.__pointer = None

    def set_pointer(self, new_pointer):
        self.__pointer = new_pointer

    def get_pointer(self):
        return self.__pointer

    def set_status(self, new_status):
        self.__inMSTree = new_status

    def get_status(self):
        return self.__inMSTree
        
    def get_element(self):
        return self.__element
        
    def set_id(self, new_id):
        self.__id = new_id
    
    def get_id(self):
        return self.__id
    
    def __str__(self):
        return str(self.__element)
        
        
class Edge():
    def __init__(self, origin, destination, element, id=0):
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

    def __str__(self):
        return str(self.__origin) + " " + str(self.__destination) + " " + str(self.__element)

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
    
    # mỗi cây khi tạo MST chứa 1 đỉnh gốc để phân biệt giữa các cây, phương thức này giúp xác định nút gốc của cây chứa vertex (arg)
    def get_root(self, vertex): 
        if vertex.get_pointer() == None: return vertex # nếu là None nghĩa nó chính là root của tree
        else: 
            return self.get_root(vertex.get_pointer())
    
n, m = map(int, input().split())
list_vertexs = []
my_graph = Graph()
for i in range(n):
    new_v = Vertex(i+1)
    list_vertexs.append(new_v)
    my_graph.insert_vertex(new_v)

for _ in range(m):
    u, v, w = map(int, input().split())
    new_e = Edge(list_vertexs[u-1], list_vertexs[v-1], w)
    my_graph.insert_edges(new_e)

pq = PriorityQueue()
list_edges = my_graph.edges()
list_edges_of_MSTree = []
total_dis = 0
for edge in list_edges:
    pq.push(edge.get_element(), edge)

while not pq.is_empty():
    dis, e = pq.pop()
    o_e = my_graph.get_root(e.get_origin())
    d_e = my_graph.get_root(e.get_destination())
    if o_e == d_e: continue
    else:
        total_dis += dis
        list_edges_of_MSTree.append(e)
        o_e.set_pointer(d_e)

print(total_dis)
for edge in list_edges_of_MSTree:
    print(edge)

    



    
    
    