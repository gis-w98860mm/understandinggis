from geopandas import read_file
#accessing libraries

world = read_file("P:/ugis/week1/data/natural-earth/ne_50m_admin_0_countries.shp")
# function assigned to 'world'
print(world.head())
# head is first 5 lines

from matplotlib.pyplot import subplots, savefig

