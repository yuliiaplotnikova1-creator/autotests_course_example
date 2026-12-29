# Из набора тестов задания task_2 создайте один тест с параметрами, используя @pytest.mark.parametrize
# Промаркируйте 1 параметр из выборки как smokе, а 1 набор данных скипните

import pytest


def all_division(*arg1):

    division = arg1[0]
    for i in arg1[1:]:
        division /= i
    return division

@pytest.mark.parametrize("arg1, expected",[
    pytest.param((100, 2, 5), 10.0, marks=pytest.mark.smoke),
    ((120, 2, 3), 20.0),
    ((-10, 2), -5.0),
    pytest.param((-24, -2, -3), -4.0, marks=pytest.mark.skip(reason='skip')),
])

def test_all_division(arg1, expected):
    assert all_division(*arg1) == expected

@pytest.mark.parametrize("arg1", [
    (10, 0),
    (10, 2, 0),
])
def test_division_by_zero(arg1):
    with pytest.raises(ZeroDivisionError):
        all_division(*arg1)


