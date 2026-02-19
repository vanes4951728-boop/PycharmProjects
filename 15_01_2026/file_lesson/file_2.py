with open('prod.txt','r',encoding='UTF-8') as file:
    lines=file.readlines()
    print(lines[1])
    for line in lines:
        print(line)

with open('prod_1.txt','w',encoding='utf-8') as file1:
    line='Всем привет!'
    file1.write(line)
    file1.write('QA523')
