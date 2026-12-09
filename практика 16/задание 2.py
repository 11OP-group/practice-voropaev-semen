allowed = set(input("Ввод ID:").split())
incoming = input("Ввод новых ID:").split()

for id in incoming:
    if id in allowed:
        print("OK")
    else:
        print("ADDED")
        allowed.add(id)