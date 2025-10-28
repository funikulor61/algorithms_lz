import random                   #Импорт рандома

count1 = 0                      #Количество сравнений изначально
count2 = 0
if_in1 = True                   #Значения для поиска
if_in2 = True
fl1 = 0                         #Индексы поисков
fl2 = 0

spisok = random.sample(range(1, 1_000), 100) #Создание списка без дубликатов
spisok.sort()                                  #Сортировка списка
print(spisok)                                  #Выводим список
iskomoe = int(input('Выберите искомое число из списка : '))  #вводим искомое число 
for i in range(0, len(spisok)):                    #линейный поиск
    count1 += 1                                     #увеличивает количество сравнений 
    if  spisok[i] == iskomoe:                       #если элемент равен списку
        fl1 = i
        if_in1 = False
        break

                #бинарный поиск
left = 0                        #Левое значение
right = len(spisok)                  #Правое значение
while if_in2:                          #пока if_in2 = True
    for i in range(0, len(spisok) - 1):            
        count2 += 1
        mid = int((left + right) // 2)             #Делим список пополам и получаем середину
        if spisok[mid] == iskomoe:                         #если по середине искомое
            fl2 = mid
            if_in2 = False
            break
        elif spisok[mid] > iskomoe:                          #если искомое левее
            right = mid - 1
        else:                                                #если искомое правее
            left = mid + 1
        if_in2 = False


if if_in1 == False and if_in2 == False:                 #Если есть значение
    print('Индекс элемента: ', fl2, '/', fl1)
    print('Количество сравнений в линейке:', count1)
    print('Количество сравнений в бинарке:', count2)

if if_in1 == True:                                       #если нет значения
    print('Неверное значение')
if if_in2 == True:
    print('Неверное значение')