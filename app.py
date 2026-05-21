from queue import Queue
from stack import Stack

def BFS(graph, start):
    que = Queue()
    que.put(start)
    visited = [start]

    while not (que.isEmpty()):
        vert = que.get()

        for neighbor in graph[vert]:
            if neighbor not in visited:
                visited.append(neighbor)
                que.put(neighbor)
    
    return visited

def BFS_search(graph, start, goal):
    que = Queue()
    visited = [start]
    que.put([start])
    while not (que.isEmpty()):
        path = que.get()
        vert = path[-1]

        for neighbor in graph[vert]:
            if neighbor not in visited:
                if neighbor == goal:
                    path.append(neighbor)
                    return path
                else:
                    visited.append(neighbor)
                    new_path = list(path)
                    new_path.append(neighbor)
                    que.put(new_path)
                    






        

def DFS(graph, start):
    visited = []
    stack = Stack()
    stack.push(start)
    while not stack.isEmpty():
        vert = stack.pop()
        visited.append(vert)
        for neighbor in reversed(graph[vert]):
            if (neighbor not in visited) and (neighbor not in stack.stack):
                stack.push(neighbor)
        
    return visited


def DFS_recursive(graph, vert, visited=[]):
    visited.append(vert)
    for neighbor in graph[vert]:
        if neighbor not in visited:
            DFS_recursive(graph, neighbor, visited)
    return visited

class Queue:
    def __init__(self):
        self.queue = []
    
    def size(self):
        return len(self.queue)
    
    def isEmpty(self):
        if self.queue:
            return False
        else:
            return True
        
    def put(self, elem):
        self.queue.insert(0, elem)
    
    def get(self):
        if self.queue:
            return self.queue.pop()
        else:
            return None

'''
n = 0
que = Queue()
while(n != 5):
    n = int(input('Номер действия'))
    if n == 1:
        print(que.size())
    elif n == 2:
        print(que.isEmpty())
    elif n == 3:
        el = int(input('Введите значение'))
        que.put(el)
        print(que.queue)
    elif n == 4:
        print(que.get())
        print(que.queue)
'''
class Queue:
    def __init__(self):
        self.queue = []
    
    def size(self):
        return len(self.queue)
    
    def isEmpty(self):
        if self.queue:
            return False
        else:
            return True
        
    def put(self, elem):
        self.queue.insert(0, elem)
    
    def get(self):
        if self.queue:
            return self.queue.pop()
        else:
            return None


n = 0
que = Queue()
while(n != 5):
    n = int(input('Номер действия'))
    if n == 1:
        print(que.size())
    elif n == 2:
        print(que.isEmpty())
    elif n == 3:
        el = int(input('Введите значение'))
        que.put(el)
        print(que.queue)
    elif n == 4:
        print(que.get())
        print(que.queue)

social_graph = {
    "Alice": ["Bob", "Charlie", "Diana"],
    "Bob": ["Alice", "Eve"],
    "Charlie": ["Alice", "Diana", "Frank"],
    "Diana": ["Alice", "Charlie", "Grace"],
    "Eve": ["Bob"],
    "Frank": ["Charlie"],
    "Grace": ["Diana", "Hank"],
    "Hank": ["Grace"]
}

print(social_graph[0])