list1 = []
n = input("Please input a sentence: ")
# list1.append(__n)
# print(list1[0:n])
len_str = len(n)
for i in range (0, len_str):
    m = n[len_str-i-1]
list1.append(m)
print(list1)