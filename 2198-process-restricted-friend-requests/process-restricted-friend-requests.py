
class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:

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

        ans = []

        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            if root_u == root_v:
                ans.append(True)
                continue

            valid = True

            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)

                if (root_x == root_u and root_y == root_v) or \
                   (root_x == root_v and root_y == root_u):
                    valid = False
                    break

            if valid:
                union(root_u, root_v)
                ans.append(True)
            else:
                ans.append(False)

        return ans
