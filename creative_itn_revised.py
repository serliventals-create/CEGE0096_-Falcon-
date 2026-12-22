"""Creative component: age-adjusted walking speed.

The core tasks assume everyone walks at 5 km/h (Naismith's rule). This
component asks for the user's age, chooses a walking speed for that age
group, and uses it to:

    1. set the search radius for the highest point: the distance the user
       can walk in WALK_TIME_HOURS, capped at the 5 km used in Task 6;
    2. give Task 8 the matching speed in metres per minute, so the route's
       walking time is calculated with the user's own speed.

The code is kept separate from the core tasks, as the brief requires.


"""

# ===========================================================================
# PART 1: Settings
# ---------------------------------------------------------------------------
# AGE_GROUPS lists each age group as (upper age limit, label, speed km/h).
# An age belongs to the first group whose upper limit it is BELOW, e.g.
# age 65 is below 75, so it is in the 60-74 group. Keeping the limits and
# speeds together in one list means a group can never be "missing", and
# every age from 0 to MAX_AGE is covered.
# ===========================================================================

AGE_GROUPS = [
    (18, "Under 18", 4.0),
    (40, "18-39", 5.0),
    (60, "40-59", 4.5),
    (75, "60-74", 4.0),
    (float("inf"), "75+", 3.0),
]

MAX_AGE = 120
MAX_SPEED_KMH = 10          # upper limit for a speed typed in by the user
MAX_RADIUS_M = 5000         # the 5 km search radius required by the brief
WALK_TIME_HOURS = 1         # radius = distance walked in this time


# ===========================================================================
# PART 2: Calculations (no input/print, so they can be tested easily)
# ===========================================================================

def speed_for_age(age):
    """Return (age group label, walking speed in km/h) for an age."""
    for upper_limit, label, speed in AGE_GROUPS:
        if age < upper_limit:
            return label, speed
    raise ValueError(f"No age group found for age {age}.")


def radius_for_speed(speed_kmh):
    """Return the search radius (m): distance walked, capped at 5 km."""
    distance_m = speed_kmh * 1000 * WALK_TIME_HOURS
    return min(distance_m, MAX_RADIUS_M)


def kmh_to_m_per_min(speed_kmh):
    """Convert km/h to metres per minute (the unit used in Task 8)."""
    return speed_kmh * 1000 / 60


# ===========================================================================
# PART 3: Asking the user
# ---------------------------------------------------------------------------
# Each question repeats until the answer is valid, so a typing mistake
# never crashes the program.
# ===========================================================================

def ask_age():
    """Ask for the user's age until a whole number from 0 to 120 is given."""
    while True:
        try:
            age = int(input("Enter your age: ").strip())
        except ValueError:
            print("Please enter your age as a whole number.")
            continue
        if 0 <= age <= MAX_AGE:
            return age
        print(f"Please enter an age between 0 and {MAX_AGE}.")


def ask_custom_speed():
    """Ask for a walking speed above 0 and up to 10 km/h."""
    while True:
        try:
            speed = float(input("Walking speed (km/h): ").strip())
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 < speed <= MAX_SPEED_KMH:
            return speed
        print(f"Enter a speed greater than 0 and up to {MAX_SPEED_KMH}.")


def ask_yes_no(question):
    """Ask a yes/no question until the answer is y or n."""
    while True:
        answer = input(question).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer y or n.")


def get_walking_profile():
    """Ask the user's age and return their walking speed and search radius.

    Returns:
        tuple: (speed_kmh, radius_m) where
            speed_kmh (float): walking speed in km/h;
            radius_m (float): search radius for the highest point, metres.
    """
    age = ask_age()
    group, speed = speed_for_age(age)
    print(f"Age group {group}: assumed walking speed {speed} km/h")

    if ask_yes_no("Use a different speed? (y/n): "):
        speed = ask_custom_speed()

    radius = radius_for_speed(speed)
    print(f"Adjusted search radius: {radius:.0f} metres")
    return speed, radius


# ===========================================================================
# PART 4: Example of connecting to Tasks 6 and 8
# ---------------------------------------------------------------------------
#   speed, radius = get_walking_profile()
#   finder = HighestPointFinder(ELEVATION_PATH, radius=radius)        # Task 6
#   calculator = NaismithCalculator(
#       speed_m_per_min=kmh_to_m_per_min(speed))                     # Task 8
#   network = ITNNetwork(ITN_PATH, ELEVATION_PATH, calculator=calculator)
# ===========================================================================

if __name__ == "__main__":
    print(get_walking_profile())
