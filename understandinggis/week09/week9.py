"""
--------------------------------PSEUDOCODE-------------------------------------

initialise a dictionary of parents for each node, where a node's parent is the one before it in the shortest path so far (parents)

initialise a heap queue and load the start node into it (queue)

while there are still nodes in queue:
	
	get the current node (node)
	
	if node is the end of the path: 
		return the path

	if we have assessed node before:
		if it is the start node or one to which we have already found a shorter route:
			skip to next node in the queue
	
	store the parent of node into parents
	
	for each neighbour of the current node (neighbour):
	
		get the network distance from the start of the path to neighbour using the heuristic function (d1)
		
		if we have assessed neighbour before and have already found a shorter route to neighbour:
			skip to next node in the queue
		
		get the straight line distance distance from this neighbour to the end using the heuristic function (d2)
		
		calculate the estimated distance for a route through neighbour (d3)
		
		load neighbour into the queue, with d3 as the priority
"""

"""
----------------IMPORTS--------------------------------------------------
"""
# import library
from osmnx import graph_from_xml
from shapely import STRtree # nearest node analysis 
from shapely.geometry import Point, LineString
from pyproj import Geod
from networkx import NodeNotFound, NetworkXNoPath, astar_path as astar_path_nx, DiGraph
from sys import exit
from heapq import heappush, heappop
from geopandas import GeoSeries, read_file
from matplotlib.patches import Patch
from matplotlib_scalebar.scalebar import ScaleBar
from time import perf_counter
from matplotlib.pyplot import subplots, savefig, Line2D
from pickle import dump, load, HIGHEST_PROTOCOL


# set start time
start_time = perf_counter()


# convert linestring into GeoSeries
wgs84 = "+proj=longlat +datum=WGS84 +no_defs +type=crs"
utm34 = "+proj=utm +zone=34 +datum=WGS84 +units=m +no_defs +type=crs"

"""
-----------MAKE A MAP: THE PLAN: PATH_TO_LINESTRING FUNCTION DEF-------------------------------------------------
"""
def path_to_linestring(start_point, path_list, end_point):
    """
    convert shortest path to LineString object!
    """
    
    # initialise the list with the start point
    line = [start_point]
    
    # loop through ID's of each node in the shortest path and load into list
    for n in path_list:
        
        #get relevant node from graph with lat, long data
        node = graph.nodes(data=True)[n]
        
        # load lat long data into linestring - a linestring needs a LIST OF LISTS - REMEMBER DAT
        line.append([node['x'], node['y']])
                           
    # append the end point to the list...
    line.append(end_point)
    
    return LineString(line)




"""    
----------------------IMPLEMENTING THE A* SHORTEST PATH ALGORITHM: DEFINING YOUR HEURISTIC/FUNCTION---------------------
"""

# create our own algorithm for shortest path:
    # we need a function that:
        # 1) takes two nodes and extracts their geog coords
        # 2) calculates the distance between them '.inv()' using inv vincenty!
        
def ellipsoidal_distance(node_a, node_b):
    
    """
    Calc the ' as the crow flies' distance between two nodes in a graph using inverse vincenty method, via PyProj library...
    """
    
    # extract data (the coords) from node_a and node_b
    point_a = graph.nodes(data=True)[node_a]
    point_b = graph.nodes(data=True)[node_b]
    
    return Geod(ellps='WGS84').inv(point_a['x'], point_a['y'], point_b['x'], point_b['y'])[2]

"""
-------------------ROUTE RECONSTRUCTION FUNCTION DEFINITION------------------------------------------------
"""  

# 1) in a nutshell - uses heurstic function, searches through graph until reached desired target...
# 2) keeps 'notes' of all nodes visited and which came before
# 3) finds end point, uses the 'notes' to reconstruct shortest path found
# 4) achieved by looping backwards through the 'notes' made until finds it's way back to start...RECURSIVE SEARCH

def reconstruct_path(end_node, parent_node, parents):
    """
    Once found end node of our route, reconstruct shortest path using parents list
    """
    # intialise a list containing the path, beginning with current node, end node, end of route
    path = [end_node]
    
    # then... get the parent (node from which we arrived at end of route)
    node = parent_node
    
    # loop back through the list of explored nodes until start is reached (Parent == None!)
    while node is not None:
        
        # for each node in path, add it to the path
        path.append(node)
        
        #...move onto it's parent (one traversed before it)
        node = parents[node]
        
        # finally, reverse the path / recursive search (start ----> end rather than end -----> start)
    path.reverse() # NOTE... an in-place function that edits the list itself...returns nothing afterwards
    return path
