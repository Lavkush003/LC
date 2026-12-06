
from collections import defaultdict
from typing import List

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        graph = defaultdict(list)
        degree = defaultdict(int)

        # Build directed graph
        for u, v in pairs:
            graph[u].append(v)
            degree[u] += 1
            degree[v] -= 1

        # Find starting node
        start = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start = node
                break

        # Hierholzer's Algorithm (Iterative DFS)
        stack = [start]
        result = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                result.append(stack.pop())

        # Reverse path
        result.reverse()

        # Convert node path into edges
        answer = []

        for i in range(len(result) - 1):
            answer.append([result[i], result[i + 1]])

        return answer
