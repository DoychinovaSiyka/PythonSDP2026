
# Функция за изпълнение на алгоритъма на Дейкстра
def dijkstra(graph,start):
    #  Инициализира разстоянията до всички върхове като безкрайност
    distances = {node: float('inf') for node in graph}
    # Разстоянието до стартовия връх е 0
    distances[start] = 0
    # Сет за съхранение на посетените върхове
    visited = set()
    # Списък с всички въхове в графа
    nodes = list(graph.keys())

    # Докато има необработени върхове
    while nodes:
        # Намира необработения връх с най-малко разстояние
        current_node = min(nodes,key = lambda node: distances[node])
        # Премахва го от списъка с необработени върхове
        nodes.remove(current_node)
        # Добавя го към посетените
        visited.add(current_node)

        # За всеки съсед на текущия връх
        for neighbor,weight in graph[current_node].items():
            # Ако съседът не е посетен
            if neighbor not in visited:
                # Изчислява новото разстояние
                distance = distances[current_node] + weight
                # Ако новото разстояние е по-малко, обновява го
                if distance < distances[neighbor]:
                    distances[neighbor] = distance

    # Връща речник с разстоянията до всички върхове
    return distances

graph = {
    'A': {'B': 2, 'C': 4},
    'B': {'C': 1, 'D': 7},
    'C': {'D': 3},
    'D': {}
}
start_node = 'A'
distances = dijkstra(graph,start_node)

# Извежда резултата
print(distances) # {'A': 0, 'B': 2, 'C': 3, 'D': 6}