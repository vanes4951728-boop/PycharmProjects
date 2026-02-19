numbers=[1,4,9,16,25,256]
print("Список:",numbers)

roots=[]
for number in numbers:
    root=number**0.5
    roots.append(root)

print("Список после вычесления корней:",roots)