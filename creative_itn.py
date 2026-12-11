#Creative component: age adjusted walking speed

age_speeds = {'Under 18': 4.0, '18-39': 5.0, '40-59': 4.5, '75+':3.0}

def get_walking_profile():
    """Ask the user's age and calculate a search radius."""

    while True:
        try:
            age = int(input("Enter your age: "))
            if age < 0 or age > 120:
                print("Please enter a valid age.")
                continue
            break
        except ValueError:
            print("Please enter your age as a whole number.")

    if age < 18:
        speed = age_speeds["Under 18"]
    elif age < 40:
        speed = age_speeds["18-39"]
    elif age < 60:
        speed = age_speeds["40-59"]
    elif age < 75:
        speed = age_speeds["60-74"]
    else:
        speed = age_speeds["75+"]

    print("Assumed walking speed:", speed, "km/h")


    choice = input("Use a different speed? (y/n): ")

    if choice.lower() == "y":
        while True:
            try:
                speed = float(input("Walking speed (km/h): "))
                if 0 < speed <= 10:
                    break
                print("Enter a speed greater than 0 and up to 10.")
            except ValueError:
                print("Please enter a number.")


    distance = speed * 1000
    radius = min(distance, 5000)
    print("Adjusted search radius:", radius, "metres")

    return speed, radius