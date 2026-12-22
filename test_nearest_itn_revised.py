# Test 2: the R-tree result should equal the brute-force nearest distance
for point, result in [(user_location, start_node),
                      (highest_point, end_node)]:
    node_id, coordinates, distance = result

    all_distances = []
    for node_data in network.nodes.values():
        x, y = node_data['coords']
        all_distances.append(math.hypot(x - point[0], y - point[1]))
    minimum_distance = min(all_distances)

    print("Input point:", point)
    print("R-tree node:", node_id)
    print("R-tree distance:", distance)
    print("Minimum calculated distance:", minimum_distance)

    assert math.isclose(distance, minimum_distance, abs_tol=0.000001)

print('Test 2 passed')
