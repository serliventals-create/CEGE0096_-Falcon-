# Individual Diary

Name: Liu Chi Kwan Eric

Student number: 26222131

Branch: `c_liu_26222131`

Copy this file as
`individual_diary_c_liu_26222131.md` in `diaries/`.

## Week 4 — Preparation and Familiarisation

### My Contributions

Attended the group's first coursework meeting on 20/10/2026, where we went through the eight core tasks, the marking scheme and the list of permitted packages (matplotlib, numpy, pandas, pyproj, shapely, geopandas, rasterio, Rtree, NetworkX).\
Agreed my responsibilities with the group: Task 6: Highest Point Identification and Task 8 — Shortest path using Naismith's rule (15 marks in total).\
Helped map out the dependencies between tasks.
- Task 6 needs the validated user location from Task 1. Its output, the highest point, is used by Task 7 (the nearest ITN node to the highest point) and by Task 5 (plotting the highest point marker).
- Task 8 needs the two ITN nodes found in Task 7 and the elevation raster. Its output, the route, is used by Task 5 (plotting the route line).

Proposed simple interfaces so we can develop in parallel. Proposed simple interfaces so we can develop in parallel and integrate later:
- Task 6 takes the user's (easting, northing) and returns the highest point as (easting, northing, elevation).
- Task 8 takes the start and end ITN node IDs and returns an ordered list of node IDs, a shapely LineString of the route and the estimated walking time.

Created my individual branch c_liu_26222131 in the group repository and added this diary file to the diaries/ folder.\
Read the template code (main.py, point.py, convex_hull.py, plotter.py) to understand the expected structure, and looked through the provided data (the ITN JSON file and the elevation raster) to see their format and coordinate system.\
Practised the Git workflow in a separate test repository: creating branches, committing, pushing, opening a pull request, merging, and resolving a small merge conflict that I created on purpose.


### Challenges and Learning

I had little previous experience of working with Git in a team. At first, switching branches and keeping my branch up to date with main was confusing. Practising in a test repository helped. I learned to run git pull origin main before starting work and to commit small, clearly described changes.\
My two tasks sit at different points in the workflow, and Task 8 cannot run for real until Task 7 is finished. We decided that each member will start with mock inputs: for Task 8, I will use fixed start and end nodes taken by hand from the ITN data, and switch to the real Task 7 output during integration.\
For Task 6, I learned that reading the whole elevation raster may cause memory problems. Using a rasterio window to read only the area around the user, and then masking the cells outside a 5 km circular buffer, should solve this. I still need to work out how to convert the row and column of the maximum cell back into British National Grid coordinates.\
For Task 8, I reviewed Naismith's rule (walking at 5 km/h, plus 1 minute for every 10 m of ascent, with no extra time for descent). The main difficulty will be that ascent depends on the direction of travel, so a road link needs a different weight in each direction. I think a directed graph in NetworkX can handle this.


### Relevant Commits

Add individual diary for Week 4\
Compile the group diary and upload to github\
No code commits this week, as agreed for the preparation week.


### Plans for Next Week

Task 6: read the elevation raster with a rasterio window around a test point, apply a 5 km circular mask and return the coordinates and elevation of the highest cell. Check the result visually by plotting it.\
Task 8: build a NetworkX graph from the ITN road links and first calculate a simple shortest path by distance. Then add Naismith's rule weights by sampling elevation along each link, using (439619, 85800) as the test starting point.\
Agree with the Task 7 member on the exact node ID format, and with the Task 5 member on how the route will be passed to the map.\
Commit my progress to my branch and update this diary before the next deadline.


## Week 5 — Coursework Development
 
*Date: [7 Nov 2026]*
 
### My Contributions
 
- Started implementing **Task 6 — Highest Point Identification**, following the
  plan from last week. As we agreed, I focused on Task 6 first because Task 7
  (Winnie and Serena) needs the highest point as an input, so finishing it early
  unblocks their work.
- Inspected the elevation raster from Material.zip with rasterio. I printed its
  coordinate system (`src.crs`), cell size (`src.res`) and extent
  (`src.bounds`) and confirmed that it uses British National Grid (EPSG:27700)
  with [CELL SIZE] m cells, which matches the user coordinates from Task 1.
