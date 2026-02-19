from certifi import contents

with open('names.txt', 'r', encoding='utf-8') as file:
    content=file.read()

names = ['Иван', 'Сергей', 'Николай', 'Михаил', 'Нина', 'Лидия', 'Галина', 'София', 'Петр']

print("Список имен:", names)
print("\nИмена:")
for name in names:
    print(f"  {name}")
