# task_9.

# 1.
sonlar=[1, 2, 3, 4, 5]
print(list(map(lambda x: 3*x, sonlar)))

# 2.
sonlar=[1, 2, 3, 4, 5]
print(list(map(lambda x: x*x, sonlar)))

# 3.
matn=["Ali", "Vali", "Sobir"]
print(list(map(str.upper, matn)))

# 4.
matn=["Ali", "Vali", "Sobir"]
print(list(map(len, matn)))

# 5.
def check(i):
    if i < 0:
        return -i
    return i
sonlar=[1, 2, 3, 4,-1, -2, -3, -4]
print(list(map(check, sonlar)))

# 6.
prices=[12, 15, 20, 30, 40, 100]
print(list(map(lambda x:x+x*15/100, prices)))

# 7.
sonlar=[12, 15, 20, 30, 40, 100]
def check(i):
    if i%2==0:
        return 0
    return i
print(list(map(check, sonlar)))

# 8.
matn=["Ali", "Vali", "Sobir"]
print(list(map(lambda i:i+"!", matn)))

# 9.
sonlar=[1, 2, 3, 4, 5, 6, 7, 8, 9,-2, -4, -5]
print(list(filter(lambda i:i%2==0, sonlar)))


# 10.
sonlar=[1, 2, 3, 4, 5, 6, 7, 8, 9, -2, -4, -5]

print(list(filter(lambda i:i>0, sonlar)))

# 11.
matn=["Ali", "Vali", "Sobir", "sardor", "Bekmurod", "Shahrullo"]

print(list(filter(lambda i:len(i)>5, matn)))

# 12.
sonlar=[12, 15, 20, 30, 40, 100]
print(list(filter(lambda i:i%5==0, sonlar)))

# 13.
matn=["Ali", "Vali", "Sobir", "sardor", "Bekmurod", "Shahrullo", "Akobir "]

print(list(filter(lambda i:i[0]=="A", matn)))

# 14.
sonlar=[1, 2, 3, 4, 5, 6, 7, 8, 9, -2, -4, -5]
print(list(filter(lambda i:i>=0, sonlar)))

# 15.
matn=["Ali", "Vali", "Sobir","python devoloper", "sardor", "Bekmurod", "python", "Shahrullo", "Akobir "]
print(list(filter(lambda i:"python" in i, matn)))










