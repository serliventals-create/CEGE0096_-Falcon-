import sys

def get_user_location():
    easting = float(input("Enter your easting: "))
    northing = float(input("Enter your northing: "))

    if 430000 <= easting <= 465000 and 80000 <= northing <= 95000:
        print("Location is inside the permitted area.")
    else:
        print("This location is outside the permitted area. Exiting...")
        sys.exit()
    return easting, northing

