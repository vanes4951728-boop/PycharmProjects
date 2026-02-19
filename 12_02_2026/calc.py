# def add(a,b):
#     return a+b,a-b
def add(a,b):
    return a+b
def divide(a,b):
    if b==0:
        raise  ZeroDivisionError('Делить на ноль нельзя')
    return a/b
def func_eq(a,b):
    return a==b

# print(add(6,8))
import unittest

class TestMathOperations(unittest.TestCase):
    # def test_add(self):
    #     self.assertEqual(add(2,4)[0],6)
    #     self.assertEqual(add(3,5)[0],8)
    def setUp(self):
        print('Начало теста')
    def test_add(self):
        print("Тест на проверку суммирования")
        self.assertEqual(add(2,4),6)
        self.assertEqual(add(3,5),9)
    def test_divide_by_zero(self):
        print("Тест на проверку вызова исключения ")
        with self.assertRaises(ZeroDivisionError):
            divide(5,0)
    def test_divide(self):
        print("Тест проверки деления")
        self.assertEqual(divide(10,2),5)
        self.assertAlmostEqual(divide(1,3),0.333,places=2)
    def test_func_true(self):
        self.assertTrue(func_eq(6,6))
    def test_func_false(self):
        self.assertFalse(func_eq(6,7))
    def test_in(self):
        self.assertIn(5,[1,2,3,4,5])
    def tearDown(self):
        print('Конец теста')



if __name__=='__main__':
    unittest.main()