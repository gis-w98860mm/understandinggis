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
pop_points= read_file("P:/UGIS/data/gulu/pop_points.shp")
water_points = read_file("P:/UGIS/data/gulu/water_points.shp")
gulu_district = read_file("P:/UGIS/data/gulu/district.shp")

print(pop_points)
print(water_points)
print(gulu_district)


#pop_points_geometry = pop_points.iloc[24]
#print(pop_points_geometry)




