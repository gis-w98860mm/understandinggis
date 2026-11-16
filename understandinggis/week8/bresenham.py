from numpy import zeros, column_stack
from rasterio import open as rio_open
from rasterio.plot import show as rio_show
from matplotlib.pyplot import subplots, savefig
from matplotlib.colors import LinearSegmentedColormap
from rasterio.transform import rowcol
from skimage.draw import line, circle_perimeter

"""
--------------------------FUNCTION DEFINITION----------------------------------------
"""

def coord_2_img(transform, x, y):
    """
    coord space -------> img space using affine transform object from rasterio dataset
    NOTE! rowcol returns floats, MUST be converted to integers to be used for cell references
         
    """
    r, c = rowcol(transform, x , y)
    return (int(r), int(c))

"""
-----------------------MAIN BODY OF CODE---------------------------------------------------
"""
# open elevation data file
with rio_open("../../data/helvellyn/Helvellyn-50.tif") as dem:
    
    # read data out of band 1 in dataset
    dem_data = dem.read(1)
    
    #create a new 'band' of raster data the same size
    output = zeros(dem_data.shape)
    
    # convert coords to image space
    row, col = coord_2_img(dem.transform, 334170, 515165)
    
    # set the corresponding cell to 1!
    dem_data[dem.index(334170, 515165)] = 1
    
    # see output
    rast_col = (column_stack(line(row, col, row, col+50)))
    
    # create circle with output
    circle = column_stack(circle_perimeter(row, col, 50))
    
    print(rast_col)
    
    # looping through the column data and drawing a red line (setting all cells in loop to red) on the current raster map
    for r, c in rast_col:
        
        # use the original raster dataset to draw red line - this is your output
        output[r, c] = 1
        
    for r, c in circle:
        
        # use the original raster dataset to draw red line - this is your output
        output[r, c] = 1
        
        
"""        
------------------------------MAPPING-----------------------------------------------------------    
"""    
    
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