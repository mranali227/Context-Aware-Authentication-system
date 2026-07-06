import heapq

def escape(n, edges, start, exit):
    
    # Step 1: Build graph
    graph = {}
    for i in range(n):
        graph[i] = []
    
    for src, dst, cost in edges:
        graph[src].append((dst, cost))
        graph[dst].append((src, cost))
    
    # Step 2: Distance list (all infinity except start)
    dist = [float('inf')] * n
    dist[start] = 0
    
    # Step 3: Min heap starting from source
    heap = [(0, start)]
    
    # Step 4: Process nodes
    while heap:
        cost, node = heapq.heappop(heap)
        
        # Reached exit!
        if node == exit:
            return cost
        
        # Check all neighbors
        for neighbor, weight in graph[node]:
            new_cost = cost + weight
            
            # Found cheaper path?
            if new_cost < dist[neighbor]:
                dist[neighbor] = new_cost
                heapq.heappush(heap, (new_cost, neighbor))
    
    # No path found
    return -1


# Test 1
print(escape(4, [[0,1,1],[0,2,5],[1,2,1],[2,3,1]], 0, 3))  # 3

# Test 2
print(escape(3, [[0,1,2]], 0, 2))  # -1