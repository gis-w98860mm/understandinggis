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
#open dataset of all countries across the world
world = read_file("P:/UGIS/data/natural-earth/ne_10m_admin_0_countries.shp")

uk = world[(world.ISO_A3 == 'GBR')].to_crs(epsg=27700).geometry.iloc[0]
#extract the UK from the dataset using the ISO_A3 initialism, project + extract the geometry - this is how we pull different pieces of the dataset

#reporting the geometry type - in this case it is multipolygon! - CORRECT!
print(f"geometry type: {uk.geom_type}")