"""
-------------------A* ALGORITHM----------------------------------------------------------------------
"""
def astar_path(G, source, target, heuristic):
    
    # first, make sure both source and target nodes actually exist... graph is G
    if source not in G or target not in G:
        raise NodeNotFound(f"Either source ({source}) or target ({target}) is not in the graph")
    
    # create a counter to ensure each itsem in the heap queue will have a unique value (as two could theoretically have the same estimated distance)
    counter = 0
        
    # initialise a list for heap queue - list of tuples containing 4 elements:
        #'priority' : value on which list will be sorted by the heap queue algorithm : estimated distance for this node (network distance from the start, to this node + straight line distance from this node to end)
        #'counter' : simply a unique number - make sure algorithm can sort nodes with equal priority values
        # 'node' : ID of node referred to
        # 'cost' : network distance between start point and node, used as part of routing algorithm (storing it prevents us from needing to calc the same distance multiple times)
        # 'parent' : ID of the node immediately before this one on path
    
    queue = [(0, counter, source, 0, None)]
    
    # items 1 and 2 IGNORE. 3-5 are for the algorithm, will be used
    
    # dictionary to keep track of network distance from start to current node, and straight line distance from this node to the end point
    # Used to decide which is the best parent for each node that we record in the 'parents' disctionary
    distances = {}
    
    #dictionary to keep track of parent of each node that we have explored - used to reconstruct the route once we reach end point
    parents = {}
    
    # we DO NOT initialise a heapq object here, we store an object of a different type in a heapq structure
    # next...open a 'while' loop....ensure that we keep searching until we either find a route, or run out of nodes in the queue i.e. - route is IMPOSSIBLE
    # using list slicing! HAHA to exclude the first two elements in the list extracted from heap queue - not necessary for algorithm
    
    # keep going as long as there are more nodes to search
    while queue:
        
        # pop the next node, it's network distance from the start and it's parent from the queue - using VARIABLE EXPANSION
        cur_node, cur_net_distance, cur_parent = heappop(queue)[2:] # list slicing to ignore first two vals
        
        # looping through all the nodes in the queue, extracting the current node (along with it's estimated distance value and the ID of its parent node) into 3 variables
        
        # NOW we have a node, we should assess it as part of the route, BUT, before we do this, we need to deal with two distinct situations, after which we can move onto the third step AND actually assess the node

#------Section 1: a series of checks for whether node should be rejected----------------------------------------      
        
        # sit 1) it is the destination node:
        # check if we have reached the destination
        if cur_node == target:
                
            # if so, reconstruct the path and return
            return reconstruct_path(cur_node, cur_parent, parents)
        
#----------Section 2: if we are visiting a node already before seen----------------------------------------------       
        
       # sit 2) it is not the destination node, but has already been assessed...
        # 2.1) we want to ensure we are not back at the start...not a good route, abandon and move to next node in queue
        # does it have a parent - only 'None' for start point
        
       
        
        # 2.2) identify whether or not we have found a node for which we have already found a better path
        # in this case, we would also abandon ('continue' to skip next iteration of while loop) this route and move into the next node in the queue
        # is the network distance for this node (as part of the previous one) is shorter than the one as part of this route
        
        # check if we have already explored this node
        if cur_node in parents:
            
            # if back at start, abandon path and try next
            if parents[cur_node] is None:
                continue
            
            # if we already have a shorter path to this node, abandon path and try next node in queue
            if distances[cur_node][0] < cur_net_distance:
                continue

