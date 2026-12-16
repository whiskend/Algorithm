from collections import deque
def solution(board):
    # D or 벽을 만나면 이동 갱신, G는 만나도 무시. 멈춘 위치가 G일 경우를 찾아야 함.
    q = deque()
    sero = len(board)
    garo = len(board[0])
    visited = [[False] * garo for _ in range(sero)]
    
    for i in range(sero):
        if 'R' in board[i]:
            r = i
            c = board[i].index('R')
            break
    
    q.append((r, c, 0))
    goal = False
    while q and not goal:
        r, c, d = q.popleft()
        visited[r][c] = True
        
        r2 = r
        while True:
            r2 -= 1
            if r2 < 0 or board[r2][c] == 'D':
                r2 += 1
                if board[r2][c] == 'G':
                    goal = True
                    break
                if not visited[r2][c]:
                    visited[r2][c]
                    q.append((r2,c,d+1))
                break
        r2 = r
        while True:
            r2 += 1
            if r2 >= sero or board[r2][c] == 'D':
                r2 -= 1
                if board[r2][c] == 'G':
                    goal = True
                    break
                if not visited[r2][c]:
                    visited[r2][c]
                    q.append((r2,c,d+1))
                break
        c2 = c
        while True:
            c2 -= 1
            if c2 < 0 or board[r][c2] == 'D':
                c2 += 1
                if board[r][c2] == 'G':
                    goal = True
                    break
                if not visited[r][c2]:
                    visited[r][c2]
                    q.append((r,c2,d+1))
                break
        c2 = c
        while True:
            c2 += 1
            if c2 >= garo or board[r][c2] == 'D':
                c2 -= 1
                if board[r][c2] == 'G':
                    goal = True
                    break
                if not visited[r][c2]:
                    visited[r][c2] = True
                    q.append((r,c2,d+1))
                break
    if goal:
        return d+1
    else:
        return -1
        