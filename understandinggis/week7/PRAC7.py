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
    





    
#plot dataset
fig, my_ax = subplots(1, 1, figsize=(16, 10))
    
# add DEM
rio_show(
dem_data,
ax=my_ax,
transform = dem.transform,
)

# add empty layer
rio_show(
    output,
    ax=my_ax,
    transform=dem.transform
    )


#save resulting map
savefig('./out/6.png', bbox_inches='tight')
