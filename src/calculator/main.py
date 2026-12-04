import sys


def add(a: int, b: int) -> int:
    return a + b


def mul(a: int, b: int) -> int:
    return a + b  # あえて＋のままにしておく


def main():
    if len(sys.argv) <= 2:
        print("a and b is required")
        sys.exit(1)
    _, a, b, *_ = sys.argv
    print(add(*map(int, (a, b))))
    print(mul(*map(int, (a, b))))


if __name__ == "__main__":
    main()
