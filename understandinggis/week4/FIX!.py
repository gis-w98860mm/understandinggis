# -*- coding: utf-8 -*-
"""
Created on Tue Oct 20 16:46:34 2026

@author: w98860mm
"""

from sys import exit
from math import sqrt
from shapely.geometry import LineString
from geopandas import read_file, GeoSeries
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.pyplot import subplots, savefig, subplots_adjust

def distance(x1, y1, x2, y2):
	"""
	* Use Pythagoras' theorem to measure a distance.
	*	https://en.wikipedia.org/wiki/Pythagorean_theorem
	"""
	return sqrt((x1 - x2)**2 + (y1 - y2)**2)


def get_effective_area(a, b, c):
	
	# calculate the length of each side
	side_a = distance(b[0], b[1], c[0], c[1])
	side_b = distance(a[0], a[1], c[0], c[1])
	side_c = distance(a[0], a[1], b[0], b[1])

	# calculate semi-perimeter of the triangle (perimeter / 2)
	s = (side_a + side_b + side_c) / 2

	# apply Heron's formula and return
	return sqrt(s * (s - side_a) * (s - side_b) * (s - side_c))


def visvalingam_whyatt(node_list, n_nodes):
    areas = []
    for i in range(1, len(node_list)-1):
      area = get_effective_area(node_list[i-1], node_list[i], node_list[i+1])
      areas.append({"point": node_list[i], "area": area})
    areas.insert(0,{"point": node_list[0], "area": 0})
    areas.insert(len(areas), {"point": node_list[len(node_list)-1], "area": 0})
    print(len(areas))
    print(len(node_list))
    print(areas[13]['point'])    

    


# get the proj string definition for British National Grid (OSGB)
osgb = "+proj=tmerc +lat_0=49 +lon_0=-2 +k=0.9996012717 +x_0=400000 +y_0=-100000 +ellps=airy +towgs84=446.448,-125.157,542.06,0.15,0.247,0.842,-20.489 +units=m +no_defs"

# open a dataset of all contries in the world
world = read_file("../../data/natural-earth/ne_10m_admin_0_countries.shp")

# extract the UK, project, and extract the geometry (a multipolygon)
uk = world[(world.ISO_A3 == 'GBR')].to_crs(osgb).geometry.iloc[0]

# loop through the multipolygon and find the biggest bit (mainland Great Britain)
if uk.geom_type != 'MultiPolygon':
  print("Data is not a MultiPolygon, exiting...")
  exit()

SIMPLIFICATION_PERC = 98

coord_list = []
biggest_area = 0
for poly in uk.geoms:

	# if it is the biggest so far, update biggest area store the coordinates
    if poly.area > biggest_area:
        biggest_area = poly.area
        coord_list = list(poly.boundary.coords)
        
# how many nodes do we need?
n_nodes = int(len(coord_list) / 100.0 * (100 - SIMPLIFICATION_PERC))

# ensure that there are at least 3 nodes (minimum for a polygon)
if n_nodes < 3:
	n_nodes = 3 

# remove one node and overwrite it with the new, shorter list
simplified_nodes = visvalingam_whyatt(coord_list, n_nodes)






