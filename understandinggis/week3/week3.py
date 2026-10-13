from math import sqrt
def distance(x1, y1, x2, y2):

    return sqrt((x1 - x2)**2 + (y1 - y2)**2)

from geopandas import read_file
from shapely import STRtree
from shapely import buffer
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.pyplot import subplots, savefig, title
# adding all the imports I need to do what I need to do, do this incrementally and keep adding through the process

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



# ** HOW CAN WE MAKE THE PROCESS MORE EFFICIENT?! **

water_points.sindex # - construct spatial index quickly

#report # of wells before operation
print(f"Initial wells: {len(water_points)}")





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

#get one and only polygon from district dataset - ADD the buffer to account for nearest wells outside gulu_district
polygon = gulu_district.geometry.iloc[0].buffer(10500)
#how many rows are we starting with?
#print(f"Initial wells: {len(water_points.index)}")



# ** MAKING THE PROCESS FASTER ** EXTRA ***
# get the indexes of wells within district polygon
precise_matches = water_points.loc[water_points.within(polygon)]

#report how many wells there are after operation
#Sprint(f"Filtered wells: {len(water_points)}")

#**THIS APPROACH SKIPS POSSIBLE MATCHES ALTOGETHER!!** EXTRA ***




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

#precise_matches = water_points.loc[water_points.within(polygon)]

#how many rows of water_points are left? - further filtering WITHIN
print(f"Filtered wells: {len(precise_matches.index)}")

#We have filtered number of wells down to 744 boreholes - but spatial index no longer matches it!
# WE must rebuild the spatial index using new smaller dataset
idx = STRtree(precise_matches.geometry.to_list())

#we want to loop through each pop point, calculating the nearest water point (spatial index = speedier!) and determine distance 
#loop through gdf (geoDataFrame) called 'gdf' using iterrows, remember variable expansion (ID, row (single row of data))
#**BELOW IS AN EXAMPLE:**
#gdf = precise_matches
#for id, row in gdf.iterrows():
   # print(id) # printing index value (row number typically) of current row
   # print(row.geometry) # printing the geometry of the current row
   # print(row.name) # print out the contents of a column called 'name'
    #print(row['name']) # an alternate way to print the contents of a column called 'name'

#defining an empty list as 'distances'
distances = []

#looping through each population point

#2) Use resulting index number to get relevant row using '.iloc'
#3) Measure the distance between current population point and nearest borehole, append result to the distanceslist 
#- initialised outside the loop
#for id, house in pop_points.iterrows():
   #nearest_well_index = idx.nearest(house.geometry) #1) index of nearest well to current population point (house), extracting the one and only value from the list)
    # get index of nearest well to the current population point using the .nearest() function of the STRtree object
   # nearest_well = precise_matches.iloc[nearest_well_index].geometry.geoms[0]

# **VECTORISED FORMAT **
_, distances = precise_matches.sindex.nearest(pop_points.geometry, return_all=False, return_distance=True)

    
#distances.append(distance(house.geometry.x, house.geometry.y, nearest_well.x, nearest_well.y))
# ^ what the hell is goin on 'ere! - simple. you have defined a variable distance(), and you are literally slotting the coordinates of the houses and nearest wells - and looping this through the GDF with .iterrows()
#print(type(nearest_well))
#wells are returned as MULTIPOINT! GAH! 
#multipoint is a collection of individual point objects 
#use the '.geoms' property to return all of the points in the multipoint as a list

 #we then measure the distace using distance() from part 1 and append the result to my distances list using distances.append()
print(distances[:5])
#this is called list slicing! :(start) to 5

#store distance to nearest well
pop_points['nearest_well'] = distances

#print(pop_points)
#we have decided to use pythag this week, less computationally intensive
# Vincenty Equations - we would need to de-project the data to 3D long-lat coords before we could alc the ellipsoidal distance!
# appropriate - we have selected a local projection - ARC 1960 - negligible error

mean_distance = (sum(distances) / len(distances))
#print(f"Mean distance is: {mean_distance}")
#.distance() functions in shapely and geopandas

print(f"Min distance to water in Gulu District: {min(distances):,.0f}m.")
print(f"Mean distance to water in Gulu District: {mean_distance:,.0f}m.")
print(f"Max distance to water in Gulu District: {max(distances):,.0f}m.")

#what the HEYLL is ":,.0f"?!?!?! - simple. ':' is the beginning of a modifier
#',' is the , character used as thousands separator - for your 10k value!
#.0f is used to represent a fixed point number w 0 decimal places -'2f' would give to decimal places!
#m is metres of measurement!
# find more modifiers on week 3 link in this section!

#Plotting the map - FINALLY
# create map axis object
fig, my_ax = subplots(1, 1, figsize=(16, 10))

# remove axes
my_ax.axis('off')

# add title
title("Distance to Nearest Well, Gulu District, Uganda")

# add the district boundary
gulu_district.plot(
    ax = my_ax,
    color = (0, 0, 0, 0),	# this is (red, green, blue, alpha) and means black, but transparent (alpha=0)
    linewidth = 1,
	edgecolor = 'black',		# this is just a shortcut for (0, 0, 0, 1)
    )

# plot the locations, coloured by distance to water
pop_points.plot(
    ax = my_ax,
    column = 'nearest_well',
    linewidth = 0,
	markersize = 1,
    cmap = 'RdYlBu_r',
    scheme = 'quantiles',
    legend = 'True',
    legend_kwds = {
        'loc': 'lower right',
        'title': 'Distance to Nearest Well'
        }
    )

# add north arrow
x, y, arrow_length = 0.98, 0.99, 0.1
my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
	arrowprops=dict(facecolor='black', width=5, headwidth=15),
	ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

# add scalebar
my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower left", length_fraction=0.25))

# save the result
savefig('out/3.png', bbox_inches='tight')
print("done!")

# add a buffer?! - with the .buffer() function - the nearest well to some houses/pop_points may be OUTSIDE the gulu boundary

    