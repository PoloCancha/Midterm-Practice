def print_b_words(filename):
    try:
        with open(filename) as fd:
            for line in fd:
                words = line.split()
                for word in words:
                    if len(word) == 3 and word[0] == "b":
                        print(word)
    except FileNotFoundError:
        print("File not found.")

def get_divisors(num):
    divisors = []
    for i in range(1, num + 1):
        if num % i == 0:
            divisors.append(i)
    return divisors

def get_multiple_of_6():
    while True:
        try:
            num = int(input("Enter a multiple of 6 number: "))
            if num % 6 == 0:
                return num
            else:
                print("That is not a multiple of 6.")
        except ValueError:
            print("Invalid input.")

# Example usage (uncomment to test):
# print_b_words("text.txt")
# print(get_divisors(47))
# print(get_divisors(28))
# print(get_multiple_of_6())
