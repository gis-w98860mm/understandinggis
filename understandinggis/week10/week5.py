#importing the trigonometry function
from math import sin, cos, tan, radians, hypot, sqrt
from geopandas import read_file
from pyproj import Geod, Transformer, CRS
from numpy.random import uniform
from numpy import arange
from shapely.geometry import Polygon 
from matplotlib.patches import Patch
from matplotlib.pyplot import subplots, savefig
from matplotlib_scalebar.scalebar import ScaleBar
from shapely import intersection, union

# we are computing the point offset (change in x and y from one point to another - using triangles and trig)
def compute_offset(origin, distance, direction):
    # calculating the adj (x) and the opp (y)
    x2 = origin[0] + cos(radians(direction)) * distance
    y2 = origin[1] + sin(radians(direction)) * distance
    return (x2, y2)
    
# we are using radians here - origin[0] is first in origin list BELOW 
# calculate using SOHCAHTOA!!


def make_bounds_square(ax):
    """
    * Adjust the bounds of the specified axis to make them for to a square
    """
    # get the current bounds
    ax_bounds_x = ax.get_xlim()
    ax_bounds_y = ax.get_ylim()

    # get the width and height
    ax_width = ax_bounds_x[1] - ax_bounds_x[0]
    ax_height = ax_bounds_y[1] - ax_bounds_y[0]
    
    # if width is larger, expand height to match
    if ax_width > ax_height:
        buffer = (ax_width - ax_height) / 2
        ax.set_ylim((ax_bounds_y[0] - buffer, ax_bounds_y[1] + buffer))
    
    # if height is larger expand width to match
    elif ax_width < ax_height:
        buffer = (ax_height - ax_width) / 2
        ax.set_xlim((ax_bounds_x[0] - buffer, ax_bounds_x[1] + buffer))

def alternative_areal_distortion(g, transformer, minx, miny, maxx, maxy, minr, maxr, sample_number=1000, vertices=16):
    #alternative method presented by Gosling and Symeonakis (2020)
    
    #calculating the required number of random locations:
    xs = uniform(low=minx, high=maxx, size=sample_number)
    ys = uniform(low=miny, high=maxy, size=sample_number)
    rs = uniform(low=minr, high=maxr, size=sample_number)
    
    # asking for a list of numbers from 0-360 at intervals of 22.5 (Canters et al. (2005))
    # 360/ # of vertices will give us the angle we can use to divide the circle 
    forward_azimuths = arange(0, 360, 360 / vertices) # NOT constructed any circles yet! - this is prep...
    
    # loop through points
    area_indices = []
    for x, y, r in zip(xs, ys, rs):
        
        # construct a circle around a centre point on ellipsoid
        lons, lats = g.fwd([x]*vertices,[y]*vertices, forward_azimuths, [r]*vertices)[:2]
        
        # get area of the circle you have outputted
        ellipsoidal_circle = Polygon([transformer.transform(lon, lat, direction='FORWARD') for lon, lat in zip(lons, lats)])
        
        # transform ctre point to projected CRS
        centre_x, centre_y = transformer.transform(x, y, direction='FORWARD')
        
        # construct a circle around projected point on a plane, calc area
        planar_circle = Polygon([compute_offset((centre_x, centre_y), r, az) for az in forward_azimuths])
        
        # calculate IoU (area of intersection / area of union)
        area_indices.append(1 - ellipsoidal_circle.intersection(planar_circle).area / ellipsoidal_circle.union(planar_circle).area)
    
    
# NOW we calculate distortion
#evaluate_distortion(g, transformer, minx, miny, maxx, maxy, 10000, 1000000, 1000)
#where in tarnation has 16 come from?! Simple. we have set a default value of 16 for the vertices argument, so if we don't set a value for it in the future, python sets it to 16 for us!
def evaluate_distortion(g, transformer, minx, miny, maxx, maxy, minr, maxr, sample_number, vertices=16):
    xs = uniform(low=minx, high=maxx, size=sample_number)
    ys = uniform(low=miny, high=maxy, size=sample_number)
    rs = uniform(low=minr, high=maxr, size=sample_number)


#returns a list with length = size for long (x), lat(y), radius(r)
 #   print(rs) - checking that we get a list of 1000 x's, y's and r's

