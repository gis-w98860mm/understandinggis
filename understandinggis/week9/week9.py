"""
----------------IMPORTS--------------------------------------------------
"""
# import library
from osmnx import graph_from_xml


"""
----------------IMPLEMENTING THE A* SHORTEST PATH ALGORITHM------------------------------------------
"""
# create a MultiDiGraph from an XML dataset from OpenStreetMap
graph = graph_from_xml('../../data/kaliningrad/kaliningrad.xml')
