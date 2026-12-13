def solution(stones, k):
    low = 0
    high = max(stones)
    answer = 0
    
    # n번째 친구는 n보다 작은 돌을 밟을 수 없다
    while low <= high:
        impossible = 0
        curr = (low+high) // 2
        
        for stone in stones:
            if stone < curr:
                impossible += 1
            else:
                impossible = 0
            if k <= impossible:
                high = curr - 1
                break
                
        if k > impossible:
            answer = curr
            low = curr + 1
            
            
            
    return answer

# def solution(s, k):
#     i = -1
#     count = 0
#     s.append(0)
#     size = len(s)
#     gunnum = True
    
#     while gunnum:
#         for j in range(1, k+2):
#             if j == k+1: # 종료 조건: 못건너는 친구 등장
#                 return count
#             if i+j >= size-1: # 끝에 도착
#                 count += 1
#                 i = -1
#                 break
#             if s[i+j] != 0:
#                 s[i+j] -= 1
#                 i += j
#                 break