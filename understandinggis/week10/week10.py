# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 00:25:21 2026

@author: Matth
"""

"""
---------UNDERSTANDING PARALLEL PROGRAMMING-------------------------
"""


"""
------------------WEEK 5: Evaluate Distortion ---- We want 10k samples! --------------------
"""
#importing the trigonometry function
from math import sin, cos, tan, radians, hypot, sqrt
from geopandas import read_file
from pyproj import Geod, Transformer, CRS
from numpy.random import uniform
from numpy import arange
from shapely.geometry import Polygon 
from matplotlib.patches import Patch
from matplotlib.pyplot import subplots, savefig
from matplotlib_scalebar.scalebar import ScaleBar
from shapely import intersection, union
from itertools import repeat
from pandas import DataFrame
from time import perf_counter
from week5 import evaluate_distortion

"""
--------------DEF FUNCTIONS-----------------------------
"""
def distortion_worker(geo_string, proj_string, g, minx, miny, maxx, maxy, minr, maxr, n):
    """construct a transformer and evaulate distortion """
    
    # construct transformer
    transformer = Transformer.from_crs(CRS.from_proj4(geo_string), CRS.from_proj4(proj_string), always_xy = True)
    
    # calc distortion with 10k samples and return
    return evaluate_distortion(g, transformer, minx, miny, maxx, maxy, minr, maxr, n)

"""
--------------END WEEK 5---------------------------------------
"""

"""
-------------START WEEK 10------------------------------------------
"""

"""
* Script to evaluate which of the Equal Area projections recommended by 
*		projectionwizard.org is the best for use in Iceland
"""

if __name__ == "__main__":
    
    #set projected CRS's to evaluate for distortion (ALL EQUAL AREAS from projectionwizard.org)
    projections = [
        {'name':'Mollweide', 'proj':'+proj=moll +lon_0=0 +datum=WGS84 +units=m +no_defs'},
        {'name':'Hammer', 'proj':"+proj=hammer +lon_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Equal Earth', 'proj':"+proj=eqearth +lon_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Eckert IV', 'proj':"+proj=eck4 +lon_0=0 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Wagner IV', 'proj':"+proj=wag4 +lon_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Wagner VII', 'proj':"+proj=wag7 +lon_0=0 +datum=WGS84 +units=m +no_defs"}]
    
    # set geographical proj string and ellps (should be same)
    geo_string = "+proj=longlat +datum=WGS84 +no_defs"
    g = Geod(ellps='WGS84')
    
    # load shapefile of countries and extract country of interest
    world = read_file("../../../data/natural-earth/ne_10m_admin_0_countries.shp")
    
    # set country using country code
    country = world.loc[world.ISO_A3 == "ISL"]
    
    # get bounds of country
    minx, miny, maxx, maxy = country.total_bounds
    
    # start timer
    start = perf_counter()
    
    #initialise a PyProj Transformer to trsf coordinates
    results = DataFrame(projections)
    
    
    






