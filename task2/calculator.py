"""Модуль калькулятора — исправленная версия (PEP 8 compliant)."""
import math
 
 
def add(x, y):
    """Возвращает сумму двух чисел."""
    return x + y
 
 
def subtract(x, y):   # исправлена опечатка: substract -> subtract
    """Возвращает разность двух чисел."""
    return x - y
 
 
def multiply(x, y):
    """Возвращает произведение двух чисел."""
    return x * y
 
 
def divide(x, y):
    """Возвращает частное; вызывает ValueError при делении на ноль."""
    if y == 0:
        raise ValueError("Делитель не может быть равен нулю")
    return x / y
 
 
def calculate_area(radius):
    """Возвращает площадь круга по радиусу, используя math.pi."""
    return math.pi * radius ** 2
 
 
if __name__ == "__main__":
    print(add(10, 5))
    print(subtract(10, 5))
