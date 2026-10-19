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

