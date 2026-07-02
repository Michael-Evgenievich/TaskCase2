# Ввод массива: числа через пробел
s = input("Введите элементы массива через пробел: ").strip()
if not s:
    print("Массив пуст.")
else:
    try:
        A = [int(x) for x in s.split()]
    except ValueError:
        print("Ошибка: вводите только целые числа.")
        exit()

n = len(A)
if n < 2:
    print("Сумма: 0 (в массиве меньше 2 элементов)")
    exit()

# Находим значения максимума и минимума
mx = max(A)
mn = min(A)

# Находим ИНДЕКСЫ ПЕРВЫХ вхождений
i_mx = A.index(mx)
i_mn = A.index(mn)

# Определяем левую и правую границу
left = min(i_mx, i_mn)
right = max(i_mx, i_mn)

# Если между ними нет позиций — сумма 0
if right - left <= 1:
    print("Сумма: 0 (между максимумом и минимумом нет элементов)")
else:
    total = 0
    # Проходим только по элементам СТРОГО между границами
    for i in range(left + 1, right):
        if A[i] < 0:
            total += A[i]
    print("Сумма:", total)
