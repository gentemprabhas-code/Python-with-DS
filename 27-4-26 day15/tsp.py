from functools import lru_cache
 
def tsp(graph):
    n = len(graph)
 
    @lru_cache(None)
    def dp(mask, pos):
        # All cities visited
        if mask == (1 << n) - 1:
            return graph[pos][0]
 
        ans = float('inf')
 
        for city in range(n):
            if not (mask & (1 << city)):
                cost = graph[pos][city] + dp(mask | (1 << city), city)
                ans = min(ans, cost)
 
        return ans
 
    return dp(1, 0)
 
if __name__ == '__main__':
    graph = [
        [0, 10, 15, 10],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [10, 25, 30, 0]
        ]
   
    print(tsp(graph))
 