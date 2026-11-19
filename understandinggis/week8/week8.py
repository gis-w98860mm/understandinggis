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
from numpy import zeros, column_stack
from skimage.draw import line, circle_perimeter
from math import hypot, floor, ceil
from geopandas import GeoSeries
from shapely.geometry import Point
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.colors import Normalize, LinearSegmentedColormap
from matplotlib.cm import ScalarMappable
from rasterio.plot import show as rio_show
from matplotlib.pyplot import subplots, savefig
from matplotlib_scalebar.scalebar import ScaleBar
from time import perf_counter

# set start time
start_time = perf_counter()	

"""
----------ARGUMENTS FOR FUNCTIONS AND WHAT THEY DO....-----------------
"""
# x0, y0 - point of origin in which viewshed starts from
# radius_m - radius of viewshed in metres
# observer_height - height in metres of the observer for whom the viewshed will be calc'd
# target_height - height of target to which viewshed will be calc'd
# dem_data - DEM data (band from rasterio dataset)
# transform - instance of affine class that can be used to convert between coord and IMG space

#-----------------------------------------------------------------------------------
#LINE OF SIGHT FUNCTION...

# r0: row coord of pixel at start of line (IMG SPACE)
# c0: column coord of pixel at start of line (IMG SPACE)
# height0 = elevation + height of pixel @ start of line (m)
# r1: row coordinate of the pixel at the end of the line (IMG SPACE)
# c1: column coordinate of the pixel at end of line (IMG SPACE)
# height1: height of pixel at end of line
# radius: radius of viewshed (IMG SPACE)
# DEM_DATA: DEM data (band from rasterio dataset)
# transform: convert between coord and IMG space
# output: output dataset in which new data will be added
"""
---------------------------ADJ HEIGHT------------------------------------------------------------
"""

def adjust_height(height, distance, earth_diameter=12740000, refraction_coefficient=0.13):
    
    # adj - look at equation in notes!
    adj_height = height - ((distance)**2 / earth_diameter) * (1 - refraction_coefficient)

    return adj_height



"""
--------------------------DO WE NEED A DISTANCE CALC FUNCTION? NO?-------------------------------------
"""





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
-------------------DEFINING LINE OF SIGHT FUNCTION----------------------------------------------
"""
# loop along the line from (r0, c0) to (r1, c1) and calc slope: change in 'y' / change in 'x' at each cell
# IF greater than any previous slope value (chnge in 'y' / chnge in 'x'), then cell is visible = SET TO 1
# ELSE: keep at 0

# Getting started...
# set a variable to hold the largest slope (change in y / change in x) so far... loop through each cell on the line (ignoring the first cell, we know this is visible!)
# because the value could be positive or negative (looking up/downhill) we will initialise our tracking variable to NEGATIVE INFINITY (SPECIAL VALUE guaranteed to be smaller than all other numbers Python can hold)

def line_of_sight(r0, c0, height0, r1, c1, height1, radius, dem_data, transform, output):
    #initialise variable for biggest change in 'y' /change in 'x' (dydx)
    max_dydx = -float('inf')
    
    # loop along pixels in the line (excl first)
    for r, c in column_stack(line(r0, c0, r1, c1))[1:]:
        
       # calculate distance travelled so far in pixels
       dx = hypot(c0 - c, r0 - r)
       
       # if we go too far, or go off the edge of the data, STOP - adding to stop the loop when it reaches the desired radius
       # why? - we used a larger radius to calculate the endpoint in order to increase the line density
       if dx > radius or not 0 <= r < dem_data.shape[0] or not 0 <= c < dem_data.shape[1]:
            break
        
    # NOW we must find slope value which we do twice (once for base that we are looking at, one for tip)
    # when assessing visibility for the object of this cell - MUST use tip (object will actually be located there)
    # BUT...when testing visibility of object further down the line, we want to account for ground lvl at that location (object will not be there to block visibility)
    
       # calc current value for dy / dx
       #base_dydx = (dem_data[(r, c)] - height0 / dx)
       #tip_dydx = (dem_data[(r, c)] + height1 - height0) / dx
       
       # current value for dydx, with correction for atmospheric refraction
       new_base_dydx = (adjust_height(dem_data[(r, c)], dx * transform[0]) - height0) / dx
       new_tip_dydx = (adjust_height(dem_data[(r, c)] + height1, dx * transform[0]) - height0) / dx
    # test if dy / dx was biggest so far, if so, update cell in output surface accordingly, we can then return frshly edited output to viewshed function!
    # we will add rest of lines of sight to it, before returning to our main code block to draw result
       
       # if the tip dydx is bigger than the previous max, it IS visible
       if (new_tip_dydx > max_dydx):
           output[(r, c)] = 1
           
       # if the base dydx is bigger than previous max...UPDATE
       max_dydx = max(max_dydx, new_base_dydx)
       
    # return updated output surface
    return output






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

    # creating an output raster dataset
    output = zeros(dem_data.shape)
    
    # set value of viewshed origin to 1 in output
    output[(r0, c0)] = 1
    
    # NOW...calculate the circle, pass each cell to line of sight function before returning output dataset to be added to map
    
    # get pixels in perimeter of the viewshed
    for r, c in column_stack(circle_perimeter(r0, c0, radius_px)):
        
        #calc line of sight to each pixel, pass output, and get a new one back each time
        output = line_of_sight(r0, c0, height0, r, c, target_height, radius_px, dem_data, transform, output)
        
    
    # return resulting viewshed
    return output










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
    
    

"""
----------------------------DRAWING A MAP-------------------------------------------------
"""

# output image
fig, my_ax = subplots(1, 1, figsize=(16, 10))
my_ax.set_title("Viewshed Analysis")

	# draw dem
rio_show(
	dem_data,
	ax=my_ax,
    transform = dem.transform,
	cmap = 'viridis',
	)

	# draw dem as contours
rio_show(
	dem_data,
	ax=my_ax,
	contour=True,
	transform = dem.transform,
	colors = ['white'],
	linewidths = [0.5],
	)

	# add viewshed
rio_show(
	output,
	ax=my_ax,
	transform=dem.transform,
	cmap = LinearSegmentedColormap.from_list('binary_viewshed', [(0, 0, 0, 0), (1, 0, 0, 0.5)], N=2)
	)

	# add origin point
GeoSeries(Point(x0, y0)).plot(
	ax = my_ax,
	markersize = 60,
	color = 'black',
	edgecolor = 'white'
	)

	# add a colour bar
fig.colorbar(ScalarMappable(norm=Normalize(vmin=floor(dem_data.min()), vmax=ceil(dem_data.max())), cmap='viridis'), ax=my_ax, pad=0.01)

	# add north arrow
x, y, arrow_length = 0.97, 0.99, 0.1
my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
	arrowprops=dict(facecolor='black', width=5, headwidth=15),
	ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

# add scalebar
my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower right"))

# add legend for point
my_ax.legend(
	handles=[
		Patch(facecolor=(1, 0, 0, 0.5), edgecolor=None, label=f'Visible Area'),
		Line2D([0], [0], marker='o', color=(1,1,1,0), label='Viewshed Origin', markerfacecolor='black', markersize=8)
	], loc='lower left')

# save the result
savefig('./out/7.png', bbox_inches='tight')
print("done!")







    
    
    
    
# report runtime
print(f"completed in: {perf_counter() - start_time} seconds")
    