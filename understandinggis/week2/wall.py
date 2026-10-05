# -*- coding: utf-8 -*-
from geopandas import read_file, GeoSeries

#loading the shapefile of countries - giving a table of 12 columns and 246 rows(1 per country)
world = read_file("P:/UGIS/data/natural-earth/ne_10m_admin_0_countries.shp")

