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

points = []


# what is our task? extract locations from the graph + load into an STRtree 
for n in graph.nodes(data=True):
    # data should be a tuple containing ID number in position 0 and a dictionary containing elements x and y for node location
    #print(n)
    
    point = Point(n[1]['x'], n[1]['y'])
    
    points.append(Point)
    
    print(points)
    
    