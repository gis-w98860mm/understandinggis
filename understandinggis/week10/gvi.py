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
-----------------------WHATS HAPPENING HERE?? SIMPLE-----------------------------------------------------
"""

# use a try-except, so that if one school fails, it doesn't stop the others...
# simple checks to ensure the point is actually located within dataset - return NaN if not (not a number!)
# calc radius - of viewshed in coord space (as required from the from_bounds function) radius (m) + 2x the resolution + 2 pixel buffer to make sure we do not fall off the edge of the dataset
# define a rasterio.Window object, using from_bounds() function - we give the min and max row and column (location +- radius)
# clip this to the bounds of the actual dataset using .intersection() - don't fall off!
# pass the resulting window to the .read() function of dsm and trees to extract only relevant part of the dataset into RAM, also get the affine transform object for the window (diff to the full dataset)

# use try-except so that if one schoool fails, it doesn't stop the others:
try:
    
    # open raster using context manager
    with rio_open(dsm_path) as dsm, rio_open(trees_path) as trees:
        
        # is the point outside the dataset?
        if not (dsm.bounds.left <= x0 <= dsm.bounds.right and dsm.bounds.bottom <= y0 <= dsm.bounds.top):
            print(f"ERROR: data point {x0}, {y0} is outside of dataset")
            return nan
        
        # calc radius around observer in coord space - plus a couple of cells to be safe...
        r = radius_m + 2 * abs(dsm.transform[0])
        
        # use radius to define a rasterio window object
        window = from_bounds(x0 - r, y0 - r, x0 + r, y0 + r, dsm.transform).round()
        
        # clip window to edge of dataset - in case a school is near the edge
        window = window.intersection(Window(0, 0, dsm.width, dsm.height))
        
        # read data inside the window (instead of whole raster)
        dsm_data = dsm.read(1, window=window)
        trees_data = trees.read(1, window=window)#
        
        # get affine transform for the window rather than whole raster
        transform = dsm.window_transform(window)
        
except Exception as e:
    print(f"ERROR: GVI failed for point {x0},{y0}: {e}")
    return nan()
        
        
        
        
        






"""
-----------------------------CODE----------------------------------------------------
"""




