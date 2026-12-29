import time
import pytest


@pytest.fixture(scope='class')
def class_time():
    start = time.time()
    print(f'\nКласс тестов запущен: {time.strftime("%H:%M:%S", time.localtime(start))}')
    yield
    end = time.time()
    print(f'\nКласс тестов завершён: {time.strftime("%H:%M:%S", time.localtime(end))}')
    print(f'Общее время выполнения класса: {end - start:.3f} сек.')


@pytest.fixture(scope='function')
def test_time():
    start = time.time()
    yield
    end = time.time()
    print(f'Тест выполнен за {end - start:.4f} сек.')