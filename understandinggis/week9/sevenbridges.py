# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 10:44:47 2026

@author: w98860mm
"""

# import library
from networkx import MultiGraph, is_eulerian, eulerian_circuit, is_semieulerian

# create a graph object
graph = MultiGraph()

# add 4 islands (nodes) colours as per diagram in prac
graph.add_node('Blue')
graph.add_node('Green')
graph.add_node('Red')
graph.add_node('Yellow')

# add the 7 bridges (edges), colours as per diagram in prac
graph.add_edge('Blue', 'Green', id=1)
graph.add_edge('Green', 'Blue', id=2)
graph.add_edge('Blue', 'Yellow', id=3)
graph.add_edge('Yellow', 'Blue', id=4)
graph.add_edge('Green', 'Red', id=5)
graph.add_edge('Yellow', 'Red', id=6)
graph.add_edge('Yellow', 'Green', id=7)



print(f"We have {len(list(graph.nodes()))} islands and {len(list(graph.edges))} bridges")

# why do we have 5 bridges when we clearly set 7 above?! - networkx is automatically removing duplicates - how can we alter this?!
# change type of graph to one that allows...a multigraph, then add something to differentiate the bridges (edges)
# HOW?! simple. with an attribute - stores details about an edge (or node) such as length, speed limit, name
# attribute will simply number the bridges...

# now we have the multigraph...is it Eulerian - brute force approach would take a VERY long time
# Euler, cheers bud, we can mae a much neater rule to test for this:
    # every node MUST have an even degree - (each node must be connected and have an even number of edges connected to it) to be Eulerian
    # route taken = Eulerian circuit
   
    
    # semi-Eulerian? - traverse any edge exactly once?! but end up at a different node...MUST be exactly two nodes of an odd degree
    # ODD DEGREE?! - each node must be connected and two of them can have an odd number of edges attached to them - start and end of route
    # route taken = Eulerian Path
    
# returns true or false to describe whether or not the graph is Eulerian
if is_eulerian(graph):
    print("The graph IS a Eulerian Circuit")

elif is_semieulerian(graph):
    print("This is a Eulieran Path (Semi-Eulerian) ({list(eulerian_path(graph))})")
    
else:
    print("The graph IS NOT Eulerian")
    
# return the Eulerian route around Kaliningrad
print(list(eulerian_circuit(graph)))