# ---------------Section 3: assess the node---------------------------------------------------------------

        # if all criteria has NOT been met, it is worth assessing!
        # HOW?! simple. we want to log the parent of the current node ('cur_parent') into our parents dictionary
        # then loop through all the neighbours of this node (all of the nodes joined to it with an edge) and calc network distance from start of path to each particular neighbour
        
        # add parent of current node to list of parents
        parents[cur_node] = cur_parent
        
        # get neighbours for current node (under assessment)
        for neighbour, edge_data in G[cur_node].items():
            

        # ^ HERE we want to loop through the ID's of all neighbours of current node, achieved using the .items() function of Graph object
        # THIS ^^ lists all neighbours of the node as a dictionary in the form seen in the print....!        
            
            
            # now we add the distance measurement!
            #work out network distance to this neighbour from start of the path
            # this is simply the distance to the current node (already know) + distance from that node to THIS neighbour (stored in edge_data)
            dist_from_start = cur_net_distance + edge_data[0]['length']
            # edge data is a distance calc that draws from openstreetmaps (OSMNX), we do not need straight line distances here, as roads are mostly curved and imperfect
            
            
            
            
            
            # now we know network distance from start of route to this neighbour, we can see if we have already assessed it (already in the distances dictionary)
            # if YES, we compare the network distance to get to it from start node in previous route with this route
            # if previous route = shorter, 'continue', if NOT assessed or seen before and NOW have a better route to it...
            # we CALC the straight line distance from this node to the end node using the heuristic() function and store result in 'dist_to_end' variable
            
            # have we already seen this neighbour?
            if neighbour in distances:
                
                # as we have been...get the network distance from the start via prev and straight line distance to end
                previous_dist_from_start, dist_to_end = distances[neighbour]
                
                # if previous path found to this node is shorter, abandon new path
                if previous_dist_from_start <= dist_from_start:
                    continue
                
        # if haven't seen neighbour before, calc the straight line distance to end 
            else:
                dist_to_end = heuristic(neighbour, target)
            
        # now we are sure that we have a node worth assessing AND have calc'd the two distance values for it...
        # WHAT ARE THESE AGAIN?! - dist_from_start = start ---> node, dist_to_end = node ---> end
        # We NOW need to add these vals to our distances dictionary (or update if already in there, but part of a worse route)
        # ALSO calc the estimated distance for the route through that node...rough guess at roughly how far the route will be
        # calc'd as the SUM of the network dist from start to current (dist_from_start) and straight lien distance from current ----> end (dist_to_end)
        
        # add the two distances to the distances dictionary
        
            distances[neighbour] = (dist_from_start, dist_to_end)
        
        # est distance for this path - dist_from_start + dist_to_end - this will act as the priority value for our heap queue
        # priority?! - route with shortest est distance will be assessed first
            estimated_dist = dist_from_start + dist_to_end
        
        # NOW add this node to our heap queue using heappush(), so can be assessed in a future iteration of the while loop
        # increment counter and push to heap
            counter += 1
            heappush(queue, (estimated_dist, counter, neighbour, dist_from_start, cur_node))
        
        # ^^ we are putting estimated_dist first - nodes with shortest estimated distance will likely be in the shortest path - WANT to assess them FIRST
        
    # if while loop ends, we have run out of nodes in queue without managing to find a route!
    # what does this suggest?! - a route is NOT possible, in this case, raise an exception! - caught by our try-except statement in main code block
    # THIS reports the issue to the user and is simply achieved with 'raise'
    raise NetworkXNoPath(f"Node {target} not reachable from {source}")
    
        


    
        


"""
----------------IMPLEMENTING THE A* SHORTEST PATH ALGORITHM: DATA PREP------------------------------------------
"""
# create a MultiDiGraph from an XML dataset from OpenStreetMap
#graph = graph_from_xml('../../data/kaliningrad/kaliningrad.xml')

# load from serialised pickle file
try:
    with open('../../data/kaliningrad.pkl', 'rb') as input:
        print("Pickle file found successfully, loading data...")
        
        #extract serialised dictionary of all 3 datasets
        data = load(input)
        
        # extract the three individual datasets from dictionary
        graph = data['graph']
        buildings = data['buildings']
        water = data['water']
        idx = data['idx']
        
        # load data from XML and shapefiles, and create pickle for future use...
except FileNotFoundError:
    print("No pickle file found, loading data (takes some time)...")
    
    # load data from respective files
    graph = graph_from_xml("../../data/kaliningrad/kaliningrad.xml")
    buildings = read_file('../../data/kaliningrad/buildings.shp').to_crs(utm34)
    water = read_file('../../data/kaliningrad/water.shp').to_crs(utm34)

    
    #constructing a spatial index for every point - looping with list comprehension
    idx = STRtree([Point(n[1]['x'], n[1]['y']) for n in graph.nodes(data=True)])

    # add all three to a dictionary
    data = {
            'graph': graph,
            'buildings': buildings,
            'water': water,
            'idx': idx,
        }

    
    # serialise the dictionary for future use
    with open('../../data/kaliningrad.pkl', 'wb') as output:
            dump(data, output, HIGHEST_PROTOCOL)

# note - we pass data=True for graph.nodes function...if we do not do this it will NOT incl the coords

# NOW - graph and spatial index... use spatial index to efficiently locate nearest node in the graph to the start and end point of our route using .nearest()

# specify start and end point of route
from_point = Point(20.483322, 54.692934)
to_point = Point(20.544863, 54.723827)

# calc the from and to node as the nearest to the specified countries, use variable expansion
from_node_id, to_node_id = idx.nearest([from_point, to_point])