- Created a `HighestPointFinder` class in `[highest_point.py]` with a `find(x, y)`
  method that returns `(easting, northing, elevation)`, matching the interface
  the group agreed in Week 4. The method:
  1. converts the corners of a 10 km × 10 km square around the user into row and
     column indices with `src.index()`, and reads only that part of the raster
     using a rasterio `Window` (to avoid loading the whole raster into memory);
  2. calculates the coordinates of every cell centre from the window transform
     and masks all cells more than 5 km from the user, so the search area is a
     circle rather than a square;
  3. finds the highest remaining cell with `argmax()` and converts its row and
     column back into British National Grid coordinates.
- Tested the method with the suggested test point (439619, 85800), which gave a
  highest point at [EASTING, NORTHING] with an elevation of [ELEVATION] m. I also
  plotted the masked elevation array with matplotlib to check that the search
  area is a circle and that the result sits on the highest area inside it.
- Added docstrings and comments to the class and checked the code against PEP8.

### Challenges and Learning
 
- **Coordinates vs. array positions**: at first I mixed up `(row, col)` with
  `(x, y)`. I learned that rows increase southwards, so the transform's `e` value
  (cell height) is negative and the top of the window is `y + 5000`, not
  `y − 5000`. Getting this wrong placed the window in the wrong area.
- **Square vs. circle**: reading a window gives a square, but the brief asks for
  a 5 km radius. Masking cells by their distance from the user (using
  `np.hypot`) solved this without needing a loop over every cell.
- **No-data cells**: some cells (for example, over the sea) contain a no-data
  value. Reading the raster with `masked=True` makes numpy ignore these cells, so
  they are never chosen as the highest point.
- **Ties**: if several cells share the same maximum value, `argmax()` returns the
  first one. I decided this is acceptable and documented it in the docstring.
- I learned how a rasterio window and its transform work together, and how numpy
  masked arrays can replace loops for this kind of analysis.
### Relevant Commits
 
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/highest_point.py)
  — Add HighestPointFinder class to read elevation within a window (Task 6)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/highest_point.py)
  — Mask cells outside 5 km radius and return highest point (Task 6)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 5 individual diary entry
### Plans for Next Week
 
- Test Task 6 with more user locations, including points near the edge of the
  allowed box and near the coast, and fix any problems.
- Share the Task 6 output with Winnie and Serena so they can use the real
  highest point for Task 7, and with Winnie for plotting the marker in Task 5.
- Open a pull request to merge Task 6 into `main` after a group member has
  reviewed it.
- Start Task 8: read the ITN JSON file, understand its structure (nodes, road
  links and their coordinates) and build a first NetworkX graph. I plan to get a
  simple shortest-distance route working first, then add Naismith's rule weights.
- Continue committing weekly and update this diary, including during Reading Week.


## Week 6 — Reading Week

*Date: [14 Nov 2026]*

### My Contributions

- Completed a **first full draft of Task 6 — Highest Point Identification**.
  The `HighestPointFinder` class now runs from start to finish: it takes the
  user's `(easting, northing)`, reads only the area around the user, masks cells
  outside the 5 km radius and returns the highest point as
  `(easting, northing, elevation)`.
- Tested the draft with several user locations, not just the suggested test
  point (439619, 85800):
  - points in the middle of the island;
  - points close to the edge of the allowed box from Task 1;
  - points near the coast, where part of the 5 km circle falls over the sea.

  In each case I plotted the masked elevation and the result to check that the
  highest point lies inside the circle and on the highest ground.
- Made the class easier to reuse and test: the raster path and radius are set
  when the object is created (default radius 5000 m), and the elevation data is
  kept as a private attribute in line with the group's OOP guidelines.
- Added error handling for cases where no valid elevation cells are found inside
  the circle, so the program gives a clear message instead of crashing.
- Improved the docstrings and comments and checked the code against PEP8.
- Shared the output format and a sample result with Winnie and Serena so they
  can test Task 7 with a real highest point instead of mock data.

