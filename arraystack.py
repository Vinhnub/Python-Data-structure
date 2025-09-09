class Stack():
    def __init__(self):
        self.__data = []
        
    def __len__(self):
        return len(self.__data)
    
    def push(self, element):
        self.__data.append(element)
        
    def pop(self):
        if len(self.__data) == 0:
            raise IndexError('Stack is empty')
        else:
            last_e = self.__data.pop(-1)
            return last_e
            
    def top(self):
        if len(self.__data) == 0:
            raise IndexError('Stack is empty')
        else:
            return self.__data[-1]
        
    def is_empty(self):
        return (len(self.__data) == 0)
    
    def show(self):
        for i in self.__data:
            print(i)
    




