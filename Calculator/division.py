def a_division_b(a,b):
    try:
        return a/b
    except ZeroDivisionError as ze:
        print(ze)