# Создайте класс с тестами и напишите фикстуры в conftest.py:
# 1) Фикстуру для класса и используйте её. Например, печать времени начала выполнения класса с тестами и окончания
# 2) Фикстуру для конкретного теста и используйте её не для всех тестов. Например, время выполнения теста.

import pytest


@pytest.mark.usefixtures('class_time')
class TestAllDivision:

    def test_positive(self):
        assert 100 / 2 / 5 == 10.0

    def test_negative(self):
        assert -10 / 2 == -5.0

    def test_with_time(self, test_time):
        assert 120 / 2 / 3 == 20.0

    def test_zero_division(self):
        with pytest.raises(ZeroDivisionError):
            10 / 0




