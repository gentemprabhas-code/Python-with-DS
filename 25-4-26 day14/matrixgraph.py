# Adjacency Matrix
matrix = [
    [0, 1, 1, 0],  # A
    [1, 0, 0, 1],  # B
    [1, 0, 0, 0],  # C
    [0, 1, 0, 0]   # D
]

class Graph:
    def __init__(self):
        self.adjList = {}

    def createGraph(self, matrix):
        vertices = ['A', 'B', 'C', 'D']

        for i in range(len(matrix)):
            self.adjList[vertices[i]] = i   # mapping vertex → index

    def disp(self):
        for vertex in self.adjList:
            print(f"{vertex} --> {self.adjList[vertex]}")


# -------- main --------
if __name__ == "__main__":
    g = Graph()
    g.createGraph(matrix)
    g.disp()