### Challenges and Learning

- **Coastal locations**: near the coast, many cells in the circle are no-data
  (sea). I checked that the masked array ignores these cells, so the highest
  point is always on land. This confirmed that reading the raster with
  `masked=True` was the right decision.
- **Edge of the raster**: for points close to the edge of the allowed box, I
  checked that the 10 km window still fits inside the raster. Because Task 1
  only accepts points at least 5 km from the raster edge, the window never goes
  outside the data, which shows why Task 1 uses that box.
- **Checking correctness**: it is hard to tell whether the highest point is
  correct just from the numbers. Plotting the elevation with the circle and the
  result on top made it much easier to check and to find mistakes.
- Reading Week gave me time to review my Week 5 code. I simplified some steps
  and learned that writing small test cases makes it easier to change code
  without breaking it.

### Relevant Commits

- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/highest_point.py)
  — Complete first draft of HighestPointFinder (Task 6)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/highest_point.py)
  — Add error handling when no valid elevation cells are found (Task 6)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/highest_point.py)
  — Improve docstrings and PEP8 formatting for Task 6
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 6 individual diary entry

### Plans for Next Week

- Ask a group member (most probably Winnie or Tim) to review the Task 6 code, then open a pull request to
  merge it into `main`.
- Work with Tim to connect Task 1 (user input) to Task 6, so the highest point
  is found from the real user location in `main.py`.
- Start Task 8: read the ITN JSON file, understand its structure (nodes, road
  links and their coordinates) and build a first NetworkX graph.
- Get a simple shortest-distance route working first, using mock start and end
  nodes until Task 7 is ready, then begin adding Naismith's rule weights.
- Continue committing weekly and update this diary.


## Week 7 — Coursework Development

*Date: [21 Nov 2026]*

### My Contributions

- **Completed Task 6 — Highest Point Identification.**
  - Finalised `highest_point.py`. The `HighestPointFinder` class has two public
    methods:
    - `find_highest_point(x, y)` returns `(easting, northing, elevation)` in
      the format agreed with the group;
    - `get_elevation_in_radius(x, y)` returns the masked elevation inside the
      5 km circle and its extent, so Winnie can plot the elevation inside the
      buffer for Task 5.
  - Added a check for invalid search radii, and clipped the reading window to
    the raster so the code also works for points close to the raster edge.
  - Ran the final version on the real elevation raster with the test point
    (439619, 85800). The highest point is at [EASTING, NORTHING] with an
    elevation of [ELEVATION] m, which matches the highest area in my plot.
  - [A group member] reviewed the code, and I merged it into `main` through a
    pull request.
  - As required by the brief, I added a GenAI declaration at the top of the
    file, because I used GenAI (Claude) to help develop the structure of the
    module. I then tested and adapted the code myself.
- **Started Task 8 — Shortest Path using Naismith's rule.**
  - Opened the ITN JSON file and studied its structure: `roadnodes` store each
    node's coordinates, and `roadlinks` store each road's start node, end
    node, length and the list of vertices along the road.
  - Started `shortest_path.py` with a `NaismithCalculator` class that
    calculates walking time: distance at 5 km/h, plus 1 minute for every 10 m
    of ascent (downhill adds no time).
  - Began building the network as a NetworkX directed graph (`DiGraph`), with
    one edge in each direction for every road link.
  - Got a first shortest-distance route working between two hand-picked test
    nodes, as a fallback version before adding the Naismith weights.

### Challenges and Learning

- **Finishing Task 6**: testing with the real raster showed that a point close
  to the raster edge could make the reading window extend past the data.
  Task 1 should stop this from happening, but I clipped the window to the
  raster as well, so Task 6 does not depend completely on another task being
  correct.
- **Why Task 8 needs a directed graph**: Naismith's rule only adds time for
  going uphill. A road that climbs from A to B is slower in that direction
  than from B to A, so one weight per road is not enough. I learned that a
  directed graph solves this by storing a separate edge, and a separate
  walking time, for each direction.
