import pytest
from calculator import Calculator

@pytest.mark.parametrize('num1,num2,result',[(4,5,9),(-6,-10,-16),(-6,6,0),(5.6, 4.3, 9.9),(10,0,10)])
def test_sum_positive_nums(num1, num2, result):
    calculator = Calculator()
    res = calculator.sum(num1, num2)
    assert res == pytest.approx(result)

def test_div_positive():
    calculator = Calculator()
    res = calculator.div(10,2)
    assert res == 5

def test_div_by_zero():
    calculator = Calculator()
    with pytest.raises(ZeroDivisionError):
        calculator.div(10,0)

@pytest.mark.parametrize('nums,result',[([],0), ((1,2,3,4,5,6,7,8,9,5),5)])
def test_avg_list(nums, result):
    calculator = Calculator()
    res = calculator.avg(nums)
    assert res == result

