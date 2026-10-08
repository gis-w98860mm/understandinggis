from geopandas import read_file, GeoSeries
from matplotlib.pyplot import subplots, savefig, title
from pyproj import Geod

#loading the shapefile of countries - giving a table of 12 columns and 246 rows(1 per country)
world = read_file("P:/UGIS/data/natural-earth/ne_10m_admin_0_countries.shp")

print(world.columns)

#extract the country rows as a GeodataFrame (GDF) object with 1 row
usa = world.loc[(world.ISO_A3 == 'USA')]

print(type(usa))

# extracting the country rows as a GDF object with 1 row
usa_col = usa.geometry
print(type(usa_col))

# extracting the geometry objects themselves from Geoseries
usa_geom = usa_col.iloc[0]
print(type(usa_geom))

mex = world.loc[(world.ISO_A3 == 'MEX')]

print(type(mex))

mex_col = mex.geometry
print(type(mex_col))

mex_geom = mex_col.iloc[0]
print(type(mex_geom))

border = usa_geom.intersection(mex_geom)

#creates map axis object
my_fig, my_ax = subplots(1,1, figsize=(16,10))

#removes axis
my_ax.axis('off')

#plots the border
GeoSeries(border).plot(
    ax = my_ax
    )

#save image
savefig("P:/UGIS/understandinggis/week2/out/first-border.png")

#sets which ellipsoid you would prefer
g = Geod(ellps='WGS84')

#calc the distance between two point locations:
#
#    distance = g.inv(-97.13927161399994, 25.96580638200004, -97.20494055199987, 25.960638733000067)[2]

# 
#    cumulative_distance =+ distance

print(border)

#initialising a variable to hold cumulative length
cumulative_length = 0

#loop through each segment (lines of coords)
for segment in border.geoms:
    distance = g.inv(segment.coords[0][0],segment.coords[0][1],segment.coords[1][0],segment.coords[1][1])[2]
    
    #add distance to cumulative total created earlier
    cumulative_length += distance
    
    print(cumulative_length)