# test_calculadora.py
import unittest
import calculadora

class TestCalculadora(unittest.TestCase):
    
    def test_add(self): # Teste 1
        self.assertEqual(calculadora.add(2, 3), 5)
        
    def test_subtract(self): # Teste 2
        self.assertEqual(calculadora.subtract(10, 5), 5)
        
    def test_multiply(self): # Teste 3
        self.assertEqual(calculadora.multiply(3, 4), 12)
        
    def test_divide(self): # Teste 4
        self.assertEqual(calculadora.divide(10, 2), 5.0)
        
    def test_divide_by_zero(self): # Teste 5
        with self.assertRaises(ValueError):
            calculadora.divide(10, 0)

if __name__ == '__main__':
    unittest.main()
