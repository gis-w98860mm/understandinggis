from numpy import zeros
from rasterio import open as rio_open
from rasterio.plot import show as rio_show
from matplotlib.pyplot import subplots, savefig
from matplotlib.colors import LinearSegmentedColormap

# open elevation data file
with rio_open("../../data/helvellyn/Helvellyn-50.tif") as dem:
    
    # read data out of band 1 in dataset
    dem_data = dem.read(1)
    
    #create a new 'band' of raster data the same size
    output = zeros(dem_data.shape)
    
# plot dataset
fig, my_ax = subplots(1, 1, figsize=(16, 10))

# add DEM
rio_show(
    dem_data,
    ax=my_ax,
    transform = dem.transform,
    )

# add drawing layer
rio_show(
    output,
    ax=my_ax,
    transform=dem.transform,
    cmap = LinearSegmentedColormap.from_list('binary_viewshed', [(0, 0, 0, 0), (1, 0, 0, 0.5)], N=2)
    )

# save output
savefig('./out/bresenham.png', bbox_inches='tight')