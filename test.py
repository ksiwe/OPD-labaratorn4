import unittest

from app import passwort
class TestStringMethods(unittest.TestCase):
    def test_pasvort(self):
        self.assertEqual(passwort("")[0], "пароль не может быть пустым")
        self.assertEqual(passwort("123")[0], "Слабый пароль")
        self.assertEqual(passwort("123456789")[0], "Средний пароль(добавте символы 123 или символы abc)")
        self.assertEqual(passwort("123456про")[0], "Сильный пароль")
if __name__ == '__main__':
    unittest.main()