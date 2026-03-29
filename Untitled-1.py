def detect_cycle(graph):
    visited = set()
    stack = []

    def dfs(node):
        if node in stack:
            cycle_start = stack.index(node)
            return stack[cycle_start:] + [node]
        if node in visited:
            return None

        visited.add(node)
        stack.append(node)

        for neighbor in graph.get(node, []):
            cycle = dfs(neighbor)
            if cycle:
                return cycle

        stack.pop()
        return None

    for task in graph:
        cycle = dfs(task)
        if cycle:
            return cycle
    return None


graph = {
    "Compile": ["Parse"],
    "Link": ["Compile"],
    "Test": ["Link"],
    "Parse": ["Test"]
}

cycle = detect_cycle(graph)
if cycle:
    print("Cycle detected:", " -> ".join(cycle))
else:
    print("No cycle found")