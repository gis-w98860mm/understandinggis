from geopandas import read_file
#accessing libraries

world = read_file("P:/ugis/data/natural-earth/ne_50m_admin_0_countries.shp")
graticule = read_file("P:/UGIS/data/natural-earth/ne_110m_graticules_15.shp")
bbox = read_file("P:/UGIS/data/natural-earth/ne_110m_wgs84_bounding_box.shp")

# function assigned to 'world'
print(world.head())
# head is first 5 lines

from matplotlib.pyplot import subplots, savefig

# create map axis object
my_fig, my_ax = subplots(1,1, figsize=(16,10))


#plot countries onto ax
world.plot(ax = my_ax)

#save result
savefig('./out/1.png')
print("done!")

# turn off visible number axis on map
my_ax.axis('off')

graticule = read_file("P:/UGIS/data/natural-earth/ne_110m_graticules_15.shp")
bbox = read_file("P:/UGIS/data/natural-earth/ne_110m_wgs84_bounding_box.shp")


ea_proj = ("+proj=eqearth +lon_0=0 +datum=WGS84 +units=m +no_defs")



#reproject all 3 layers into equal earth
world = world.to_crs(ea_proj)
graticule = graticule.to_crs(ea_proj)
bbox = bbox.to_crs(ea_proj)


# add bouding boxand graticule layers
bbox.plot(
    ax = my_ax,
    color = 'gray',
    linewidth = 0,
    )

# plot the countries
world.plot(
    ax = my_ax,
    color = 'magenta',
    linewidth = 0,
    )

#plot the graticule
graticule.plot(
    ax = my_ax,
    color = 'black',
    linewidth = 0.5,
    )


world['pop_density'] = world['POP_EST'].astype(float) / (world.geometry.area / 1000000)


#('world.columns:')
#print(world.columns)

#plot the countries
world.plot(             # plot world dataset
    ax = my_ax,           #specify axis object to draw it to
    column = 'pop_density',    # #specify column used to style dataset
    cmap = 'OrRd',           #specify colour map used to style dataset based on column
    scheme = 'quantiles',     #specify how the colour map will be mapped to the values in column
    linewidth = 0.5,       #specify the line width for country outlines
    edgecolor = 'gray',      #specify the line colour for country outlines
    )

#hi git
