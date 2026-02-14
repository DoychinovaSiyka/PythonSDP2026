

# Дефинираме типа на възлите градовете
NodeType = str

class Graph:
    def __init__(self):
        # Множество от всички възли градове използваме set, защото няма повторения
        self.nodes : set[NodeType] = set()
        # Речник: възел -> множество съседи
        # Това е съседният списък
        # Пример: edjes["София"] = {"Ихтиман","София"}
        self.edges : dict[NodeType,set[NodeType]] = {}

          # Речник: (възел1,възел2) -> разстояние
          # това е теглото на реброто между два града
         # Пример: distances[("София","Ихтиман")] = 54.2
        self.distances: dict[tuple[NodeType,NodeType],float] = {}

    # Добавяне на възел
    def add_node(self,node: NodeType):
        # Добавяме възела в множеството
        self.nodes.add(node)
        # Създаваме празно множество съседи
        self.edges[node] = set()
    # Добавяне на ребро (път)
    def add_edge(self,from_node:NodeType,to_node:NodeType,distance:float):
        # Добавяме съсед
        self.edges[from_node].add(to_node)
        # Записваме разстоянието
        self.distances[(from_node,to_node)] = distance

# Четене на карта от файл
def load_graph_from_file(filename):
    g = Graph()

    f = open(filename, "r", encoding="utf-8")
    lines = [line.strip() for line in f]
    f.close()

    id_to_name = {}   # ID → име на град

    i = 0

    # --- ЧЕТЕМ ГРАДОВЕТЕ ---
    while i < len(lines) and lines[i] != "":
        parts = lines[i].split(",")
        city_id = parts[0]
        city_name = parts[1]

        id_to_name[city_id] = city_name
        g.add_node(city_name)

        i += 1

    # прескачаме празния ред
    while i < len(lines) and lines[i] == "":
        i += 1

    # --- ЧЕТЕМ ПЪТИЩАТА ---
    while i < len(lines):
        parts = lines[i].split(",")
        a_id = parts[0]
        b_id = parts[1]
        dist = float(parts[2].replace(",", "."))

        a = id_to_name[a_id]
        b = id_to_name[b_id]

        # двупосочни пътища според условието
        g.add_edge(a, b, dist)
        g.add_edge(b, a, dist)

        i += 1

    return g


# Дейкстра
def dijkstra(graph:Graph, initial:NodeType):
    # visited: възел → най-кратко намерено разстояние от initial
    visited: dict[NodeType, float] = {initial: 0}

    # prev: възел → предходен възел по най-краткия път
    prev: dict[NodeType, NodeType] = {}

    # nodes: всички възли, които още не са обработени
    nodes = set(graph.nodes)

    while nodes:
        min_node = None

        # намираме възела с най-малко разстояние
        for node in nodes:
            if node in visited:
                if min_node is None:
                    min_node = node
                elif visited[node] < visited[min_node]:
                    min_node = node

        if min_node is None:
            break

        nodes.remove(min_node)
        current_weight = visited[min_node]

        # релаксация
        for edge_node in graph.edges[min_node]:
            weight = current_weight + graph.distances[(min_node, edge_node)]
            if edge_node not in visited or weight < visited[edge_node]:
                visited[edge_node] = weight
                prev[edge_node] = min_node

    return visited, prev

# Възстановяване на пътя
def reconstruct_path(prev,start,end):
    path = []
    current = end

    while current != start:
        path.append(current)
        current = prev[current]

    path.append(start)
    path.reverse()
    return path

# Извежда маршрута, както иска условието

def main():
    filename = input("Въведи име на файл с карта: ")
    g = load_graph_from_file(filename)

    start = input("Начален град: ")
    end = input("Краен град: ")

    if start not in g.nodes:
        print("Началният град не съществува в картата.")
        return

    if end not in g.nodes:
        print("Крайният град не съществува в картата.")
        return

    distances, prev = dijkstra(g, start)

    if end not in distances:
        print("Няма път между тези два града.")
        return

    if end != start and end not in prev:
        print("Не може да се възстанови път – няма връзка.")
        return

    print(f"\nНай-кратко разстояние от {start} до {end}: {distances[end]} км")

    path = reconstruct_path(prev, start, end)
    print("\nМаршрут: ")
    for i in range(len(path)-1):
        a = path[i]
        b = path[i+1]
        d = g.distances[(a,b)]
        print(f"{a} -> {b} ({d} км)")

    print(f"\nОбщо разстояние: {distances[end]} км")


if __name__ == "__main__":
    main()
