from rasterio import open as rio_open
from rasterio.transform import rowcol, xy
#there are two ways to open a raster dataset
#--------1--------Traditional Way---AVOID
#dem = rio_open('../../data/helvellyn/Helvellyn-50.tif')

# do something...

#close
#dem.close()

def coord_2_img(transform, x, y):
    """
    coord space -------> img space using affine transform object from rasterio dataset
    NOTE! rowcol returns floats, MUST be converted to integers to be used for cell references
         
    """
    r, c = rowcol(transform, x , y)
    return (int(r), int(c))





#------------------2------------------THE BETTER WAY----------------------------
with rio_open('../../data/helvellyn/Helvellyn-50.tif') as dem:
    #everything inside the block you can access as dem!
    #print(dem.profile)
    dem_data = dem.read(1)
    
    #If we didn’t have a DEM, but had an aerial photograph instead (for example…) then we could have three bands to access like this:

    # get the rgb components from a photograph (img)
    #red_band = img.read(1)
    #green_band = img.read(2)
    #blue_band = img.read(3)
    
    #Alternatively, you can just store all of the bands in a list with read() (no argument), and then extract them as normal:

    # get the rgb components from a photograph (img)
    #bands = img.read()
    #red_band = bands[0]
    #green_band = bands[1]
    #blue_band = bands[2]
    
    # transform coords for summit of Helvellyn into img space...
    #row, col = coord_2_img(dem.transform, 334170, 515165)
    
    #print out elevation of that location by reading from database
    #print(f"{dem_data[row][col]:.0f}m") # fstring to format number
    
#-------------- STREAMLINE THIS? passing the results of .index() directly as an index value to dem_data--------------
   
    
    # HOW does this work?! - numpy arrays - allow access to data at a given index
    # access data from a numpy array
    # value = dem_data[row][col]
    
    # you can even use a tuple!
    # value = dem_data[(row, col)] # NO WORK ON LIST
    # HOW WOULD THIS PRINT?? - square brackets puts the function call straight into one line
    print(f"{dem_data[coord_2_img(dem.transform, 334170, 515165)]:.0f}m")
    
    # write values to specific cells in raster dataset?
    #set cell at x, y to 1 
    dem_data[dem.index(334170, 515165)] = 1
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
# leave the block? file automatically closes!! - CONTEXT MANAGER --------------------------