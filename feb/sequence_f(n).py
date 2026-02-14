from functools import total_ordering


def f(n):
    current = 1  # current следи кое е следващото число 1-> 2 -> 3 -> 4
    total = 0
    for i in range(1,n+1):
        product = 1
        for j in range(i):
            product*= current
            current+= 1
        total += product

    return total


n = int(input().strip())
print(f(n))
s = input().strip().lower()

# Броим срещанията
counts = {}
for ch in s:
    if ch in counts:
        counts[ch] += 1
    else:
        counts[ch] = 1

# Превръщаме в списък от двойки
items = []
for ch in counts:
    items.append((ch,counts[ch]))

# Сортираме - първо по брой (descending)
# - после по символ (descending)
items.sort(key = lambda x: (x[1],x[0]),reverse = True)

# Извеждаме първите 3
for ch, cnt in items[:3]:
    print(ch,cnt)




# i  казва колко числа има в блока
# вътрешният цикъл ги умножава
# добавяме към total
# N =3
# 1 + 2 * 3  +  4 * 5 * 6 = 1 + 6 + 120 = 127
