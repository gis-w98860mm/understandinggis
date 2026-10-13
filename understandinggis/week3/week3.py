from math import sqrt 

def spherical_distance(x1, y1, x2, y2):
    #this is indented and should be the code block that runs when the line is ran
    distance = sqrt((x1 - x2)**2 + (y1-y2)**2) 
    return distance

distance = spherical_distance(345678, 456789, 445678, 556789)
#finding a random distance
print(distance)

from geopandas import read_file
from shapely import STRtree

#read in shapefiles, ensure CRS are all the same
pop_points = read_file("P:/UGIS/data/gulu/pop_points.shp")
water_points = read_file("P:/UGIS/data/gulu/water_points.shp").to_crs(pop_points.crs)
gulu_district = read_file("P:/UGIS/data/gulu/district.shp").to_crs(pop_points.crs)
#read in the water_points dataset and trsf it to the same CRS as pop_points

#projecting all the objects to EPSG - you can use this number on EPSG.io/21096 to find the local datum and zone!
pop_points.crs.to_epsg()
water_points.crs.to_epsg()
gulu_district.crs.to_epsg()

#printing the CRS for visual clarity on them being synced up!
#print(pop_points.crs.to_epsg())
#print(water_points.crs.to_epsg())
#print(gulu_district.crs.to_epsg())

#practicing the .iloc function within the tables
#pop_points_geometry = pop_points.iloc[3, 3]
#print(pop_points_geometry)

#practicing using geopandas to estimate most suitable UTM projection for dataset
#print(water_points.estimate_utm_crs(datum_name='Arc 1960'))


#first attempt at creating the polygon 
#polygon = gulu_district.geometry.iloc[0]
#print(polygon)

#for water_points in gulu_district:
   # water_points.within(gulu_district.geometry)
    
print(water_points.geometry)

#print(f"population points: {len(pop_points)}")
#print(f"Initial wells: {len(water_points)}")
#we are exploring how many wells and pop points we have!

#get the geometries from the water points geodataframe as a list
#geoms = water_points.geometry.to_list() BUT reassign geoms to precise_matches to rebuild the spatial index
geoms = water_points.geometry.to_list()

#initialise an instance of STRtree using the geometries
idx = STRtree(geoms)

#extracts all of the geometries from the water points geodataframe, converting from a Pandas.series list to a list
#-recognisable to python with a '.to_list()' function

#this then calcs a bounding box (smallest rectangle aligned to axis of CRS that contain a feature) for each water point
#- geometry and load it into the spatial index

#Spatial Index LOADED!
#Now, filter the wells dataset to exclude all boreholes outside of the Gulu District (defined by 'district' polygon):

#1) get the spatial index representing boreholes
#2) Use to very quicly return Index [ID] numbers of all boreholes that are contained within the bounding box of 'district'
#3) Query the gdf with .iloc to return rows that match list of ID numbers
#4) Topological '.within' test to assess whether each geometry in the smaller subsequent dataset is inside or not
#5) Rebuild spatial index to only include those features within the district polygon

#get one and only polygon from district dataset
polygon = gulu_district.geometry.iloc[0]

#how many rows are we starting with?
print(f"Initial wells: {len(water_points.index)}")

#acquiring the list of ID's/wells that intersect the bounds of the district
possible_matches_index = idx.query(polygon)

# use the indexes (ID's) within 'possible_matches_index' to extract possible matches from the gdf
possible_matches = water_points.iloc[possible_matches_index]

#now how many rows are left? - further filtering INTERSECT
print(f"Filtered wells: {len(possible_matches.index)}")
#How do we work this out? Print the length of one column using the index (list of ID's corresponding to each row 0,1,2)
# Any column would do, but we use index, as this is guaranteed in every dataset!

#FINALLY - the smaller dataset...do a '.within()' query to return a boolean list of vals - one for each row describing
#- it is in the polygon or not - to do this, we must use a '.loc' query - taking boolean instead of 'iloc()' (only indexes)

#search possible matches for precise matches using slower, but more precise method

precise_matches = possible_matches.loc[possible_matches.within(polygon)]

#how many rows of water_points are left? - further filtering WITHIN
print(f"Filtered wells: {len(precise_matches.index)}")

#We have filtered number of wells down to 744 boreholes - but spatial index no longer matches it!
# WE must rebuild the spatial index using new smaller dataset

precise_matches_index = idx.query(polygon)
idx = STRtree(geoms)
geoms = precise_matches.geometry.to_list()

precise_matches = precise_matches.loc[precise_matches.within(polygon)]




