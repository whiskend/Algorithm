from collections import deque
def solution(bridge_length, weight, truck_weights):
    time = 0
    q = deque(truck_weights)
    curr = deque()
    while q:
        time += 1
        if curr and curr[0][1] + bridge_length == time: # 다리에서 내리는 거 치리
            curr.popleft()
        s = 0
        for a, t in curr: # 현재 하중 구하기
            s += a
            
        if s + q[0] <= weight: # 다리에 올리는 거 처리하고
            curr.append((q[0], time))
            q.popleft()
        
        # print(f"time: {time} curr: {curr} q: {q}")
        
    return time + bridge_length