from math import sqrt 

def spherical_distance(x1, y1, x2, y2):
    #this is indented and should be the code block that runs when the line is ran
    distance = sqrt((x1 - x2)**2 + (y1-y2)**2) 
    return distance

distance = spherical_distance(345678, 456789, 445678, 556789)
#finding a random distance
print(distance)

from geopandas import read_file 
import geopandas as gpd


pop_points = read_file("P:/UGIS/data/gulu/pop_points.shp")
water_points = read_file("P:/UGIS/data/gulu/water_points.shp")
gulu_district = read_file("P:/UGIS/data/gulu/district.shp")
#processing shapefiles

#estimate correct UTM CRS using district boundary
utm_crs = water_points.estimate_utm_crs()

print("estimated UTM CRS", utm_crs)


gulu_district = gulu_district.to_crs(utm_crs)#.to_epsg()
pop_points = pop_points.to_crs(utm_crs)#.to_epsg()
water_points = water_points.to_crs(utm_crs)#.to_epsg()
#applying elements of these shapefiles to an EPSG/UTM coordinates reference system


print(gulu_district)
print(pop_points)
print(water_points)


print(water_points.estimate_utm_crs(datum_name='Arc 1960'))
#geopandas uses a function that automates finding the zone and datum combination




