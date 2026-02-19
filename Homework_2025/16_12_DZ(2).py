m=int(input("Введите первое число (m): "))
n=int(input("Введите второе число (n): "))

m_original=m
n_original=n

while m !=n:
    if m>n:
        m=m-n
    else:
        n=n-m
print(f"Наибольший общий делитель({m_original},{n_original})={m}")
