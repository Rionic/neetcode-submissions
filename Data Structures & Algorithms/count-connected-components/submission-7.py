class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        visited = set()
        nodeMap = { i: set() for i in range(n) }
        for node, nei in edges:
            nodeMap[node].add(nei)
            nodeMap[nei].add(node)

        def bfs(node):
            q = deque()
            q.append(node)
            visited.add(node)

            while q:
                cur = q.popleft()
                for nei in nodeMap[cur]:
                    if nei not in visited:
                        q.append(nei)
                        visited.add(nei)
            return 1

        for node in nodeMap:
            if node not in visited:
                count += bfs(node)

        return count