- **Understanding the ITN data**: at first I did not know how the nodes and
  links were connected. Printing a few entries from the JSON file helped me
  see that each link refers to its start and end nodes by id, which is
  exactly what NetworkX needs to build the graph.
- **Working without Task 7**: Task 8 needs the nearest nodes from Task 7,
  which is not finished yet. I picked start and end nodes by hand for
  testing, so I can develop Task 8 now and connect it to Task 7 later.

### Relevant Commits

- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/highest_point.py)
  — Finalise HighestPointFinder and add get_elevation_in_radius (Task 6)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/main/main.py)
  — Merge Task 6 into main
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path_1-2.py)
  — Add NaismithCalculator class (Task 8)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path_1-2.py)
  — Build directed ITN graph and first shortest-distance route (Task 8)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 7 individual diary entry

### Plans for Next Week

- Task 8: sample the elevation at every vertex of each road link and use it
  to calculate the climb and Naismith walking time in each direction.
- Use NetworkX's Dijkstra algorithm with the walking time as the weight, and
  compare the result with the shortest-distance route.
- Join the road vertices along the route into a shapely `LineString`, so
  Winnie can draw the route on the map for Task 5.
- Test Task 8 with small, hand-made networks where the correct answer is
  known (for example, a short road over a hill and a longer flat detour).
- Agree the node id format with Winnie and Serena, and replace my test nodes
  with their Task 7 output once it is ready.
- Continue committing weekly and update this diary.

## Week 8 — Coursework Development

*Date: [27 Nov 2026]*

### My Contributions

- **Completed Parts 1–4 of Task 8 — Shortest Path using Naismith's rule**
  (`shortest_path.py`):
  - **Part 1 – Constants**: defined the two values in Naismith's rule as named
    constants: walking speed (5 km/h = about 83.3 m per minute) and the
    climbing penalty (1 minute per 10 m of ascent).
  - **Part 2 – `NaismithCalculator`**: finished the class. `ascent()` adds up
    only the uphill changes in height along a road and ignores missing
    values, and `walking_time()` returns flat walking time plus the extra
    time for climbing.
  - **Part 3 – `ITNNetwork`**: finished building the directed graph. The
    elevation of every vertex of every road link is sampled from the raster
    in a single pass with `rasterio.sample`, and each road becomes two edges
    (one per direction), each with its own length, climb and Naismith walking
    time.
  - **Part 4 – `RoutePlanner`**: finds the quickest route with NetworkX's
    Dijkstra algorithm, using walking time as the weight. It returns the
    agreed output: the list of node ids, the route as a shapely `LineString`
    and the total walking time in minutes. It can also find the
    shortest-distance route (`weight="length"`) for comparison, and
    `route_summary()` gives the total distance, climb and time.
- **Tested Parts 1–4 with small hand-made networks** where the correct answer
  is known:
  - a climb of 10 → 15 → 12 → 20 m gives 13 m of ascent (the 3 m drop is
    ignored);
  - on a road that climbs 100 m, the uphill direction takes 10 minutes longer
    than the downhill direction;
  - with a 1 km road over a 200 m hill and a flat 1.28 km detour, the
    Naismith route takes the detour (about 15 minutes instead of 32), while
    the shortest-distance route goes over the hill;
  - the route `LineString` joins the road vertices in the correct order, and
    clear errors are raised for unknown nodes or when no route exists.
- Added explanatory comments before each part of the code, and docstrings for
  every class and method, so that readers can follow the code easily.
- **Started Part 5 — testing helper and manual test**: began writing a
  temporary nearest-node helper and a manual test that runs the whole chain
  for the test point (439619, 85800): user location → highest point (Task 6)
  → nearest nodes → quickest route (Task 8).

### Challenges and Learning

- **Speed of elevation sampling**: opening the raster once for every road link
  was very slow. Collecting all vertices into one list, sampling them in one
  pass and then splitting the results back per link made building the graph
  much faster.
- **Direction of travel**: I learned that reversing the list of heights for
  the backward edge automatically turns uphill into downhill, so the same
  `ascent()` method gives the correct climb in both directions.
