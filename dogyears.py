"""
1. The program has to get an input from the user and it has calculate accurately the first two years of human to dog years(1h=10d)
and the rest it has to multiply each year by 4 
2. And also the program has to do the opposite function, it has to take the dog years and convert it to human years, the first (21d=2h)
and the rest of the years it has to be 4 dog years is equals to 1 human years 
"""
try:
    print("1 - Convert Human Years to Dog Years")
    print("2 - Convert Dog Years to Human Years")

    choice = int(input("Choose an option (1 or 2): "))

    if choice == 1:
        human_years = float(input("Enter human years: "))

        if human_years < 0:
            print("Error: Age cannot be negative.")

        elif human_years <= 2:
            dog_years = human_years * 10.5
            print("Dog years:", dog_years)

        else:
            dog_years = 21 + (human_years - 2) * 4
            print("Dog years:", dog_years)

    elif choice == 2:
        dog_years = float(input("Enter dog years: "))

        if dog_years < 0:
            print("Error: Age cannot be negative.")

        elif dog_years <= 21:
            human_years = dog_years / 10.5
            print("Human years:", human_years)

        else:
            human_years = 2 + (dog_years - 21) / 4
            print("Human years:", human_years)

    else:
        print("Error: Please choose only 1 or 2.")

except ValueError:
    print("Error: Please enter only numbers.")

