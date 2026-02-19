word='Hello'
print(word[4])
try:
    print(word[5])
except IndexError:
    print('индекс за пределами длинны списка')

# word[0]='M'
# print(word)

l1=list(word)
# print(l1)
l1[0]='M'
# print(l1)
word=''.join(l1)
print(word)

word1='Hello World !'
print(len(word1))
my_list1=word1.split()
# print(my_list1)
my_list1[1]='QA523'
word1=' '.join(my_list1)
print(word1)

