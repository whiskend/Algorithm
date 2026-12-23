from collections import deque
def solution(maps):
    dr = [0, 0, 1, -1]
    dc = [1, -1, 0, 0]
    rsize = len(maps)
    csize = len(maps[0])
    visited = [[False] * csize for _ in range(rsize)]
    
    
    
    q = deque()
    q.append((0, 0, 1))
    while q:
        r, c, d = q.popleft()
        if r == rsize - 1 and c == csize - 1:
            return d
        for i in range(4):
            r2, c2 = r, c
            r2 += dr[i]
            c2 += dc[i]
            if r2 < 0 or c2 < 0 or r2 >= rsize or c2 >= csize:
                continue
            if maps[r2][c2] and not visited[r2][c2]:
                visited[r2][c2] = True
                q.append((r2, c2, d + 1))
                
                
                
    return -1