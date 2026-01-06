from api import get_age
from utils import format_result

def main():
    name = input("Enter name: ")

    data = get_age(name)

    if data is None:
        print("API error.")
        return

    result = format_result(data)
    print(result)

main()