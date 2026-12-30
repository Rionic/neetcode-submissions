class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # 7:55
        res = 0
        visited = set()
        nodeMap = {i: set() for i in range(n)}

        for node, nei in edges:
            nodeMap[node].add(nei)
            nodeMap[nei].add(node)

        def dfs(node):
            if node in visited:
                return

            visited.add(node)
            if node in nodeMap:
                for nei in nodeMap[node].copy():
                    dfs(nei)

        for node, neis in nodeMap.items():
            if node in visited:
                continue
            dfs(node)
            res += 1

        return res