import unittest

from GS import GlassnyeSlova

class TestGlassnyeSlova(unittest.TestCase):
    def setUp(self):
        self.gs1=GlassnyeSlova()
        print('Начало теста')

    def test_glassnye_slova(self):
        string1='Особенно хорошо отдыхать на юге не осенью'
        gl=['особенно', 'отдыхать', 'юге', 'осенью']
        self.assertEqual(self.gs1.gs(string1),gl)
    def test_gs_2(self):
        s1='Как ваши дела, осенняя погода не очень хороша'
        result=['осенняя',"очень"]
        self.assertEqual(self.gs1.gs(s1),result)
    def tearDown(self):
        print('Конец теста')

if __name__=='__main__':
    unittest.main()