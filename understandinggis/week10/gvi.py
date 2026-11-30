# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 12:43:51 2026

@author: w98860mm
"""

"""
----------------------------IMPORTS&PREP---------------------------------------------------
"""
from math import hypot
from itertools import repeat
from os import process_cpu_count
from time import perf_counter
from geopandas import read_file
from rasterio import open as rio_open
from rasterio.transform import rowcol
from multiprocessing import get_context
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
from rasterio.plot import show as rio_show
from rasterio.windows import Window, from_bounds
from matplotlib.pyplot import subplots, savefig
from skimage.draw import line, circle_perimeter
from matplotlib_scalebar.scalebar import ScaleBar
from concurrent.futures import ProcessPoolExecutor
from numpy import column_stack, array, nan, intp, sum as np_sum


DSM_PATH = "./data/bolton/bolton_dsm.tif"
TREES_PATH = "./data/bolton/bolton_trees_resample.tif"

"""
-----------------------------FUNCTIONS------------------------------------------------
"""
def coord_2_img(transform, x, y):
    """
    * Convert from coordinate space to image space
    """
    r, c = rowcol(transform, x, y)
    return int(r), int(c)
"""
-------------------------------------------------------------------------------
"""
def line_of_sight_coords(r0, c0, z0, r1, c1, radius, dsm_data):
    """
    * Use Bresenham's Line algorithm to calculate a line of sight from one point to another point,
    *	returning a list of visible cells
    """
    
    # init variable for biggest dydx so far (starts at -infinity)
    max_dydx = -float('inf')
    
    # iterate along integer raster cells on line from observer to target
    visible_coords = []
    for r, c in column_stack(line(r0, c0, r1, c1))[1:]: #skip observer cell
    
        # distance in pixels from observer (Euclidean)
        dx = hypot(c0 - c, r0 - r)
        
        # if go too far, or go off edge of data, STOP
        if dx > radius or not (0 <= r < dsm_data.shape[0]) or not (0 <= c < dsm_data.shape[1]):
            break
        
        #slope from observer to top of this cell
        cur_dydx = (dsm_data[r, c] - z0) / dx
        
        #if slope is greater than any prev slope, cell is VISIBLE
        if cur_dydx > max_dydx:
            
            # store index location of visible cell instead of setting to '=1'
            visible_coords.append((int(r), int(c)))
            
            #update max_slope to block further lower angle points
            max_dydx = cur_dydx
            
    #return list of index locations of visible cells        
    return visible_coords


"""
-------------------------------------------------------------------------------------
"""
def gvi_worker(x0, y0, radius_m, observer_height, dsm_path, trees_path):
    
"""
-----------------------------CODE----------------------------------------------------
"""
