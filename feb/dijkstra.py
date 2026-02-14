NodeType = type(str)

class Graph:
    def __init__(self,nodes:list[NodeType] = None,
                 edges: list[tuple[NodeType,NodeType,int]] = None)->None:
        # edges е списък от ребра, където всяко ребро е кортеж (начало,край,тегло)
        self.nodes: set[NodeType] = set() if nodes is None else set(nodes) # Създаваа множество възли
        self.edges: dict[NodeType,dict[NodeType,int]] = dict()  # Речник: възел -> {съсед: тегло}

        for node in nodes:             # За всеки възел
            self.edges[node] = dict() # Създава празен речник за съседите му
        if edges is not None:  # Ако няма подадени ребра
            for edge in edges:  # За всяко ребро
                self.add_edge(*edge)  # Добавяме го чрез add_edge

    def __str__(self):
        result = ''
        nodes_sorted = list(self.nodes) # Списък от възлите
        nodes_sorted.sort()  # Сортира ги по азбучен ред
        for node in nodes_sorted:
            result += f'{node} -> {self.edges[node]}'
            # Добавя ред: A -> {'B': 3,...}
        return result


    def add_edge(self,start:NodeType,end:NodeType,dist:int)-> None:
        self.edges[start][end] = dist # Добавя ребро start -> end с тегло dist

    def dijkstra(self,initial:NodeType)-> tuple[dict[NodeType,int],dict[NodeType,NodeType]]:
        visited: dict[NodeType,int] = {initial :0} # Разстояние до началния връх = 0
        prev: dict[NodeType,NodeType] = {}  # Тук ще пазим предшиния възел по пътя

        nodes = set(self.nodes)  # Копие на всички възли (необработени)

        while nodes: # Докато има необработени възли
            min_node = None # Текущият възел с минимално разстояние
            for node in nodes: # Търси възела с най-малко visited[node]
                if node in visited:   # Само ако вече имаме разстояние до него
                    if min_node is None: # Ако още няма избран
                        min_node = node
                    elif visited[node] < visited[min_node]:  # Ако е по-близък
                        min_node = node

            nodes.remove(min_node)  # Маркира възела като обработен
            concurrent_weight = visited[min_node]   # Текущото има най- кратко разстояние до него

            for edge_node in self.edges[min_node]: # За всеки съсед на min_node
                edge_weight = self.edges[min_node][edge_node]  # тегло на реброто
                # Ако не е посещаван или новото разстояние е по-късо
                if edge_node not in visited or concurrent_weight + edge_weight < visited[edge_node]:
                    visited[edge_node] = concurrent_weight + edge_weight  # Обновяваш разстоянието
                    prev[edge_node] = min_node  # Записва предишния възел

        return visited,prev  # Връща разстоянията и пътищата

if __name__ == "__main__":
    g = Graph([chr(chcode) for chcode in range(ord('A'), ord('G'))])  # Създава възли A - F

    # Добавяне на ребра с тегла
    g.add_edge('A', 'B', 3)
    g.add_edge('A', 'C', 10)
    g.add_edge('B', 'C', 8)
    g.add_edge('C', 'B', 2)
    g.add_edge('B', 'D', 3)
    g.add_edge('B', 'E', 5)
    g.add_edge('C', 'E', 5)
    g.add_edge('D', 'C', 3)
    g.add_edge('D', 'E', 1)
    g.add_edge('D', 'F', 2)
    g.add_edge('E', 'F', 1)

    print(g)  # Принтира графа
    start = 'A'  # Начален възел
    dist, prev = g.dijkstra(start)  # Изчислява най- кратките пътища от A
    print(dist)
    print(prev)

    # Принтира пътя до всеки възел
    for node in dist:
        path = []  # Списък за пътя
        nxt = node  # Започва от текущия възел
        while nxt != start:  # Докато не стигне началния
            path.append(nxt)  # Добавя началния
            nxt = prev[nxt]  # Минава към предишния
        path.append(start)  # Добавя началния
        path.reverse()  # Обръща реда
        print(f'{node}:{dist[node]} ->{path}')
        # Принитира: възел, разстояние, път



