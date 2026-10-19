#if condition:
#this code only runs if the condition was true!
  
#name = 'Matt'
# INITIALISE THE VARIABLE FIRST
#if name == 'Matt':
#    print('Hi Matt!')
# '==' IS ASKING FOR A BOOLEAN VALUE - if the variable is true or false - does it meet criteria?

#now apply to a geographic variable!
#if point.within(france_geom):
#    print('Ca va!')
    
#name = 'Fred'

#if name == 'Matt':
   # print('Yes Matt!') #this name is tested: T/F

#elif name == 'Tom':
   # print('Eyyyyyyyyy')
    
#else:
   # print('What the damn hell you doin here?!')
    
#population = 2000000000

#if population > 1000000000:
#    print('Holy moly!')
    
#elif population > 1000000:
#    print('Okay I could live here...')
    
#else:
#    print('Are you kidding me?!')

#you can join lists together!
#list_a = [1, 2, 3] 
#list_b = ['a','b','c']
#list_c = list_a + list_b
#print(list_c)

# now time for the practical...
from geopandas import read_file
from sys import exit
#open dataset of all countries across the world
world = read_file("P:/UGIS/data/natural-earth/ne_10m_admin_0_countries.shp")

uk = world[(world.ISO_A3 == 'GBR')].to_crs(epsg=27700).geometry.iloc[0]
#extract the UK from the dataset using the ISO_A3 initialism, project + extract the geometry - this is how we pull different pieces of the dataset

#reporting the geometry type - in this case it is multipolygon! - CORRECT!
print(f"geometry type: {uk.geom_type}")
#this accesses the .geom_type property - stores (lineString, point, polygon properties!)
# you are printing with an 'f' string - prints text based on the data identified.
# knowing the type of an object is SO important for analysis - you can't use a .within() for a LineString!!!
# good practice to combine the .geom_type property with a conditional statement - ensure that your code is ROBUST if the analysis depends on geometry!

#if uk.geom_type == 'MultiPolygon':
    #anything within this block of code wouold only run if the geometry was a multipolygon
    
# BUT BUT BUT why is the UK a multipolygon? - made up of multiple territories - NORTH IRELAND
# 'multi' - can hold 1+ geometry in the same feature
# multipolygons contain lists of individual polygon objects - accessed using .geoms property

# we want to extract mainland Great Britain from the 'uk' multipolygon - remove other polygons such as North Ireland!
# HOW?! simple. loop through each polygon (via the .geoms property), then use the .area property to calc area - ONLY APPLICABLE TO multipolygons!
# we add a FAILSAFE - quit the analysis if we are dealing with anything other than a multipolygon:
if uk.geom_type != 'MultiPolygon':
        print("Geometry is not a MultiPolygon, exiting...")
        exit()
#look before you leap programming...checking to make sure we are not gonna make an error - YA DUMMY! DUMMYPROOFING
#.geom_type is the conditional statement to ensure it is only a multipolygon!
# '!=' MEANS not equal to! if you didn't already get that YA DUMMY!
# potential for if-elif-else statements? if criteria is not met!

#working out which of it's polygons are the largest

#initialise the variables to hold coords + area of largest polygon - making your dropbox!!
biggest_area = 0
coord_list = []

# we are then looping through each polygon in multi to see the biggest in mainland GBR
for poly in uk.geoms:
    #if it is biggest so far?
    if poly.area > biggest_area:
    #store the new value for biggest area
        biggest_area = poly.area
        
        #store the coords of the biggest polygon into this EMPTY LIST YA DUMMEH
coords_list = list(poly.boundary.coords)
#print(coords_list) # creating and outputting a list of predefined coordinates that define the boundary for the largest polygon within this multipolygon!
#biggest_area_km = biggest_area / 100000000
print(biggest_area)
# how do we use .geoms here? we access the uk multipolygon and iterate over the underlying list of polygons within
# what the hell is list(poly.boundary.coords)?? Simple. extracts the boundary of the polygon (boundary interior) using the .boundary() and then extracts the relevant coords that define this polygon boundary! with .coords()
# we then use list() to .... well.. you know!
# last bit we convert to kilometres...well done mate!

#PREPARE FOR GENERALISATION!
#Visvalingam-Whyatt algorithm - reduces a line to a defined # of nodes (points along line) (or vertices) - % of nodes that will be removed!

#we are setting the % of nodes that we want to remove 
SIMPLIFICATION_PERC = 98

#ensure minimum 3 nodes (minimum required for a polgyon)
n_nodes = int(len(coord_list) / 100.0 * (100 - SIMPLIFICATION_PERC))
#int() function converts a specified value into an integer number - FYI

#NOW. we must ensure that there are minimum 3 nodes with this beauty
if n_nodes < 3:
    exit()
    
# NOTE! we are using a conditional statement - to ensure we have a MINIMUM of 3 nodes - think to triangles within Visvalingam-Whyatt algorithm
# why is the variable 'SIMPLIFICATION' used - we can interchange the desired level of simplification - easier than if we'd have hard-coded '98' into the script
# DONT REPEAT YOURSELF - this variable stops us from repeating the desired simplification % and thus prevents mistakes
# ELEGANT CODING!!! keep in mind FOR ASSESSMENTS


    


