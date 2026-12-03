
from collections import defaultdict, deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):

        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Graphs and indegree arrays
        itemGraph = defaultdict(list)
        groupGraph = defaultdict(list)

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == size else []

        # Sort groups
        sortedGroups = topoSort(
            groupGraph, groupIndegree, m
        )

        if not sortedGroups:
            return []

        # Sort items
        sortedItems = topoSort(
            itemGraph, itemIndegree, n
        )

        if not sortedItems:
            return []

        # Group items according to sorted order
        groupItems = defaultdict(list)

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Construct final answer
        ans = []

        for g in sortedGroups:
            ans.extend(groupItems[g])

        return ans
