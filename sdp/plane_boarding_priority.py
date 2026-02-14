
# Пътници за самолет са наредени на опашка.
# Обявяват, че вратите се отварят за пътниците с платен пребординг.
# Ако общият брой на пътниците е X, а на тези с пребординг е Y и всеки 10-ти пътник (X-Y) е задържан на контрола за багажа, като времето му за минаване е равно на времето за трима пътника, да се направи програма,която организира движението на пътниците чрез приоритетна опашка, такава която отговаря на въпроса:
# 	1.Кой по ред ще бъде 33-тия пътник от множеството (X-Y), който е минал бординга (т.е. се е качил в самолета)?
# 	2.Кой по ред ще бъде к-тия 10-ти пътник в опашката?
# 	3.Наредете опашката според поредността на качване на пътниците

from collections import deque


# Създаваме трите опашки
preboarding = deque()
normal = deque()
delayed = deque()
X = int(input("Въведи X: "))
Y = int(input("Въведи Y: "))
k = int(input("Въведи k: "))

# Разпределяме пътниците в правилната опашка
for num in range(1,X+1):
    if num <= Y: # дали номера на пътника е по-малък от броят пътници с пребординг
        preboarding.append(num)
    else:

        index = num - Y # пореден номер сред нормалните
        if index % 10 == 0:
            delayed.append(num)
        else:
            normal.append(num)


# Симулираме качването.Това е приоритетна опашка, реализирана с три обикновени опашки.
# Копие на delayed преди да го изпразним
delayed_list = list(delayed)
#  Правим списък, в който записваме реда на качване
boarding_order = []

while preboarding or normal or delayed:
    if preboarding:
        boarding_order.append(preboarding.popleft())
    elif normal:
        boarding_order.append(normal.popleft())
    else:
        boarding_order.append(delayed.popleft())

# 33-тият от (X-Y)
non_pre = [p for p in boarding_order if p > Y]  #  искаме нормалният пътник
thirty_third = non_pre[32]
# подаваме 32 защото пайтън брои елементите от 0, не от 1.


# k-тият 10-ти пътник:

kth = delayed_list[k-1]



print("33-тият пътник от (X-Y) е:", thirty_third)
print(f"{k}-тият 10-ти пътник е:", kth)
print("Ред на качване:", boarding_order)