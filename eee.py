def dijkstra(graph, start):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    unvisited = set(graph.keys())

    print(distances)
    print(distances[start])
    print(unvisited)

    while unvisited:
        current_vertex = min(unvisited, key=lambda v: distances[v])
        current_distance = distances[current_vertex]
        
        print(current_vertex)
        print(current_distance)
        
        if current_distance == float('infinity'):
            break

        unvisited.remove(current_vertex)
        print(unvisited)

        for neighbor, weight in graph[current_vertex].items():
            print(neighbor, weight)
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                print(neighbor, distances[neighbor])

    return distances

def puti(graph, start):
    distances = {vertex: [float('infinity'), ''] for vertex in graph}
    distances[start][0] = 0
    unvisited = set(graph.keys())
    path = ''
    print(distances)
    print(distances[start][0])
    print(unvisited)
    

    while unvisited:
        current_vertex = min(unvisited, key=lambda v: distances[v][0])
        current_distance = distances[current_vertex][0]
        path += current_vertex
        
        if current_vertex == start:
            distances[current_vertex][1] = path

        print(current_vertex)
        print(current_distance)
        print(path)


        if current_distance == float('infinity'):
            break

        unvisited.remove(current_vertex)
        
        print(unvisited)

        for neighbor, weight in graph[current_vertex].items():
            new_distance = current_distance + weight

            if new_distance < distances[neighbor][0]:
                distances[neighbor][0] = new_distance
                distances[neighbor][1] = path + neighbor
                print(neighbor, distances[neighbor])

    return distances



graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 5},
    'C': {'A': 4, 'B': 2, 'D': 1},
    'D': {'B': 5, 'C': 1}
}

print(puti(graph, 'A'))