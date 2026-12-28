# Напишите генератор generate_random_name(), используя модуль random,
# который генерирует два слова из латинских букв от 1 до 15 символов, разделенных пробелами
# Например при исполнении следующего кода:
# gen = generate_random_name()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))
#
# Выводится:
# tahxmckzexgdyt ocapwy
# dxqebbukr jg
# aym jpvezfqexlv
# iuy qnikkgxvxfxtxv

import random
def generate_random_name():
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for i in range(count):
        len1 = random.randint(1, 15)
        word1 = ''.join(random.choice(letters) for i in range(len1))

        len2 = random.randint(1, 15)
        word2 = ''.join(random.choice(letters) for i in range(len2))

        yield f"{word1} {word2}"

# Здесь пишем код
