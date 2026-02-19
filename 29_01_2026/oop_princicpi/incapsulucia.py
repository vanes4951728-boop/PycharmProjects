# инкапсуляция
# public attribute публичный доступ по умолчанию
# private __attribute-частный доступ(обращение внутри класса)
# protected _attribute -режим доступа
# (к атрибутам и методам может обратиться внутри класса и во всех дочерних)-по факту фиктивный в пайтон

class BancAccount:
    # публичные атрибуты
    # def __init__(self,name,balance,passport):
    #     self.name=name
    #     self.balance=balance
    #     self.passport=passport

    # защищенные атрибуты
    # def __init__(self,name,balance,passport):
    #     self._name=name
    #     self._balance=balance
    #     self._passport=passport

    # частные атрибуты
    def __init__(self,name,balance,passport):
        self.__name=name
        self.__balance=balance
        self.__passport=passport

    def public_methode_print_private_method(self):
        return self.__print_private_data()
    def __print_private_data(self):
        return self.__name,self.__balance,self.__passport

    def print_public_private_data(self):
        return self.__name, self.__balance, self.__passport
    # def print_data(self):
    #     return self.name,self.balance,self.passport

    # def public_print_protected_data(self):
    #     return self._name,self._balance,self._passport
    # def _protected_print_protected_data(self):
    #     return self._name, self._balance, self._passport

account1=BancAccount('ivan',300000,450672451000)

# public
# print(account1.name,account1.balance,account1.passport)
# for data in account1.print_data():
#     print(data, end=' ')
# print()

# protected
# print(account1.public_print_protected_data())
# print(account1._protected_print_protected_data())
# print(account1._name,account1._balance,account1._passport)
# print(dir(account1))
# print(dir(BancAccount))

# private
# print(account1.__name,account1.__balance,account1.__passport)
print(dir(account1))
print(dir(BancAccount))
# print(account1._BancAccount__name,account1._BancAccount__balance,account1._BancAccount__passport)
# print(account1.__print_private_data())
print(account1.print_public_private_data())
print(account1.public_methode_print_private_method())