answer = 0
def solution(numbers, target):
    total = 0
    def dfs(i, total):
        if i == len(numbers):
            if total == target:
                global answer
                answer += 1
            return
        dfs(i + 1, total + numbers[i])
        dfs(i + 1, total - numbers[i])
    dfs(0,0)
    return answer