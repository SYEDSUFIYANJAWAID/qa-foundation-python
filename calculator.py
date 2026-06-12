import pytest
class calculator:
    def add(self,a,b):
        return a+b
     
    def subtract(self,a,b):
        return a-b

    def multiply(self,a,b):
        return a*b

    def divide(self,a,b):
        return a/b

    
     
cal1=calculator()
    
def test_addition():
    assert cal1.add(2, 3) == 5

def test__negative_addition():
    assert cal1.add(-2, 3) == 1

def test_subtract():
    assert cal1.subtract(2, 3) == -1

def test_negative_subtract():
    assert cal1.subtract(-2, 3) == -5

def test_multiply():
    assert cal1.multiply(2, 3) == 6

def test_negative_multiply():
    assert cal1.multiply(4, -3) == -12

def test_divide():
    assert cal1.divide(3, 9) == pytest.approx(0.3333, rel=1e-3)

# 1e-3 kya hota hai?
# Scientific notation me:
# 1e-3 = 0.001
# Ya:
# 10^-3 = 0.001
# Pytest me kyun use karte hain?
# Floating point calculations exact nahi hoti.
def test_negative_divide():
    assert cal1.divide(-2, 9) == -0.2222222222222222


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        cal1.divide(5, 0)

 # pytest.raises() — matlab "ye error expected hai, aana chahiye"

