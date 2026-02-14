

def partition(arr,low,high):
    # Сложност O(nlogn)
    pivot = arr[high]  # опорният елемент, около който ще разделим масива
    i = low -1
    #  подготвя индекс за елементите по -малки или равни на pivot

# pivot  е стойността на последния индекс от подмасива
    # Връща индекса, на който pivot-ът е поставен след разделянето.
# i = low - 1 # това е границата на зоната с елементи <= pivot

    for j in range(low,high):
        if arr[j] <=pivot:
            i+= 1
            arr[i],arr[j] = arr[j],arr[i]
    arr[i+1],arr[high] = arr[high],arr[i+1]
    return i + 1


# Разменяме следващата позиция след малките елементи (i+1) с pivot-а (arr[high]),
# защото pivot трябва да застане точно между малките и големите елементи.
# pivot = последният елемент
# i = индексът на последния елемент, който е ≤ pivot
# j = обхожда масива

def quick_sort(arr,low,high):
    if low< high:
        pri  = partition(arr,low,high)  # функцията връща индекса на който пивота е поставен след разедлянето
        quick_sort(arr,low,pri-1)
        quick_sort(arr,pri +1,high)

arr = [8,3,1,7,0,10,2]
quick_sort(arr,0,len(arr)-1)
print(arr)

