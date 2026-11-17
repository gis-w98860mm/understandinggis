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
from numpy import zeros, uint8
from math import floor, ceil
from geopandas import GeoSeries
from shapely.geometry import Point, shape
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from rasterio import open as rio_open
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable
from rasterio.plot import show as rio_show
from matplotlib.pyplot import subplots, savefig
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.colors import LinearSegmentedColormap
from pyproj import Geod
from rasterio.features import shapes

g = Geod(ellps='WGS84')





"""
------------------------------Function Definitions-------------------------------------------------------------
"""

def coord_2_img(transform, x, y):
	""" 
	* Convert from coordinate space to image space using the 
	*   Affine transform object from a rasterio dataset
	"""
	r, c = rowcol(transform, x, y)
	return int(r), int(c)

def get_flood_area(flood_layer, transform, crs):
    """
    Calculate the geodesic area of the flood (in square metres)
    """
    # convert the flooded cells into polygons in the CRS of the dataset
    polygons = [shape(geom) for geom, __ in shapes(flood_layer.astype(uint8), mask=(flood_layer == 1), transform=transform) ]

    # merge them into a single geometry and transform CRS to WGS84 (lat / long)
    flood_geom = GeoSeries(polygons, crs=crs).union_all()
    flood_geom = GeoSeries([flood_geom], crs=crs).to_crs("EPSG:4326").iloc[0] # iloc[0] extracts the only index from the GeoSeries, geometry
	

    # calculate the geodesic area on the WGS84 ellipsoid
    area, _ = Geod(ellps='WGS84').geometry_area_perimeter(flood_geom) # finding the area of the perimeter of the flood_geom polygon - which is all the geometries rolled into one
    
    # abs() because this function can sometimes return a negative value depending on the winding direction of the polygon
    return abs(area)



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
       
       # get next cell to be assessed (removing from to_assess set) 
       r, c = to_assess.pop()
        
       # add it to register of those already assessed
       assessed.add((r, c))
       
       # is the elevation low enough for this cell to be flooded?
       if dem_data[(r, c)] <= flood_extent:
           
           #mark current cell as flooded
           flood_layer[(r, c)] = 1
           
           # Getting to know your neighbours...
           
           # the numbers are for all other neighbours in the 9-cell grid
           for r_adj, c_adj in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
           #get current neighbour
               neighbour = (r + r_adj, c + c_adj)
               
           # make sure the location is within the bounds of the dataset
           # between comparison syntax used here: PRAC6 refer to...
               if 0 <= neighbour[0] < dem.height and 0 <= neighbour[1] <dem.width and neighbour not in assessed:
               #...then add to set of assessment
                   to_assess.add(neighbour)
                   
    return flood_layer
           
                   # what are we doing here?? - using a loop through a pre-defined list of values to describe position of each neighbour relative to a given cell (fine as long as they are always the same)
                   
                   # using these vals - calc location of the current cell in image space
                  
                   # ensuring that the calculated location is within the bounds of the dataset....
                   
                   # the neighbour cell has NOT already been assessed....
                   
                   # if so... add the neighbour to the 'to_assess' set
                   
                   # 3 checks in a single 'if' statement, good, right?! :)
                   
                   #
"""            
-------- valid approaches BELOW BUT not elegant!! creates a list of neighbours that we would have to loop through in order to check IF we have assessed them, and (if not) add to the 'to_assessed' list
"""          

           # better to combine the two operations into a single loop, ELEGANCE... SEE ABOVE!
           # compile a list of valid neighbours
           #neighbours = []										
           #neighbours.append((r, c-1))			# up
           #neighbours.append((r, c+1))			# down
           #neighbours.append((r-1, c))			# left
           #neighbours.append((r+1, c))			# right
           #neighbours.append((r-1, c-1))		# top left
           #neighbours.append((r+1, c+1))		# bottom right
           #neighbours.append((r-1, c+1))		# bottom left
           #neighbours.append((r+1, c-1))		# top right
           
           # COMMON ERROR - do not 'fall off' the edge of the dataset - assessing a cell on the top row and tried one above it? - IndexError!
           
           # compile a list of valid neighbours
           #neighbours = []
           #if c > 0:												# up
           #    neighbours.append((r, c-1))
           #if c < d.height-1:									# down
           #    neighbours.append((r, c+1))
           #if r > 0:												# left
           #    neighbours.append((r-1, c))
           #if r < d.width-1:									# right
           #    neighbours.append((r+1, c))
           #if r > 0 and c > 0:								# top left
           #    neighbours.append((r-1, c-1))
           #if c < d.height-1 and r < d.width-1:		# bottom right
           #    neighbours.append((r+1, c+1))
           #if c < d.height-1 and r > 0:					# bottom left
           #    neighbours.append((r-1, c+1))
           #if c > 0 and r <  d.width-1:					# top right
           #    neighbours.append((r+1, c-1))
    
"""
-------------------------------------MAIN BODY OF CODE-------------------------------------------------------------------------
"""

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
    
    print(output.sum())
    
    
    print(f"Planar Flood area: {output.sum()*dem.res[0]*dem.res[1] / 1000000:.2f}km2") # up arrow = wrong format?!
    
    print(f"Geodesic Flood area: {get_flood_area(output, dem.transform, dem.crs) / 1000000:.2f} km2")
    
"""
------------------------------------PLOTTING THE MAP-----------------------------------------------------
"""

# output image
fig, my_ax = subplots(1, 1, figsize=(16, 10))
my_ax.set_title("Simple Flood Fill Model")

# draw dem
rio_show(
    dem_data,
    ax=my_ax,
    transform = dem.transform,
    cmap = 'inferno',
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

# add flooding
rio_show(
    output,
    ax=my_ax,
    transform=dem.transform,
    cmap = LinearSegmentedColormap.from_list('binary', [(0, 0, 0, 0), (0, 0.5, 1, 0.5)], N=2)
    )

# add origin point
GeoSeries(Point(LOCATION)).plot(
    ax = my_ax,
    markersize = 50,
    color = 'red',
    edgecolor = 'white'
    )

# add a colour bar
fig.colorbar(ScalarMappable(norm=Normalize(vmin=floor(dem_data.min()), vmax=ceil(dem_data.max())), cmap='cividis'), ax=my_ax, pad=0.01)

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
        Patch(facecolor=(0, 0.5, 1, 0.5), edgecolor=None, label=f'Flood Zone ({FLOOD_DEPTH}m)'),
        Line2D([0], [0], marker='o', color=(1,1,1,0), label='Flood Origin', markerfacecolor='red', markersize=8)
    ], loc='lower left')

# save the result
savefig('./out/6.png', bbox_inches='tight')
print("done!")
    
