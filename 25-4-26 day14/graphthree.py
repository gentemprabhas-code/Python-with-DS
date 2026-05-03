class Graph:
    def __init__(self):
        self.adjList = {}

    def addVertex(self, vertex):
        if vertex not in self.adjList:
            self.adjList[vertex] = []

    def addEdges(self, u, v, weight):  # undirected weighted
        self.addVertex(u)
        self.addVertex(v)

        self.adjList[u].append((v, weight))
        self.adjList[v].append((u, weight))

    def disp(self):
        for vertex in self.adjList:
            print(f"{vertex} --> {self.adjList[vertex]}")


# ----------- main -----------

if __name__ == '__main__':
    graph = Graph()

    graph.addEdges('A', 'B', 10)
    graph.addEdges('A', 'C', 5)
    graph.addEdges('B', 'D', 3)

    graph.disp()