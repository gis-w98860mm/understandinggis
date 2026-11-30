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


DSM_PATH = "../data/bolton/bolton_dsm.tif"
TREES_PATH = "../data/bolton/bolton_trees_resample.tif"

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


        # convert observer location to raster (row/col)
        r0, c0 = coord_2_img(transform, x0, y0)

        # radius in pixels (use absolute of pixel x-scal, assumes square pixels)
        radius_px = int(radius_m / abs(transform[0]))

        # observer absolute elevation: DSM value at observer + observer height
        observer_abs_elev = dsm_data[r0, c0] + observer_height

        # collect visible coords in a set (avoid dupes)
        visible = set()

        # add observer location
        visible.add((int(r0), int(c0)))

        # iterate perimeter points to cast rays
        for rr, cc in column_stack(circle_perimeter(r0, c0, radius_px)):
        
            # for each line, get visible coords and add to set
            for rc in line_of_sight_coords(r0, c0, observer_abs_elev, int(rr), int(cc), radius_px, dsm_data):
                visible.add(rc)
        
            
        # we are keeping a list of indexes (row, col) of each of the visible cells

        # extract rows and cols from the visible list of tuples using zip() and unpacking operator (*)
        # unpacking operator (*) removes individual tuples from the set, each pixel location is passed as a separate argument to zip() (rather than the set being passed as a single argument)

        # zip() then transposes those pixels from a set of coord pairs to a separate list of rows and cols
        
        # convert to numpy arrays
        rows, cols = zip(*visible)
        
        
        # use variable expansion to store two lists into two variables (rows, cols = ) and convert into numpy arrays with the datatype set to integer (int)
        rows = array(rows, dtype=intp) # intp is the default integer type used by the system...
        cols = array(cols, dtype=intp)

        # THEN... use those lists of pixel locations to count the visible cells and how many contain trees (1 or 0 from trees_data) - these values are what you need to calc GVI!


        # count visible (rows, cols) tree (==1) pixels
        visible_trees = np_sum(trees_data[rows, cols] == 1)

        # count total visible pixels (convert to float to avoid rounding in final result)
        visible_cells = float(len(rows))

        # return a GVI index value (proportion of visible cells that are tree pixels)
        return visible_trees/visible_cells


    except Exception as e:
        print(f"ERROR: GVI failed for point {x0},{y0}: {e}")
        return nan

            


"""
-----------------------WHATS HAPPENING HERE?? SIMPLE-----------------------------------------------------
"""
# use a try-except, so that if one school fails, it doesn't stop the others...
# simple checks to ensure the point is actually located within dataset - return NaN if not (not a number!)
# calc radius - of viewshed in coord space (as required from the from_bounds function) radius (m) + 2x the resolution + 2 pixel buffer to make sure we do not fall off the edge of the dataset
# define a rasterio.Window object, using from_bounds() function - we give the min and max row and column (location +- radius)
# clip this to the bounds of the actual dataset using .intersection() - don't fall off!
# pass the resulting window to the .read() function of dsm and trees to extract only relevant part of the dataset into RAM, also get the affine transform object for the window (diff to the full dataset)

"""
-----------------------------CODE----------------------------------------------------
"""



if __name__ == "__main__":
    
    schools = read_file('../data/bolton/primary_schools.shp')
    
    # start timer
    start = perf_counter()
    
    # how many processs are we launching? (smaller of available number of CPU or number of schools?)
    # one process per CPU core (no more processes than we have schools)
    n_processes = min(process_cpu_count(), len(schools.index))
    print(f"Launching {n_processes} processes...\n")
    
    with ProcessPoolExecutor(max_workers=n_processes, mp_context=get_context("spawn")) as executor:
        
        #map function onto every school, each in a separate process
        results = executor.map(gvi_worker, schools.geometry.x, # x0
                                          schools.geometry.y, #y0
                                          repeat(800), #radius_m
                                          repeat(1.7), # observer height
                                          repeat(DSM_PATH), #dsm path
                                          repeat(TREES_PATH))
    
        # load results into schools Gdf
        schools["gvi"] = list(results)
        
    print(f"{len(schools.index)} Schools analyzed in {perf_counter() - start:.2f} seconds.")
    
    
    
    # open the trees dataset for plotting
    with rio_open(TREES_PATH) as trees:

        # Plot DEM + GVI points
        fig, my_ax = subplots(1, 1, figsize=(16, 10))
        my_ax.set_title("Green Visibility Index (GVI) per school")

        # show trees raster as context (transparent)
        rio_show(
            trees,
            ax=my_ax,
            transform = trees.transform,
            cmap = 'Greens',
            alpha=0.4,
        )

    # Plot schools coloured by computed GVI
    schools.plot(
        ax = my_ax,
        column='gvi',
        cmap = 'Greens',
        markersize = 120,
        edgecolor = 'black',
    )

    # add a colour bar for GVI
    if schools["gvi"].notna().any():
        fig.colorbar(
            ScalarMappable(norm=Normalize(vmin=schools["gvi"].min(), vmax=schools["gvi"].max()), cmap='Greens'),
            ax=my_ax,
            pad=0.01,
            label="GVI"
        )

    # add north arrow
    x, y, arrow_length = 0.97, 0.99, 0.1
    my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
        arrowprops=dict(facecolor='black', width=5, headwidth=15),
        ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

    # add scalebar
    my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower right"))

    # output
    savefig('./out/9-simple.png', bbox_inches='tight')

    print("done!")

"""   
-------------MAPPING------------------------------------------------------------
"""






        
        
        







