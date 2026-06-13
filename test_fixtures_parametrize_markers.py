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
    
#cal1=calculator() #turn this in fixtures 

@pytest.fixture
def cal1():
    return calculator()
    
# def test_addition():
#     assert cal1.add(2, 3) == 5


# def test_addition(cal1):
#     assert cal1.add(2, 3) == 5

# def test__negative_addition(cal1):
#     assert cal1.add(-2, 3) == 1

# NOW PARAMETERIZE
#alag alag test likhne ki zaroorat nhi ak he ma sab add noraml,add negative,addzero
@pytest.mark.parametrize("a,b,expected",[
     (3,4,7),
     (-5,-5,-10),
     (0,5,5)
])

def test_add(cal1,a,b,expected):
    assert cal1.add(a,b)==expected

# def test_multiply(cal1):
#     assert cal1.multiply(2, 3) == 6

# def test_negative_multiply(cal1):
#     assert cal1.multiply(4, -3) == -12

# NOW PARAMETERIZE
#alag alag test likhne ki zaroorat nhi ak he ma sab add noraml,add negative,addzero
#muliply ko paramerize karege multiply add,neative,zero ak he test ma 

@pytest.mark.parametrize("a,b,expected",[
     (4,5,20),
     (-5,-5,25),
     (0,5,0)
])

def test_multiply(cal1,a,b,expected):
    assert cal1.multiply(a,b)==expected


#markers now ---- two types somke , reggresion
# somke= important/basic case
# reggresion = edge cases like zero division    

@pytest.mark.parametrize("a,b,expected",[
    (5,5,0),
    (-5,-10,5),
    (-10,15,-25),
    (-5,2,-7),
    (-0,-0,0)

])
                                          
@pytest.mark.smoke
def test_subtract(cal1,a,b,expected):
    assert cal1.subtract(a,b)==expected



def test_divide(cal1):
    assert cal1.divide(3, 9) == pytest.approx(0.3333, rel=1e-3)

def test_negative_divide(cal1):
    assert cal1.divide(-2, 9) == -0.2222222222222222

@pytest.mark.regression
@pytest.mark.parametrize("a,b", [
    (5, 0),
    (0, 0),
])
def test_divide_by_zero(cal1, a, b):
    with pytest.raises(ZeroDivisionError):
        cal1.divide(a, b)



