from collections import deque
from tabulate import tabulate


def is_palindrome(s: str) -> bool:
    cleaned = s.lower().replace(" ", "")
    dq = deque(cleaned)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False

    return True


if __name__ == "__main__":
    tests = ["Пилип", "Ліл", "А роза упала на лапу Азора", "привіт", "", "а", "Корок", "Пайтон"]

    rows = [[text, is_palindrome(text)] for text in tests]
    print(tabulate(rows, headers=["Рядок", "Паліндром"], tablefmt="grid"))