# asking for a list of numbers from 0-360 at intervals of 22.5 (Canters et al. (2005))
# 360/ # of vertices will give us the angle we can use to divide the circle 
    forward_azimuths = arange(0, 360, 360 / vertices) # NOT constructed any circles yet! - this is prep...

#create two lists
#    list_1 = [1, 2, 3, 4, 5]
#    list_2 = ['A','B','C','D','E']

# zip + extract using variable expansion
#    [print(x, y) for x, y in zip(list_1, list_2)]

    area_indices = []
    shape_indices = []
    distance_indices = []
  
    for x, y, r in zip(xs, ys, rs): 
    # x, y and r are counters that refer to their corresponding lists - 'x', 'y', 'r' is keeping count
    # you zip xs, ys and rs together - these are the lists with stuff in them!
      #  print(x, y, r) # prints 1000 random x, y, and r values
    
        lons, lats = g.fwd([x]*vertices, [y]*vertices, forward_azimuths, [r]*vertices)[:2]
        # the we are mutliplying (making a repitition) for every value (coord or radius) within each list by 16 (16 times!) for every circle!!
        # [:2] is list slicing - we extract only the first two elements - beginning ':' to 2nd index value - diff to normal sq bracket list
        # we are passing a LIST in the argument (forward_azimuths), the rest are counter variables for their respective lists
        # we can put the single value in a list '[]' to multiply it by the desired number (vertices)
        
        #bunch_of_fives = [5]*10
        #print(bunch_of_fives)
        
        # ^ 'lons' and 'lats' above are ellipsoidal coordinates to project ^ - project the result, calculating area of circles and append to a list
        e_coords = [ transformer.transform(lon, lat, direction='FORWARD') for lon, lat in zip(lons, lats) ]
        
        #the '.append' property is not necessary here, as we are building into a list with list comprehension ^
        
        #calculate the area of resulting circle
        ellipsoidal_area = Polygon(e_coords).area
    
        #NOW - construct area for circles constructed on projection plane - transform x and y coordinate (ctre of circle)
        #calculate the 16pts around circle edge using compute_offset function earlier - IN a list comprehension!!
        
        #trsf ctre point to projected CRS
        centre_x, centre_y = transformer.transform(x, y, direction='FORWARD')
        
        planar_area = Polygon([ compute_offset((centre_x, centre_y), r, az) for az in forward_azimuths ]).area
        # what the HEYLL is going on here?! Simple. Polygon() class generates a polygon object for what you put inside it
        # THEN, we are using the trig function from earlier to draw a circle using right-angled triangles around the centre point - radius is distance (or hypotenuse)
        #constructing a circle around projected point on plane, calc area |||| 'az' is a another loop variable that runs through the forward_azimuths list one at a time
        # for each compass direction (azimuth), compute_offset finds points that lie distance 'r' from centre in that direction
       # print(f"What does it mean if I print ellipsoidal area? {ellipsoidal_area}")
       # print(f"What does it mean if I print planar area? {planar_area}")


    # NOW we have a set of geodesic circles (ellipsoid circles distorted by the projection) and a set of planar circles (undistorted)
    # comparisons can be drawn for diffs in shape and area caused by projection - Hardy's projection example (Huck)
    # abs() is a built-in function for the absolute value (distance away from zero regardless of positivity or negativity)
    #abs(-5)
    #print(abs(-5))
        area_indices.append(abs(ellipsoidal_area - planar_area) / abs(ellipsoidal_area + planar_area))
    #WOOO we did it! :D now we want to calculate the same for shape distortion
    
    #calc radial distances from centre to each of the 16 pts on circle
        ellipsoidal_radial_distances = [ hypot(centre_x - ex, centre_y - ey) for ex, ey in e_coords ]
    #get absolute proportional difference between expected and actual radial distance for each 'spoke' - distance from centre to 1 of 16 pts on edge
        shape_distortion = [abs((1 / vertices) - (d / sum(ellipsoidal_radial_distances))) for d in ellipsoidal_radial_distances]
    #[abs((1 / vertices))] = absolute value for 1/16 for perfect circle - EXPECTED length
    
        
        shape_indices.append(sum(shape_distortion))
        
    
    
    Ea = 1 / sample_number * sum(area_indices) # finding the mean by calculating the reciprocal of the sample size multiplied by the sum of all 1000 area and shape indices
    Es = 1/ sample_number * sum(shape_indices)
        
    for _ in range(sample_number): # list of sample number - running through 1000 iterations - you MUST state the lowest an highest values!!
        # we use size 2 to acquire two random coordinates, so a distance can be located between each pairing
            xs = uniform(low=minx, high=maxx, size = 2)
            ys = uniform(low=miny, high=maxy, size = 2)
            # print(xs, ys)
            
        
      #  print(xs, ys) # prints 1000 random coordinates across a uniform distribution - equally as likely to appear across the range (minx - maxx, miny - maxy)
            
      # calculate the distance between the two locations across the ellipsoid using the g.inv - inverse vincenty equation!? NOOOOO - g.line_length we will use!
      # what the HELL?! what's the difference?? Simple. does not return a forward and backward azimuth (not necessary for us here) 
      # it takes the coordinates as two arrays (one of x coords, one of y coords) - CONVENIENT - already have xs and xy coords!
            ellipsoidal_distance = g.line_length(xs, ys)
            
            #print(ellipsoidal_distance)
            
            # transform random coordinates to projected CRS
           
            origin = transformer.transform(xs[0], ys[0], direction='FORWARD')
            destination = transformer.transform(xs[1], ys[1], direction='FORWARD')
            
           # adj = xs[1] - xs[0]
           # opp = ys[1] - ys[0]
            
            #direction = arctan(opp / adj) - I don't think it's trigonometry? - ITS PYTHAG
            
            #hypot(has sqrt built into the function, your adj and opp are your arguments)
            planar_distance = hypot(origin[0] - destination[0], origin[1] - destination[1])
           # print(planar_distance)
            distance_indices.append(abs(ellipsoidal_distance - planar_distance) / abs (ellipsoidal_distance + planar_distance))           # the run time is already 15secs, reducing the amount of lines we have to use for our code will help with efficiency here


    #print(f"This is the length of the area indices list: {len(area_indices)}")
    #print(f"This is the length of the shape indices list: {len(shape_indices)}")    
    #print(f"This is the length of the distance indices list: {len(distance_indices)}")    
    # FINAL STEP...turn the lists of indexes into a single value for the map - MOVE OUT OF 'FOR' LOOP - stay in function definition
    # another equation ._. (Huck, 2025)
    # you can ALSO hrase it as Ea = sum(area_indices) / sample size
    Ep = 1 / sample_number * sum(distance_indices)
    #print(f"This is the area distortion (Ea) value: {Ea}")
    #print(f"This is the shape distortion (Es) value: {Es}")
    #print(f"This is the distance distortion (Ep) value: {Ep}")
        
    
    return Ep, Es, Ea
    

    
    
    
    
    
    
