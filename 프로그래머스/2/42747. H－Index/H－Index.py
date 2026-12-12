def solution(citations):
    citations.sort()
    size = len(citations)
    for i in range(size):
        if citations[i] >= size - i:
            return size - i # 현재 인덱스 ~ 마지막 인덱스까지 남아있는 원소의 개수: h
    return 0