def dijkstra(graph,start):
    # Инициализираме разстоянията до всички върхове като безкрайност
    distances = {node:float('inf') for node in graph}
    # Разстоянията до стартовия връх е 0
    distances[start] = 0
    # Сет за съхранение на посетените върхове
    visited = set()
    # Списък с всички върхове в графа
    nodes = list(graph.keys())
    # Докато има необработени върхове
    while nodes:
        # намира необработения връх с най-малко разстояние демек връща най-малкото разстояние
        current_node = min(nodes,key = lambda node: distances[node])
        print(current_node)
        # премахва го от списъка с необработените върхове
        nodes.remove(current_node)
        print(nodes)
        # Добавя го към посетените
        visited.add(current_node)
        # За всеки съсед от текущия връх
        for neighbor, weight in graph[current_node].items():
            if neighbor not in visited:
                # изчислява новото разстояние
                distance = distances[current_node] + weight
                # Ако новото разстояние е по-малко обновяваме го
                if distance < distances[neighbor]:
                    distances[neighbor] = distance

    # Връща речник с разстоянията до всички върхове
    return distances

graph = {
    'A':{'B':2,'C':4},
    'B': {'C':1,'D':7},
    'C':{'D':3},
    'D':{}
}

start_node = 'A'
distances = dijkstra(graph,start_node)
print(distances)   # {'A'':0,'B':2, 'C':3, 'D':6}

