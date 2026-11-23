# -*- coding: utf-8 -*-
"""
Created on Mon Nov 23 10:44:47 2026

@author: w98860mm
"""

# import library
from networkx import Graph

# create a graph object
graph = Graph()

# add 4 islands (nodes) colours as per diagram in prac
graph.add_node('Blue')
graph.add_node('Green')
graph.add_node('Red')
graph.add_node('Yellow')

# add the 7 bridges (edges), colours as per diagram in prac
graph.add_edge('Blue', 'Green')
graph.add_edge('Green', 'Blue')
graph.add_edge('Yellow', 'Blue')
graph.add_edge('Blue', 'Yellow')
graph.add_edge('Blue', 'Red')
graph.add_edge('Green', 'Red')
graph.add_edge('Yellow', 'Red')

print(f" We have {len(list(graph.nodes()))} islands and {len(list(graph.edges))} bridges")

# why do we have 5 bridges when we clearly set 7 above?! - networkx is automatically removing duplicates