from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)

        # Build directed graph and track in/out degrees
        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        # Find starting node: out_deg - in_deg == 1 if an open Eulerian path exists
        start_node = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg[node] == 1:
                start_node = node
                break

        # Hierholzer's algorithm (post-order DFS to collect reversed edge sequence)
        path_nodes = []
        stack = [start_node]

        while stack:
            curr = stack[-1]
            if adj[curr]:
                nxt = adj[curr].pop()
                stack.append(nxt)
            else:
                path_nodes.append(stack.pop())

        path_nodes.reverse()

        # Convert node sequence into consecutive [start, end] pairs
        return [[path_nodes[i], path_nodes[i + 1]] for i in range(len(path_nodes) - 1)]