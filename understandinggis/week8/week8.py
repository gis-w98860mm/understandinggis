# -*- coding: utf-8 -*-
"""
Created on Mon Nov 16 14:12:29 2026

@author: w98860mm
"""

"""
-----------IMPORTS-----------------------
"""
#from rasterio import show as rio_show
from rasterio import open as rio_open
from rasterio.transform import rowcol
from sys import exit

"""
----------ARGUMENTS FOR FUNCTIONS AND WHAT THEY DO....-----------------
"""
# x0, y0 - point of origin in which viewshed starts from
# radius_m - radius of viewshed in metres
# observer_height - height in metres of the observer for whom the viewshed will be calc'd
# target_height - height of target to which viewshed will be calc'd
# dem_data - DEM data (band from rasterio dataset)
# transform - instance of affine class that can be used to convert between coord and IMG space

"""
-----------------------COORD_2_IMG_SPACE FUNCTION------------------------------------------------
"""
def coord_2_img(transform, x, y):
    """
    coord space -------> img space using affine transform object from rasterio dataset
    NOTE! rowcol returns floats, MUST be converted to integers to be used for cell references
         
    """
    r, c = rowcol(transform, x , y)
    return (int(r), int(c))

"""
---------------------FUNCTION DEFINITION: WHAT DOES IT DO AND CONSTRUCTION-------------------------------
"""
# works out the endpoint for each line of sight (each cell in circle) and then call the line_of_sight function
# line_of_sight function works out visibility of each point on a line from origin to THAT location

# FIRST THING IT MUST DO...convert EVERYTHING FROM COORD TO IMG SPACE - NOT GET MIXED UP!!!


def viewshed(x0, y0, radius_m, observer_height, target_height, dem_data, transform):
    
    # convert to image space from coordinate space - NOT GETTING MIXED UP
    r0, c0 = coord_2_img(dem.transform, x0, y0)
    
    # make sure we are in dataset - .shape is calling on the pixel dimensions of the raster
    if not 0 <= r0 < dem_data.shape[0] or not 0 <= c0 < dem_data.shape[1]:
        print(f"Sorry, {x0, y0} is not within the elevation dataset.")
        exit()
    
    # convert the radius(m) to pixels...taking one value for SAME height and width of cells to find radius distance in pixels
    radius_px = int(radius_m / transform[0])
    
    # we know the starting location and radius --NOW-- starting height of viewshed...elevation of origin + observer height
    # HOW? - read elevation from DEM and add to observer height
    # sq brackets for accessing what is in te address
    height0 = dem_data[(r0, c0)] + observer_height
    
    print(height0)










"""
--------------------MAIN CODE BODY----------------------------------------
"""
# open elevation data file
with rio_open("../../data/helvellyn/Helvellyn-50.tif") as dem:
    # set origin for viewshed
    x0, y0 = 330000, 512500
    
    # read data out of band 1 in dataset
    dem_data = dem.read(1)
    
    # convert coords to image space
    row, col = coord_2_img(dem.transform, x0, y0)
    
    #function call
    output = viewshed(x0, y0, 20000, 1.8, 100, dem_data, dem.transform)