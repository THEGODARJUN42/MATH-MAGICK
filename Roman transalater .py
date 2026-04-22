
def roman_to_int(romanInput):

    roman = {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}

    result = 0

    for i in range(len(romanInput) - 1):
        if roman[romanInput[i]] < roman[romanInput[i + 1]]:
            result -= roman[romanInput[i]]
        else:
            result += roman[romanInput[i]]
    return result + roman[romanInput[-1]]

roman = input("Enter a Roman numeral: ")

print("The integer value of", roman, "is", roman_to_int(roman))

