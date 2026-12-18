import re

OCTET = r"(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
IPV4_PATTERN = re.compile(rf"^{OCTET}\.{OCTET}\.{OCTET}\.{OCTET}$")


def validate(ip):
    return bool(IPV4_PATTERN.search(ip))


def main():
    print(validate(input("IPv4 Address: ")))


if __name__ == "__main__":
    main()
