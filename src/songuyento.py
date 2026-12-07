import math


def la_so_nguyen_to(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def main():
    n = int(input("Nhap mot so nguyen: "))
    if la_so_nguyen_to(n):
        print(n, "la so nguyen to")
    else:
        print(n, "khong la so nguyen to")


if __name__ == "__main__":
    main()