#origin = (345678, 456789)
#destination = compute_offset(origin, 1011, 123) # moving 1011m in a direction of 123 degrees
#print("CORRECT!!:D" if (int(destination[0]), int(destination[1])) == (345127, 457636) else f"INCORRECT!! Error: {(int(destination[0])-345127, int(destination[1])-457636)}")
#prints my output as right or wrong??

if __name__ =="__main__":

    world = read_file("../../data/natural-earth/ne_10m_admin_0_countries.shp")

    iceland = world.loc[(world.ISO_A3 == 'ISL')]

    land_cover = read_file("../../data/iceland/gis_osm_natural_a_free_1.shp")

    ice = land_cover.loc[land_cover.fclass == 'glacier']
    # locate extract and assign all rows wth name 'glacier' to ice variable! WOO!

    #extracting the bounds of iceland- use '.total_bounds' property of iceland geodataframe
    #the below snippet uses variable expansion to extract the total boundary into 4 sep variables!
    minx, miny, maxx, maxy = iceland.total_bounds
    print(ice.total_bounds)

    # use WGS84 as our ellipsoid model - set geographical proj string and ellipsoid (SAME as each other!)
    geo_string = "+proj=longlat +datum=WGS84 +nodefs"
    g = Geod(ellps='WGS84')

    #define CRS we will be comparing - USE three!
    # store projections as 'proj' strings in a list of dictionaries: creating list of dictionaries for projected CRS' to eval distortion:
    projections = [
        {'name':"Web Mercator", 'description':"Global Conformal",   'proj':"+proj=merc +a=6378137 +b=6378137 +lat_ts=0.0 +lon_0=0.0 +x_0=0.0 +y_0=0 +k=1.0 +units=m +nadgrids=@null +wktext  +no_defs"},
        {'name':"Eckert IV",    'description':"Global Equal Area",  'proj':"+proj=eck4 +lon_0=0 +x_0=0 +y_0=0 +datum=WGS84 +units=m +no_defs"},
        {'name':"Albers Conic", 'description':"Local Equal Area",   'proj':"+proj=aea +lon_0=-18.8964844 +lat_1=63.5404797 +lat_2=66.3620426 +lat_0=64.9512612 +datum=WGS84 +units=m +no_defs"}
        ]

    # create a 2x2 figure
    fig, my_axs = subplots(2, 2, figsize=(10, 10), constrained_layout=True)
    fig.suptitle('How much Ice is in Iceland?\n', fontsize=20)
    text = ""


    #calculating distortion for each projection!
    #pseudocode is:
    # build a pyproj transformer
    # for each of 1k random circles:
        #calc areal + shape distortion indices
        # loop 1k time
        # calc distance distortion indices
        #calc final area, shape and distance distortion vals
        # LOOP THROUGH LIST OF DICTIONARIES!! (each CRS) - this assigns a counter (ax_num) to the dictionaries (CRS)
    for ax_num, projection in enumerate(projections):
            # get x and y position of current axis
            axx = ax_num // my_axs.shape[0]
            axy = ax_num % my_axs.shape[0]

    # initialise a Pyproj transformer to transform coords
            transformer = Transformer.from_crs(CRS.from_proj4(geo_string), CRS.from_proj4(projection['proj']), always_xy=True)
    # extracting the proj value from projection dictionary with projection ['proj']
    # this takes in two pyproj.CRS to define the transformation

            Ep, Es, Ea = evaluate_distortion(g, transformer, minx, miny, maxx, maxy, 10000, 1000000, 1000)
    
            ice_area_km2 = ice.to_crs(projection['proj']).geometry.area.sum() / 1000000 # divide by 1mil for km2
    # append text for figure
            text += f"{projection['name']+":":<13} $E_p={Ep:.4f}$  $E_s={Es:.4f}$  $E_a={Ea:.4f}$\n\n"

    # disable axis, add title
            my_axs[axx][axy].axis('off')
            my_axs[axx][axy].set_facecolor('#000000')
            my_axs[axx][axy].set_title(f"{projection['name']} ({projection['description']})\nIce area: {ice_area_km2:,.0f} km sq.")

            # plot iceland
            iceland.to_crs(projection['proj']).plot(
            ax = my_axs[axx][axy],
            color = "#b2df8a",
            edgecolor = '#33a02c',
            linewidth = 0.2,
            )

            # plot ice
            ice.to_crs(projection['proj']).plot(
            ax = my_axs[axx][axy],
            color = "#e6f5f9",
            edgecolor = "#e6f5f9",
            linewidth = 0.1,
            )

            # add scalebar
            my_axs[axx][axy].add_artist(ScaleBar(dx=1, units="m", location="lower right"))

            # adjust the plot bounds to fit a square
            make_bounds_square(my_axs[axx][axy])

            print(f"\n{projection['name']} ({projection['description']})")
            print(f"\t{'Distance distortion (Ep):':<26}{Ep:.9f}")
            print(f"\t{'Shape distortion (Es):':<26}{Es:.6f}")
            print(f"\t{'Area distortion (Ea):':<26}{Ea:.6f}")
            print(f"\t{'GS Area distortion (Ea):':<26}{Ea:.6f}")
            print(f"\t{'Ice Area:':<26}{ice_area_km2:,.0f} km sq.")
    
    # disable axis on the empty axis
    my_axs[1][1].axis('off')

    # manually draw a legend to the empty axis
    my_axs[1][1].legend([Patch(facecolor='#e6f5f9', edgecolor='#e6f5f9', label='Glacier')], ['Glacier'], loc='lower right')

    # add north arrow to empty axis
    x, y, arrow_length = 0.9, 0.3, 0.15
    my_axs[1][1].annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
    arrowprops=dict(facecolor='black', width=3, headwidth=9),
    ha='center', va='center', fontsize=16, xycoords=my_axs[1][1].transAxes)

    # add the results to the empty axis - monospace font ensures table alignment
    my_axs[1][1].text(0.1, 0.4, text, fontfamily='monospace')

    # save the result
    savefig('out/5.png', bbox_inches='tight')
    print("done!")

