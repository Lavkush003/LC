

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:

        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            root_x = find(x)
            root_y = find(y)

            if root_x == root_y:
                return

            if rank[root_x] < rank[root_y]:
                root_x, root_y = root_y, root_x

            parent[root_y] = root_x

            if rank[root_x] == rank[root_y]:
                rank[root_x] += 1

        # Connect indices that can be swapped
        for a, b in pairs:
            union(a, b)

        # Group indices by connected component
        from collections import defaultdict
        groups = defaultdict(list)

        for i in range(n):
            groups[find(i)].append(i)

        # Sort characters in each component
        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for idx, ch in zip(sorted(indices), chars):
                result[idx] = ch

        return ''.join(result)
