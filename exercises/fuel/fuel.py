while True:
    fraction = input("Fraction:")

    try:
        numerator, denumerator = fraction.split("/")
        numerator = int(numerator)
        denumerator = int(denumerator)
        percentage = numerator/denumerator * 100

        if percentage <= 1:
            print("E")
        elif percentage >= 99:
            print("F")
        else:
            print(f"{percentage:.0f}%")

        break

    except ValueError:
        print("Invalid Input")   
    except ZeroDivisionError:
        print("Invalid Input")
        continue