"""Task 5 - lambda, map, filter, reduce."""

import re
from datetime import datetime
from functools import reduce

PEOPLE = [
    {"name": "Arjun", "age": 22},
    {"name": "Meera", "age": 17},
    {"name": "Rahul", "age": 35},
    {"name": "Divya", "age": 15},
    {"name": "Kiran", "age": 28},
]


def adult_names(people):
    """Part 1: keep adults with filter and pull out names with map."""
    adults = filter(lambda person: person["age"] >= 18, people)
    return list(map(lambda person: person["name"], adults))


def product_of_numbers(numbers):
    """Part 2: multiply every number using reduce and a lambda."""
    return reduce(lambda first, second: first * second, numbers, 1)


def squares_of_evens(numbers):
    """Part 3: list comprehension that uses a lambda to test for even values."""
    return [number ** 2 for number in filter(lambda value: value % 2 == 0, numbers)]


def is_number(text):
    """Part 4: say whether a string is a whole or decimal number."""
    return any(
        map(
            lambda value: bool(re.fullmatch(r"-?\d+(\.\d+)?", value.strip())),
            [text],
        )
    )


def extract_date_parts(date_value):
    """Part 5: return (year, month, day) using a lambda."""
    return next(
        map(
            lambda value: (value.year, value.month, value.day),
            [date_value],
        )
    )


def fibonacci(count):
    """Part 6: return the first count Fibonacci numbers using reduce."""
    if count <= 0:
        return []
    if count == 1:
        return [0]

    return reduce(
        lambda series, _: series + [series[-1] + series[-2]],
        range(count - 2),
        [0, 1],
    )


def main():
    """Print the result of each part with two or more inputs."""
    print("Part 1 - Adults and their names")
    print(f"Input: {PEOPLE}")
    print(f"Adult names: {adult_names(PEOPLE)}")
    second_people = [{"name": "Ravi", "age": 16}, {"name": "Anu", "age": 30}]
    print(f"Second input: {second_people}")
    print(f"Adult names: {adult_names(second_people)}")

    print("\nPart 2 - Product of numbers")
    for numbers in ([2, 3, 4], [5, 10, 2]):
        print(f"Input: {numbers}, product: {product_of_numbers(numbers)}")

    print("\nPart 3 - Squares of even numbers")
    for numbers in ([1, 2, 3, 4, 5, 6], [10, 15, 22, 7]):
        print(f"Input: {numbers}, squares of evens: {squares_of_evens(numbers)}")

    print("\nPart 4 - Check whether a string is a number")
    for value in ("12", "3.5", "-7", "abc", " 42 "):
        print(f"Input: {value!r}, is number: {is_number(value)}")

    print("\nPart 5 - Extract date information")
    for date_value in (datetime(2026, 12, 14), datetime(2024, 1, 5)):
        print(f"Input: {date_value.date()}, year/month/day: {extract_date_parts(date_value)}")

    print("\nPart 6 - Fibonacci series")
    for count in (5, 10):
        print(f"First {count} terms: {fibonacci(count)}")


if __name__ == "__main__":
    main()