- **Building the route line**: the list of nodes only gives the junctions, but
  roads bend between them. I stored each edge's vertices in its own direction
  and joined them end to end, skipping the repeated vertex where two edges
  meet.
- **Duplicate links**: some pairs of nodes are joined by more than one road
  link. Because a `DiGraph` can only hold one edge per direction between two
  nodes, I kept the quicker link, which is the one a walker would choose.
- **Testing with known answers**: building tiny networks where I could work
  out the correct route by hand gave me confidence that the code is correct
  before running it on the full ITN data.

### Relevant Commits

- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path_1-4.py)
  — Sample elevation along road links and add Naismith weights (Task 8)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path_1-4.py)
  — Add RoutePlanner with Dijkstra route and LineString output (Task 8)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path_1-4.py)
  — Add explanatory comments and docstrings to Task 8
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path_1-4.py)
  — Start manual test for Task 8 (Part 5)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 8 individual diary entry

### Plans for Next Week

- Finish Part 5 and run the full chain on the real ITN and elevation data with
  the test point (439619, 85800), checking that the route and walking time
  look sensible on a map.
- Compare the Naismith route with the shortest-distance route for the test
  point, and record the difference.
- Replace the temporary nearest-node helper with Winnie and Serena's Task 7

  ## Week 9 — Coursework Development

*Date: [4 Dec 2026]*

### My Contributions

- **Completed Task 8 — Shortest Path using Naismith's rule** by finishing
  Part 5 of `shortest_path.py`:
  - Finished the manual test, which runs the whole chain for the test point
    (439619, 85800): user location → highest point (Task 6) → nearest ITN
    nodes → quickest route (Task 8).
  - Ran it on the real ITN and elevation data. The quickest route has
    [N] nodes, is [X.XX] km long with [N] m of climb, and takes about
    [N] minutes on foot. The shortest-distance route would take about
    [N] minutes.
  - [Replaced the temporary nearest-node helper with Winnie and Serena's
    Task 7 code, and checked that the node ids match the ITN data.]
  - Tim reviewed Task 8, and I merged it into `main` through a
    pull request.
- **Took on two new responsibilities for the rest of the project**:
  - **Integrating `main.py`**: connecting all the tasks into one program, so
    that running `main.py` takes the user's location and produces the final
    map with the route.
  - **Testing**: testing the integrated program as a whole, not just each
    task on its own.

### Challenges and Learning

- **Running on the full dataset**: the hand-made test networks were small,
  but the real ITN network is much larger. Sampling all the road vertices in
  one pass kept the graph building fast enough on the full data.
- **Checking the result is sensible**: it is hard to tell from numbers alone
  whether a route is correct. Comparing the Naismith route with the
  shortest-distance route helped: the Naismith route should be the same or
  avoid steep climbs, and should never take longer.
- **Connecting to Task 7**: Task 8 depends on the node ids returned by Task 7.
  Agreeing the id format early in Week 4 made this connection
  straightforward.
- **Seeing the whole program**: finishing Task 8 means every core task now
  works on its own. I learned that integration needs its own planning: each
  task must use the agreed inputs and outputs, otherwise they will not fit
  together in `main.py`.
- **Using GenAI responsibly**: I used GenAI to help structure the code and
  comments, and checked my understanding by running the code on the real data
  and checking the results. The use is declared at the top of the file.

### Relevant Commits

- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/shortest_path.py)
  — Complete manual test and run Task 8 on real data (Part 5)
