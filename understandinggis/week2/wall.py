from geopandas import read_file, GeoSeries
from matplotlib.pyplot import subplots, savefig, title
from pyproj import Geod
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

#loading the shapefile of countries - giving a table of 12 columns and 246 rows(1 per country)
world = read_file("P:/UGIS/data/natural-earth/ne_10m_admin_0_countries.shp")

#open the graticule dataset
graticule = read_file("P:/UGIS/data/natural-earth/ne_110m_graticules_5.shp")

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
#GeoSeries(border).plot(
#    ax = my_ax
#    )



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

lambert_conic = "+proj=lcc +lon_0=-108.28125 +lat_1=18.0491732 +lat_2=62.1911944 +lat_0=40.1201838 +datum=WGS84 +units=m +no_defs"

#set title of map
title(f"The Wall would have been {cumulative_length / 1000:.2f} km long")

#project boder
border_series = GeoSeries(border, crs=world.crs).to_crs(lambert_conic)

#extract the bounds from the (projected) GeoSeries object
minx, miny, maxx, maxy = border_series.geometry.iloc[0].bounds

#set bounds (10'000m buffer around border, to provide context)
buffer = 10000
my_ax.set_xlim([minx - buffer, maxx + buffer])
my_ax.set_ylim([miny - buffer, maxy + buffer])

#plot the data
usa.to_crs(lambert_conic).plot(
    ax = my_ax,
    color = '#ccebc5',
    edgecolor = '#4daf4a',
    linewidth = 0.5,
    )

mex.to_crs(lambert_conic).plot(
    ax = my_ax,
    color = '#fed9a6',
    edgecolor = '#ff7f00',
    linewidth = 0.5,
    )

border_series.plot(     #this has already been projected above!
                   ax = my_ax,
                   color = '#984ea3',
                   linewidth = 2,
                   )

graticule.to_crs(lambert_conic).plot(
    ax = my_ax,
    color = 'grey',
    linewidth = 1,
    )

# saveresult
savefig('out/2.png', bbox_inches='tight')
print("done!")

#adds N arrow
x, y, arrow_length = 0.05, 0.2, 0.1
my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
	arrowprops=dict(facecolor='black', width=5, headwidth=15),
	ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

#adds scalebar
my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower left", length_fraction=0.25))

#adding legend after importing from matplotlib.lines and matplotlib.patches
my_ax.legend(handles=[
    Patch(facecolor = '#ccebc5', edgecolor = '#4daf4a', label = 'USA'),
    Patch(facecolor = '#fed9a6', edgecolor = '#ff7f00', label = 'Mexico'),
    Line2D([0], [0], color = '#984ea3', lw = 0.6, label = 'Border')
    ], loc='upper right')


#Here is the line-by-line breakdown of 137-142:
    
#1. my_ax.legend(handles=[ ... ], loc='upper right')
#my_ax.legend(): Creates the legend box on your plot axes.

#handles=[ ... ]: Overrides automatic legend generation by explicitly passing a list of custom visual elements.

#loc='upper right': Positions the legend box in the top-right corner of the plot.

#2. Custom Legend Entries (Inside handles)
#Line 139: USA Patch

#Python
#Patch(facecolor='#ccebc5', edgecolor='#4daf4a', label='USA')
#Creates a colored rectangle (patch) for the legend entry:

#facecolor='#ccebc5': Fills the patch box with light green.

#edgecolor='#4daf4a': Outlines the patch box with a darker green border.

#label='USA': Sets the text display name next to the box.

#Line 140: Mexico Patch

#Python
#Patch(facecolor='#fed9a6', edgecolor='#ff7f00', label='Mexico')
#Creates another colored rectangle for Mexico:

#facecolor='#fed9a6': Fills the patch box with light orange.

#edgecolor='#ff7f00': Outlines the patch box with a darker orange border.

#label='Mexico': Sets the text display name next to the box.

#Line 141: Border Line

#Python
#Line2D([0], [0], color='#984ea3', lw=0.6, label='Border')
#Creates a line entry instead of a filled rectangle:

#[0], [0]: Dummy coordinates required by Line2D so Matplotlib can render a line sample in the legend without needing real map data.

#color='#984ea3': Sets the line color to purple.

#lw=0.6: Sets the line width (linewidth) to 0.6.

#label='Border': Sets the text display name next to the line.