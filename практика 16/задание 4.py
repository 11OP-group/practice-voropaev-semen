a = set(input().split())
b = set(input().split())
c = set(input().split())

result = sorted((a & b) - c , reverse=True)

print(*result)