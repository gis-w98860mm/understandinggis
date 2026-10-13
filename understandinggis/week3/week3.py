from math import sqrt 

def spherical_distance(x1, y1, x2, y2):
    #this is indented and should be the code block that runs when the line is ran
    distance = sqrt((x1 - x2)**2 + (y1-y2)**2) 
    return distance

distance = spherical_distance(345678, 456789, 445678, 556789)
#finding a random distance
print(distance)

from geopandas import read_file 

#read in shapefiles, ensure CRS are all the same
pop_points = read_file("P:/UGIS/data/gulu/pop_points.shp")
water_points = read_file("P:/UGIS/data/gulu/water_points.shp").to_crs(pop_points.crs)
gulu_district = read_file("P:/UGIS/data/gulu/district.shp").to_crs(pop_points.crs)

#projecting all the objects to EPSG - you can use this number on EPSG.io/21096 to find the local datum and zone!
pop_points.crs.to_epsg()
water_points.crs.to_epsg()
gulu_district.crs.to_epsg()

#printing the tables for visual clarity
print(pop_points.crs.to_epsg())
print(water_points.crs.to_epsg())
print(gulu_district.crs.to_epsg())

#practicing the .iloc function within the tables
#pop_points_geometry = pop_points.iloc[3, 3]
#print(pop_points_geometry)

#practicing using geopandas to estimate most suitable UTM projection for dataset
#print(water_points.estimate_utm_crs(datum_name='Arc 1960'))

#read in the water_points dataset and trsf it to the same CRS as pop_points




