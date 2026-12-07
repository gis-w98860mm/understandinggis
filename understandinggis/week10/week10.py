# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 00:25:21 2026

@author: Matth
"""

"""
---------UNDERSTANDING PARALLEL PROGRAMMING-------------------------
"""


"""
------------------WEEK 5: Evaluate Distortion ---- We want 10k samples! --------------------
"""
#importing the trigonometry function
from math import sin, cos, tan, radians, hypot, sqrt
from geopandas import read_file
from pyproj import Geod, Transformer, CRS
from numpy.random import uniform
from numpy import arange
from shapely.geometry import Polygon 
from matplotlib.patches import Patch
from matplotlib.pyplot import subplots, savefig
from matplotlib_scalebar.scalebar import ScaleBar
from shapely import intersection, union
from itertools import repeat
from pandas import DataFrame
from time import perf_counter
from week5 import evaluate_distortion
from os import process_cpu_count
from concurrent.futures import ProcessPoolExecutor # helps parallelise the code - modern and high-level interface
from multiprocessing import get_context
# a lower and older example is available in the multiprocessing library - Jonny used this in original Green View Index calculation!!


"""
--------------DEF FUNCTIONS-----------------------------
"""
def distortion_worker(geo_string, proj_string, g, minx, miny, maxx, maxy, minr, maxr, n):
    """construct a transformer and evaulate distortion """
    
    # construct transformer
    transformer = Transformer.from_crs(CRS.from_proj4(geo_string), CRS.from_proj4(proj_string), always_xy = True)
    
    # calc distortion with 10k samples and return
    return evaluate_distortion(g, transformer, minx, miny, maxx, maxy, minr, maxr, n)
    


        
"""
--------------END WEEK 5---------------------------------------
"""

"""
-------------START WEEK 10------------------------------------------
"""

"""
* Script to evaluate which of the Equal Area projections recommended by 
*		projectionwizard.org is the best for use in Iceland
"""

if __name__ == "__main__":
    
    #set projected CRS's to evaluate for distortion (ALL EQUAL AREAS from projectionwizard.org)
    projections = [
        {'name':'Mollweide', 'proj':'+proj=moll +lon_0=0 +datum=WGS84 +units=m +no_defs'},
        {'name':'Hammer', 'proj':"+proj=hammer +lon_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Equal Earth', 'proj':"+proj=eqearth +lon_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Eckert IV', 'proj':"+proj=eck4 +lon_0=0 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Wagner IV', 'proj':"+proj=wag4 +lon_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':'Wagner VII', 'proj':"+proj=wag7 +lon_0=0 +datum=WGS84 +units=m +no_defs"}]
    
    # set geographical proj string and ellps (should be same)
    geo_string = "+proj=longlat +datum=WGS84 +no_defs"
    g = Geod(ellps='WGS84')
    
    # load shapefile of countries and extract country of interest
    world = read_file("../../../data/natural-earth/ne_10m_admin_0_countries.shp")
    
    # set country using country code
    country = world.loc[world.ISO_A3 == "ISL"]
    
    # get bounds of country
    minx, miny, maxx, maxy = country.total_bounds
    
    # start timer
    start = perf_counter()
    
    #initialise a PyProj Transformer to trsf coordinates
    results = DataFrame(projections)
    
    # we now want to run all projections through the distortion worker function to eval distortion, and store results in the 'results' dataframe. Simple!
    
    # so far in course, we would code it like this:
        # for idx, p in results.iterrows():
            
            #get proj string
            # proj_string = p['proj']
            
            # calc distortion and load into dataframe
            # results.loc[idx, ['Ep', 'Es', 'Ea']] = distortion_worker(geo_string, proj_string, g, minx, miny, maxx, maxy)
            
    """------------------------------------------------------ THIS WEEK? A DIFFERENT APPROACH ----------------- """
    
    # use map() - built in function used to call a function multiple times using diff arguments
    
    # how does it work??? - SIMPLE. give function you want to call as first argument, then give it a collection (list of values) for each argument
    
    #WHAT DOES THIS DO?! - runs the function using the arguments in position 0 of list, then position 1, then 2, so on...
    
    # some arguments DO NOT change between calls, need to be repeated - prev - list and multiply - ['x']*3 
    
    # this time... repeat() from itertools library, iterator, repeats same vals or object for as long as is needed
    
    # OUR CASE - 10 arguments, only one of whichb proj_string should actually change between function calls - repeat() generates arguments for other nine
    
    # then set up all of function calls + arguments for each process to use - BUT FIRST - enter context of ProcessPoolManager using a 'with' statement
        
    # open ProcessPoolExecutor and loads into a variable 'executor'
        
    # inside this 'with' statement - use executor.map() - just like normal map - calls a given function ('distortion worker') multiple times
    # each iteration with diff arguments, using a collection of vals for each argument - DIFF? - executor map is that each version runs in a diff process

    """
    ---------------------PARALLELISING YOUR CODE--------------------------------------------------------
    """
    # HOW DOES OUR CODE RUN IN PARALLEL?! simple. we want each of our processes to call distortion_worker at the same time
    # instead of one after another
    # how many processes we CAN use - number available on the CPU, or # of jobs we need doing
    
    # one process per CPU core (no more processes than we have projections!)
    n_processes = min(process_cpu_count(), len(results.index))
    
    print(f"Launching {n_processes} processes...\n")
    
    """
    --------BACK TO CODE........------------------------------------------------------------------------
    """

    
    with ProcessPoolExecutor(max_workers=n_processes, mp_context=get_context("spawn")) as executor:
    
        # call the distortion worker once for each projection
        distortions = map(distortion_worker, 
        repeat(geo_string),     # geo_string
        results['proj'],        # proj_string
        repeat(g),              # g
        repeat(minx),           					# minx (COMPLETE THIS LINE)
        repeat(miny),           					# miny (COMPLETE THIS LINE)
        repeat(maxx),           					# maxx (COMPLETE THIS LINE)
        repeat(maxy),           					# maxy (COMPLETE THIS LINE)
        repeat(10000),          # minr
        repeat(1000000),        # maxr
        repeat(10000)           # 'n' - which is 10000 times - how many times we want it to RUN!!!
        )
       
    
    

    
    # load the results (one (Ep, Es, Ea) tuple per projection) into the dataframe
    results[['Ep', 'Es', 'Ea']] = list(distortions)

    # print the results, sorted by area distortion
    print(results.drop('proj', axis=1).sort_values('Ea'))
    print(f"Completed in {perf_counter() - start:.2f} seconds.")
    
    

    
    
    

    
    






