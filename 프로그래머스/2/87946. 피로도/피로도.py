def solution(k, dungeons):
    answer = -1
    size = len(dungeons)
    visited = [False] * len(dungeons)
    def dfs(k, count):
        nonlocal answer
        answer = max(answer, count)
        for i in range(size):
            require, cost = dungeons[i]
            if not visited[i] and k >= require:
                visited[i] = True
                dfs(k-cost, count+1)
                visited[i] = False
    dfs(k, 0)
    return answer