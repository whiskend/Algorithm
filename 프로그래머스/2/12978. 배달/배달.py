import heapq

def solution(N, road, K):
    answer = 0
    graph = [[] for _ in range(N+1)]
    for a, b, c in road:
        graph[a].append((b,c))
        graph[b].append((a,c))
        
    distance = [float('inf')] * (N + 1)
    distance[1] = 0
    q = []
    heapq.heappush(q, (0, 1))
    while q:
        dist, curr = heapq.heappop(q)
        
        if dist > distance[curr]:
            continue
        
        for next_node, d in graph[curr]:
            new_dist = dist + d
            
            if new_dist < distance[next_node]:
                heapq.heappush(q, (new_dist, next_node))
                distance[next_node] = new_dist
    
    for d in distance:
        if d <= K:
            answer += 1
    
    return answer