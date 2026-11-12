# -*- coding: utf-8 -*-
"""
Created on Thu Nov 12 09:46:02 2026

@author: w98860mm
"""

from numpy import zeros
from rasterio import open as rio_open
from rasterio.transform import rowcol
from rasterio.plot import show as rio_show
from matplotlib.pyplot import subplots, savefig
from matplotlib.colors import LinearSegmentedColormap

def coord_2_img(transform, x, y):
	""" 
	* Convert from coordinate space to image space using the 
	*   Affine transform object from a rasterio dataset
	"""
	r, c = rowcol(transform, x, y)
	return int(r), int(c)

def flood_fill(depth, x0, y0, dem_data, transform):
    
    # create a new dataset of zeros
    flood_layer = zeros(dem_data.shape)
    
    
    #convert from coordinate space to image space - variable exp to store within two results (r0, c0)
    #r0, c0 = coord_2_img(dem.transform, x0, y0)
    r0, c0 = coord_2_img(dem.transform, x0, y0)
    # intialise two collections = keeping track of which cells have already been assessed, avoid rechecking same cells
    # set is more efficient AND does not have duplicates by nature
    
    assessed = set()
    
    # to be assessed...
    to_assess = set()
    
    # start with origin cell
    to_assess.add((r0, c0))
    
    # calc the max elevation of flood - sum of elevation of origin + depth of flood
    flood_extent = dem_data[(r0, c0)] + depth
    
    # keep looping as long as there are cells left to be checked
    while to_assess:
        

    
    
    
    
    

# open the raster dataset
with rio_open("../../data/helvellyn/Helvellyn-50.tif") as dem:  # 50m resolution

    # read the data out of band 1 in the dataset
    dem_data = dem.read(1)
    
    # set depth of flood
    FLOOD_DEPTH = 2
    
  #-----------------------NOTE-----upper case SNAKE_CASE is used--common convention when adding settings to code---------      
    
    # set origin for flood as tuple
    LOCATION = (332000, 514000)
    
    
    # calc the flood
    output = flood_fill(FLOOD_DEPTH, LOCATION[0], LOCATION[1], dem_data, dem.transform)
    



    
