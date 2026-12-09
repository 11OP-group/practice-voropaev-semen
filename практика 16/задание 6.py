a = set(map(int, input("Ввод 1:").split()))
b = set(map(int, input("Ввод 2:").split()))
c = set(map(int, input("Ввод 3:").split()))

all_numbers = a | b | c

for i in range(11):
    if i not in all_numbers:
        print(i, end=" ")