from geopandas import read_file, GeoSeries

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
