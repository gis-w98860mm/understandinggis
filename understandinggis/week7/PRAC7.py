# -*- coding: utf-8 -*-
"""
Created on Mon Nov  9 14:04:19 2026

@author: w98860mm
"""
from rasterio import open as rio_open
from rasterio.plot import show as rio_show
from matplotlib.pyplot import subplots, savefig
from rasterio.transform import rowcol
from numpy import zeros
from matplotlib.colors import LinearSegmentedColormap

def coord_2_img(transform, x, y):
	""" 
	* Convert from coordinate space to image space using the 
	* 	Affine transform object from a rasterio dataset
	"""
	r, c = rowcol(transform, x, y)
	return (int(r), int(c))


# open the raster dataset - everything within indent is using the dem dataset
with rio_open("../../data/helvellyn/Helvellyn-50.tif") as dem:

    # read the data out of band 1 in the dataset
    dem_data = dem.read(1)

    # create a new band of raster data the same size - new empty raster dataset -- returns as a tuple! - height, width = IMG SPACE!! REMEMBER THIS ORDERRRRR!!! .shape does this for us
    output = zeros(dem_data.shape)
    
    # convert coords to image space
    row, col = coord_2_img(dem.transform, 334170, 515165)
    
    
    # set the corresponding cell to 1!
    dem_data[dem.index(334170, 515165)] = 1




    
#plot dataset
fig, my_ax = subplots(1, 1, figsize=(16, 10))


fddfffdf

# add DEM
rio_show(
dem_data,
ax=my_ax,
transform = dem.transform,
cmap='inferno'
)

# add empty layer
rio_show(
output,
ax=my_ax,
transform=dem.transform,
cmap = LinearSegmentedColormap.from_list('binary', [(0, 0, 0, 0), (0, 0.5, 1, 0.5)], N=2),
)

# ^^ creates a new linearsegmentedcolourmap - a standard colour map whre values are related to 2+ colours ^^
# ^^ .from_list creates the map from a list of colours - tuples of 4 values, seen above, HOW MANY COLOURS?! - simple. 'n' argument! ^^
# ^^ provide a list as the second argument, give new colourmap a name: 'binary' ^^

# our colourscheme has two colours - 0 = semi transparent black, 1 = semi opaque blue

#save resulting map
savefig('./out/6.png', bbox_inches='tight')
