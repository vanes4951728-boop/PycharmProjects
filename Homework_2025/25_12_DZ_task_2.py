from enum import unique

phones=['890012340500','210-220','404-502','51234047129','+16507811251','210-220','+4(908)273-22-42','51234047129']
print("Список телефонов=",phones)

unique_phones_set=set(phones)

print("Множество=",unique_phones_set)

unique_phones_list=list(unique_phones_set)

print("Список после удаления копий=",unique_phones_list)