- [`<hash>`](https://github.com/[OWNER]/CEGE0096_[GROUPNAME]/commit/<hash>)
  — Connect Task 8 to Task 7 nearest-node code
- [`<hash>`](https://github.com/[OWNER]/CEGE0096_[GROUPNAME]/commit/<hash>)
  — Merge Task 8 into main
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 9 individual diary entry

### Plans for Next Week

- **Integrate `main.py`**:
  - collect the final versions of every task from `main`;
  - connect them in order: Task 1 (user input) → Task 6 → Task 7 → Task 8 →
    Task 5 (map), with Task 4 (convex hull) run as its own part;
  - use the group's agreed OOP structure (Task 3), so `main.py` only creates
    the objects and connects them;
  - make sure clear messages are shown when something goes wrong, e.g. when
    the user's location is outside the allowed area.
- **Test the integrated program**:
  - run `main.py` with the test point (439619, 85800) and several other
    locations, including points near the coast and near the edge of the
    allowed box;
  - check that points outside the box are rejected with a message;
  - check the final map: user location, highest point, route, colour bar,
    north arrow, scale bar and legend;
  - check that only the permitted packages are imported, and run a PEP8
    check on all files;
  - record any problems and tell the member responsible for that task.
- Continue committing weekly and update this diary.
  implementation once it is ready.
- Pass the route `LineString` to Winnie so it can be plotted on the Task 5 map.
- Ask Tim to review Task 8, then merge it into `main` through a
  pull request.
- Continue committing weekly and update this diary.

## Week 10 — Integration, Testing and Creativity Planning

*Date: [11 Dec 2026]*

### My Contributions

- **Integrated `main.py`**: connected all the core tasks into one program.
  Running `main.py` now:
  1. asks the user for a location and checks it is inside the allowed area
     (Task 1);
  2. finds the highest point within 5 km (Task 6);
  3. finds the nearest ITN nodes to the user and to the highest point
     (Task 7);
  4. finds the quickest route with Naismith's rule (Task 8);
  5. plots the final map with the user's location, the highest point and the
     route (Task 5).

  The convex hull (Task 4) runs as its own part, reading `input.csv` and
  writing `output.csv`. `main.py` follows the group's OOP structure
  (Task 3): it only creates the objects and connects them.
- **Testing the integrated program** (ongoing):
  - ran `main.py` with the test point (439619, 85800) and [N] other locations,
    including points near the coast and near the edge of the allowed box;
  - checked that a location outside the allowed box is rejected with a clear
    message;
  - checked the final map for the user's location, highest point, route,
    colour bar, north arrow, scale bar and legend;
- **Suggested three ideas for the creativity component**, and showed how each
  one builds on outputs from our core tasks:
  - **Option 1 – Walking-time zones**: show every area the user can reach on
    foot within 10, 20 and 30 minutes, outlined with our own convex hull code.
    It uses Task 1 (start point), Task 8 (the road network weighted by
    walking time) and Task 4 (convex hull), and Task 5 draws the zones on the
    map.
  - **Option 2 – Flood-level scenario**: the user enters a water level, roads
    below that height are removed, and the route is recalculated and
    redrawn. It uses Task 8 (the road network with heights) and Task 6
    (highest point), re-runs Task 7 if a nearest junction is under water, and
    Task 5 shows the routes before and after.
  - **Option 3 – Route height profile and arrival time**: a chart of height
    against distance along the route, with a summary of distance, total climb
    and expected arrival time. It uses Task 8 (the route and its walking
    time) and the elevation data from Task 6, and sits next to the Task 5 map.

### Challenges and Learning

- **Integration**: connecting the tasks showed how important the interfaces
  we agreed in Week 4 were.
- **Testing the whole program**: testing each task on its own was not enough.
  Some problems only appear when tasks run together, so testing the full
  chain with different locations was essential.
- **Thinking about the creativity ideas**: I tried to choose ideas that reuse
  our own code instead of starting from scratch, so the extra feature fits
  the evacuation scenario. While planning, I noticed some points to discuss
  with the group:
  - Option 1: NetworkX can find all nodes within a walking-time limit from
    the start node. A convex hull around those nodes is easy to draw, but it
    can include areas between roads that cannot actually be reached, so the
    zones would slightly overestimate the reachable area.
  - Option 2: removing flooded roads may disconnect the user from the
    highest point, so the program must handle the case where no route
    exists.
  - Option 3: the height profile needs elevation sampled at regular intervals
    along the route line, and the arrival time is the current time plus the
    Naismith walking time.

### Relevant Commits

- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/s_liventals_26253036/main.py)
  — Integrate Tasks 1, 5, 6, 7 and 8 in main.py
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/s_liventals_26253036/convex_hull.py)
  — Run Task 4 convex hull from main.py
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 10 individual diary entry