# get ID's from Graph to get nodes themselves
node_list = list(graph.nodes())
from_node = node_list[from_node_id]
to_node = node_list[to_node_id]

# BOOM! Ellipsoidal distance function works!

try:
    # calculate the shortest path across the network
    shortest_path = astar_path(graph, from_node, to_node, ellipsoidal_distance) # NOTE - passing a function as fourth argument!
    # NOTE - passing a function is unusual but within functional programming approaches!
    
    # NOW CALC shortest path using networkx implementation!?
    shortest_path_nx = astar_path_nx(DiGraph(graph), from_node, to_node, ellipsoidal_distance)
    
    # KEY difference is use of heap sorting!!! - less iterations - left is smaller than all of right, parent node is always bigger than left and always smaller than right - IN ANY TREE
    
    
    
    # PRINTS THE LIST OF NODES THAT MAKE UP THE SHORTEST ROUTE!
    #print(shortest_path)
    
    #prints the LineString
    #my_line = path_to_linestring(from_point, shortest_path, to_point)
    #print(my_line)
    
    # WE HAVE THE LINESTRING WOOHOO!


    
    
    
    # change for your A* shortest path and the networkx implementation
    
    path = GeoSeries(path_to_linestring(from_point, shortest_path, to_point), crs=wgs84).to_crs(utm34)

    path_nx = GeoSeries(path_to_linestring(from_point, shortest_path_nx, to_point), crs=wgs84).to_crs(utm34)
    
    #print(path)
    # report the comparative route lengths (using local projection)
    print(f"My route: {path.geometry.iloc[0].length:.0f}m. Network X route: {path_nx.geometry.iloc[0].length:.0f}m.")
    
    
    
# catch exception for no path available...
except NodeNotFound:
    print("Sorry, there is no path between these locations on the provided network")
    exit()
    
#catch exception for no path available
except NetworkXNoPath:
    print("Sorry, there is no path between these locations in the provided network")
    exit()


#open buildings and water shapefiles
buildings = read_file('../../../data/kaliningrad/buildings.shp').to_crs(utm34)
water = read_file('../../../data/kaliningrad/water.shp').to_crs(utm34)

# create map axis object, remove axes, set title
fig, my_ax = subplots(1, 1, figsize=(16, 10))
my_ax.axis('off')
my_ax.set(title="The 4 Bridges of Kaliningrad")

# set bounds
buffer = 1000
my_ax.set_xlim([path.geometry.iloc[0].bounds[0] - buffer, path.geometry.iloc[0].bounds[2] + buffer])
my_ax.set_ylim([path.geometry.iloc[0].bounds[1] - buffer, path.geometry.iloc[0].bounds[3] + buffer])

# add the water
water.plot(
	ax=my_ax,
	color='#a6cee3',
	linewidth = 1,
	zorder=1)

# add the buildings
buildings.plot(
	ax=my_ax,
	color='grey',
	linewidth = 1,
	zorder=2)

# add the path_nx
path_nx.plot(
	ax=my_ax,
	color='green',
	linewidth = 3,
	zorder=4)


# add the path YOU MADE
path.plot(
	ax=my_ax,
	color='blue',
	linewidth = 4,
	zorder=4)


# add the start point
GeoSeries(Point(from_point), crs=wgs84).to_crs(utm34).plot(
  ax = my_ax,
  markersize = 60,
  color = 'yellow',
  edgecolor = 'black',
  zorder=5)

# add the end point
GeoSeries(Point(to_point), crs=wgs84).to_crs(utm34).plot(
  ax = my_ax,
  markersize = 60,
  color = 'red',
  edgecolor = 'black',
	zorder=6)

# manually draw a legend
my_ax.legend([
	Line2D([0], [0], marker='o', color='w', markerfacecolor='yellow', markeredgecolor='black', markersize=8),
	Line2D([0], [0], marker='o', color='w', markerfacecolor='red', markeredgecolor='black', markersize=8),
    Patch(facecolor='grey'),
    Patch(facecolor='#a6cee3', edgecolor='#a6cee3'),
	Line2D([0], [0], color='blue', lw=3),
	Line2D([0], [0], color='green', lw=3)],
	['Origin', 'Destination', 'Buildings', 'Water', 'Path', 'Path(NX)'], loc='lower right')

# add north arrow
x, y, arrow_length = 0.99, 0.99, 0.1
my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
	arrowprops=dict(facecolor='black', width=5, headwidth=15),
	ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

# add scalebar
my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower left"))

# save the result
savefig(f'./out/10.png', bbox_inches='tight')
print("done!")
# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")

#DONEZOUGH!

  
    