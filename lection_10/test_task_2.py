# Напишите 5 тестов на функцию all_division. Обязательно должен быть тест деления на ноль.
# Промаркируйте часть тестов. Например, smoke.
# В консоли с помощью pytest сделайте вызов:
# 1) Всех тестов
# 2) Только с маркером smoke
# 3) По маске. Выберите такую маску, чтобы под неё подпадали не все тесты, но больше одного
# Пришлите на проверку файл с тестами и скрины с вызовами и их результаты

import pytest


def all_division(*arg1):

    division = arg1[0]
    for i in arg1[1:]:
        division /= i
    return division

@pytest.mark.smoke
def test_01():
    assert all_division(100, 2, 5) == 10.0

@pytest.mark.smoke
def test_02():
    assert all_division(120, 2, 3) == 20.0

@pytest.mark.smoke
def test_03():
    assert all_division(-10, 2) == -5.0

def test_04():
    assert all_division(-24, -2, -3) == -4.0

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        all_division(10, 0)
