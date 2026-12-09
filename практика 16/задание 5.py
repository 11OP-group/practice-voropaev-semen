a = set(input("Ввод 1:").split())
b = set(input("Ввод 2:").split())
c = set(input("Ввод 3:").split())

all_ip = a | b | c

result = []

for ip in all_ip:
    count = (ip in a) + (ip in b) + (ip in c)
    if count <= 2:
        result.append(ip)

result.sort()

print(*result)