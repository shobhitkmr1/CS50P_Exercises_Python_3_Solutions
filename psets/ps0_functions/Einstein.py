C = 300000000


def energy(mass):
    return mass * (C ** 2)


def main():
    mass = int(input("m: "))
    print("E:", energy(mass))


if __name__ == "__main__":
    main()
