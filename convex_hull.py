# For this convex hull edit, Claude was used to review the code, and suggested that the code should be changed
# so that collinear points are handled correctly, and only the farthest point is included in the final convex hull output.
# This ensures that the convex hull is correctly formed and that collinear points do not create unnecesary vertices in the output.

import pandas as pd
from orientation import OrientationCheck
from plotter import Plotter

def squared_distance(a, b):
    """Return the squared distance between two (id, x, y) points."""
    return (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2

SHOW_PLOT = False # Set this to true to enable plotting of the convex hull and points

# Load the input points from input.csv
df = pd.read_csv("input.csv")

points = []

for _,point in df.iterrows():
    points.append((int(point['id']),point['x'], point['y']))


# Find the leftmost point to start the Gift Wrapping algorithm
leftmost = min(points, key=lambda p: (p[1], p[2]))

hull = []

point_on_hull = leftmost

# Continue to find the next point on the hull outline until we return to the starting (leftmost) point
while True:

# Add the current point to the hull list
    hull.append(point_on_hull)

# Initialise a candidate endpoint for the next point on the hull
    endpoint = points[0]

# Search all the points to find the one that is most anti-clockwise, relative to the current hull point
    for candidate in points:

        if endpoint == point_on_hull:
            endpoint = candidate

        elif OrientationCheck.orientation(
            point_on_hull[1:],
            endpoint[1:],
            candidate[1:]) == -1:

            endpoint = candidate

        elif OrientationCheck.orientation(point_on_hull[1:], endpoint[1:], candidate[1:]) == 0:
            if squared_distance(point_on_hull, candidate) > squared_distance(point_on_hull, endpoint):
                endpoint = candidate
        # The above condition ensures that if multiple points are collinear, we choose the farthest one to ensure that only hull corners are included in the final output


    point_on_hull = endpoint

# Convex hull is complete when we return to the starting (leftmost) point
    if endpoint == leftmost:
        break

# Write the convex hull points to output.csv in the specified format, while preserving their original identifiers from input.csv
output_rows = []

for point in hull:
    output_rows.append({
        "id": point[0],
        "x": point[1],
        "y": point[2]
    })

# Save the hull points to output.csv
output_df = pd.DataFrame(output_rows)
output_df.to_csv("output.csv", index=False)

print("Convex hull points have been saved to output.csv")

# Visualisation of the hull points using the Plotter class from plotter.py
if SHOW_PLOT:
    plotter = Plotter([p[1:] for p in points], [p[1:] for p in hull])
    plotter.plot()