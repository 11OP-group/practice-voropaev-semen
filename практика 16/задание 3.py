server_a = set(input().split())
server_b = set(input().split())

common = sorted(server_a & server_b)
lost = sorted(server_a - server_b)

print("Общие:", "".join(common))
print("Потерянные:", " ".join(lost))