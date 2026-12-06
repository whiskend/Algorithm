import heapq

def solution(jobs):
    jobs2 = []
    curr = 0
    time = []
    heap = []
    for i in range(len(jobs)):
        start, soyo = jobs[i]
        jobs2.append((soyo, start, i))
        
    while heap or jobs2:
        for i in range(len(jobs2)-1, -1, -1):
            soyo, start, num = jobs2[i]
            if start <= curr:
                heapq.heappush(heap, (soyo, start, num))
                jobs2.pop(i)
        if not heap and jobs2:
            curr = min(start for soyo, start, num in jobs2)
            continue
        soyo, start, num = heapq.heappop(heap)
        curr += soyo
        time.append(curr - start)
    
    return sum(time) // len(time)