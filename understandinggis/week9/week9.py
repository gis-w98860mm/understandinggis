"""
----------------IMPORTS--------------------------------------------------
"""
# import library
from osmnx import graph_from_xml
from shapely import STRtree # nearest node analysis 
from shapely.geometry import Point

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
----------------IMPLEMENTING THE A* SHORTEST PATH ALGORITHM------------------------------------------
"""
# create a MultiDiGraph from an XML dataset from OpenStreetMap
graph = graph_from_xml('../../data/kaliningrad/kaliningrad.xml')


#constructing a spatial index for every point - looping with list comprehension
idx = STRtree([Point(n[1]['x'], n[1]['y']) for n in graph.nodes(data=True)])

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

# print the from and to nodes to the console
#print(graph.nodes()[from_node], graph.nodes()[to_node])

    





    
    