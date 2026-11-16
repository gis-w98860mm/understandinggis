# -*- coding: utf-8 -*-
"""
Created on Mon Nov 16 14:12:29 2026

@author: w98860mm
"""

"""
-----------IMPORTS-----------------------
"""
from rasterio import show as rio_show
from rasterio import open as rio_open
from rasterio.transform import rowcol

"""
---------------------FUNCTION DEFINITION-------------------------------
"""
def viewshed()
    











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
    output = viewshed(x0, y0, 20000, 1,8, 100, dem_data, dem.transform)