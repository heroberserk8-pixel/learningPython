def reverse_string(text):
    return text[::-1]


def main():
    user_input = input("Enter a string: ")
    reversed_text = reverse_string(user_input)
    print("Reversed string:", reversed_text)


if __name__ == "__main__":
    main()
