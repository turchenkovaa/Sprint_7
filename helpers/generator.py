import random
import string

# Генерируем случайную строку из строчных букв английского алфавита заданной длины

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))