### Plans for Next Week

- Discuss the three creativity options at the group meeting, choose one and
  agree who leads it and who presents.
- Make sure the creativity code stays separate from the core tasks, as the
  brief requires.
- Book the creativity presentation slot by emailing the module lead before
  23:59 on 8 January.
- Finish testing `main.py`: run a PEP8 check on all files, confirm that only
  the permitted packages are used in the core tasks, and fix any remaining
  problems with the members responsible.
- Continue committing and update this diary.

## Week 11 — Creativity Feature and Testing

*Date: [18 Dec 2026]*

### My Contributions

- **Creativity feature: age-based walking speed** (with Serena):
  - Worked with Serena to add an age/speed element to the program. The user
    now enters their age, and the walking speed is adjusted according to it
    instead of always using the fixed 5 km/h from Naismith's rule.
  - Because the speed changes, the result also changes: [describe exactly
    how, e.g. the search radius for the highest point is based on how far the
    user can walk in the available time, so a slower walker is sent to a
    nearer high point; and the walking time of the route is recalculated with
    the new speed].
  - Age groups and speeds used: [e.g. under 18: 4.0 km/h; 18–39: 5 km/h; 40-59: 4.5 km/h;
    60 and over: 3.0 km/h], with a  reason for these values:
    [https://www.ukhillwalking.com/articles/skills/how_to_calculate_route_times_using_naismiths_rule-7777].
  - The creativity code is kept separate from the core tasks, as the brief
    requires: [https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/s_liventals_26253036/creative_itn.py].

- **Testing Task 7 (nearest ITN node)**, as part of my testing role: wrote a
  test script for Serena and Winnie's `NearestITNNode` class using the test
  point (439619, 85800) and a sample highest point (440850, 86900):
  - **Test 1** checks that `find_route_nodes()` returns a start node and an
    end node, that each result contains three values (node id, coordinates
    and distance), and that they match calling `find_nearest()` separately
    for the user location and the highest point.
  - **Test 2** checks that the R-tree search really returns the nearest node.
    It calculates the distance from the point to every ITN node by brute
    force (Pythagoras) and checks that the smallest distance equals the
    distance returned by the R-tree, within a tolerance of 0.000001 m.
  - Both tests passed.

### Challenges and Learning

- **Choosing realistic speeds**: walking speed depends on age, so we had to
  decide on age groups and speeds that are reasonable and explain where they
  come from, rather than guessing.
- **Making the feature fit the existing code**: the walking speed was already
  a parameter of `NaismithCalculator`, so the new feature could pass a
  different speed in without changing the core Task 8 code. This showed the
  benefit of designing classes with parameters instead of fixed values.
- **Validating user input**: the age must be a sensible number, so the
  program has to handle invalid input such as text, negative numbers or very
  large values.
- **Testing against an independent answer**: in Test 2, comparing the R-tree
  result with a brute-force calculation gave a reliable check, because the
  two methods work in completely different ways. If they agree, the R-tree
  search is very likely correct.

### Relevant Commits

- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/s_liventals_26253036/creative_itn.py)
  — Add age input and age-based walking speed (creativity, with Serena)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/s_liventals_26253036/nearest_itn.py)
  — Add tests for NearestITNNode (Task 7)
- [`<hash>`](https://github.com/serliventals-create/CEGE0096_-Falcon-/blob/c_liu_26222131/diaries/individual_diary_c_liu_26222131.md)
  — Add Week 11 individual diary entry

### Plans for Next Week (Christmas holiday)

- Test the age/speed feature with different ages and check that the speed,
  highest point and route change as expected.
- Prepare the creativity presentation with Serena: a short live demo showing
  how different ages give different results (5 minutes, plus 2–3 minutes of
  questions).
- Write similar tests for the other tasks, and run a final check of
  `main.py`: PEP8, permitted packages only, and clear messages for invalid
  input.
- Prepare the final submission: all code merged into `main`, individual
  branches kept, diaries complete, and a ZIP file for Moodle without the
  datasets.
- Continue committing and update this diary.
