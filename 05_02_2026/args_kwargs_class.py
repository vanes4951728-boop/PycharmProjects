from tkinter.font import names


class Book:
    def __init__(self,*args,**kwargs):
        attributes=['name','author']
        for item in zip(attributes,args):
            if isinstance(item[1],list) or isinstance(item[1],tuple):
                books=','.join(item[1])
                kwargs[item[0]]=books
            else:
                kwargs[item[0]]=item[1]
        self.name=kwargs.get('name')
        self.author=kwargs.get('author')
    def __repr__(self):
        return f'Book(name={self.name},author={self.author})'

book1=Book('Преступление и наказание',"Достоевский")
print(book1)

book2=Book(name='Финансист',author='Драйзер')
print(book2)
book3=Book("Война и мир",author="Толстой")
print(book3)
book4=Book(('Бесы',"Идиот"),author="Достоевский")
print(book4)
# ----------------------------------
# разбор кода в init
# attributes = ['name', 'author']
#
# args=['Преступление и наказание',"Достоевский"]
# for item in zip(attributes, args):
#     print(item[0],item[1])
#     # kwargs[item[0]] = item[1]