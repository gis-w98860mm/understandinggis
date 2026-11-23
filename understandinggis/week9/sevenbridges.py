# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 10:44:47 2026

@author: w98860mm
"""

# import library
from networkx import MultiGraph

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
graph.add_edge('Yellow', 'Blue', id=3)
graph.add_edge('Blue', 'Yellow', id=4)
graph.add_edge('Blue', 'Red', id=5)
graph.add_edge('Green', 'Red', id=6)
graph.add_edge('Yellow', 'Red', id=7)

print(f" We have {len(list(graph.nodes()))} islands and {len(list(graph.edges))} bridges")

# why do we have 5 bridges when we clearly set 7 above?! - networkx is automatically removing duplicates - how can we alter this?!
# change type of graph to one that allows...a multigraph, then add something to differentiate the bridges (edges)
# HOW?! simple. with an attribute - stores details about an edge (or node) such as length, speed limit, name
# attribute will simply number the bridges...

# now we have the multigraph...is it Eulerian - brute force approach would take a VERY long time