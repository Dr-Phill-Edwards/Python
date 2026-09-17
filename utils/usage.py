import sys

def Usage(count: int, message: str) -> None:
    if len(sys.argv) != count:
        print(f"Usage: {sys.argv[0]} {message}")
        exit(1)