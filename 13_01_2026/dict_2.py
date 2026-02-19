auto={"Company":"BMW","Model":"525","year":"2018",'engine':2.5}
# hash()

import zlib

string_b=b'Hello, world!'

hash_1=zlib.crc32(string_b)
print(hash_1)

# вычисляем индекс элемента
index_1=abs(hash_1)%1000
print(index_1)

# -------------
print(hash(42))
print(hash(5.23))
print(hash(81))
print(hash("Python"))
print(hash((2,3,4)))

try:
    print(hash([1,2,3]))
except TypeError as error:
    print(f'Ошибка! {error}')

# ------------
# криптографическое преобразование
import hashlib
text='Mission Impossible'
print(text.encode())
hash_ob=hashlib.sha256(text.encode())
hex_digest=hash_ob.hexdigest()
print(hex_digest)
# -------------
key_1="Company"
key_2="Company"
key_3='Company1'
# print(key_1.encode())
hash_key=zlib.crc32(key_1.encode())
# print(hash_key)
index_key_1=abs(hash_key)%1000
print(index_key_1)

hash_key_2=zlib.crc32(key_2.encode())
index2=abs(hash_key_2)%1000
print(index2)

hash_3=zlib.crc32(key_3.encode())
index3=abs(hash_3)%1000
print(index3)

str1='aaaaa0.462031558722291'
str2='aaaaa0.0585754039730588'
# print(str1==str2)

# коллизия хеш-функции
print(zlib.crc32(str1.encode()))
print(zlib.crc32(str2.encode()))