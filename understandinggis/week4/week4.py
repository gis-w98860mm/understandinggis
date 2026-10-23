#if condition:
#this code only runs if the condition was true!
  
#name = 'Matt'
# INITIALISE THE VARIABLE FIRST
#if name == 'Matt':
#    print('Hi Matt!')
# '==' IS ASKING FOR A BOOLEAN VALUE - if the variable is true or false - does it meet criteria?

#now apply to a geographic variable!
#if point.within(france_geom):
#    print('Ca va!')
    
#name = 'Fred'

#if name == 'Matt':
   # print('Yes Matt!') #this name is tested: T/F

#elif name == 'Tom':
   # print('Eyyyyyyyyy')
    
#else:
   # print('What the damn hell you doin here?!')
    
#population = 2000000000

#if population > 1000000000:
#    print('Holy moly!')
    
#elif population > 1000000:
#    print('Okay I could live here...')
    
#else:
#    print('Are you kidding me?!')

#you can join lists together!
#list_a = [1, 2, 3] 
#list_b = ['a','b','c']
#list_c = list_a + list_b
#print(list_c)

# ----------------------------------------------------------------------------------------------------------------

# now time for the practical...
from sys import exit
from math import sqrt
from shapely.geometry import LineString
from geopandas import read_file, GeoSeries
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib.pyplot import subplots, savefig, subplots_adjust, close


#from shapely.geometry import LineString
#import matplotlib.ft2font


# we are adding this from last week - pythag for distance (Sqrt of a2 + b2 = c2) REMEMBER REMEMBER!!!
def distance(x1, y1, x2, y2):

    return sqrt((x1 - x2)**2 + (y1 - y2)**2)

#defining an empty function for the Visavalingam-Whyatt algorithm for line simplification
# 'node_list' will be list of points needing to be simplified, n_nodes will be # of nodes returned in the simplified list
# we cannot do much with this function until we establish how to calculate effective area of a point...
# set formula for calculating area of triangle from it's coords - HERON'S FORMULA!!!
# calc the semiperimeter of the triangle to get the area- Heron's formula - refer to paper notes!!
#def get_effective_area(a, b, c):
#	side_a = distance(b[0], b[1], c[0], c[1])
#	side_b = distance(a[0], a[1], c[0], c[1])
#	side_c = distance(a[0], a[1], b[0], b[1])
    # what the hell is this? Simple. 'a', 'b', and 'c' are coordinate pairs with tuples [x, y] what you are doing is plugging the relevant 'x' and 'y' coords into your equation
    # if you match it with the distance function, you are simply dropping the correct coords into each equation, to get the length of each side!
    #calc the semiperimeter of the triangle (perimeter/2)
#    s = (side_a + side_b + side_c) / 2 
    
    # applying Heron's formula + return
#    return sqrt(s * (s - side_a) * (s - side_b) * (s-side_c))
def get_effective_area(a, b, c):
	
	# calculate the length of each side
	side_a = distance(b[0], b[1], c[0], c[1])
	side_b = distance(a[0], a[1], c[0], c[1])
	side_c = distance(a[0], a[1], b[0], b[1])

	# calculate semi-perimeter of the triangle (perimeter / 2)
	s = (side_a + side_b + side_c) / 2

	# apply Heron's formula and return
	return sqrt(s * (s - side_a) * (s - side_b) * (s - side_c))
#------------------------------------------------------------
# refer to Jonny's points and notes associated w pseudocode!
# how can this help you write your own V-W function?
#------------

#Pseudocode for V-W algorithm:
#Compute the effective area of each point

#Delete the end points and store them in a separate list

#REPEAT

#Find the point with the least effective area and call it the current point
	
#Delete the current point from the list
	
#Recompute the effective area of the two adjoining points
	
#UNTIL The desired number of points remain

#---------------------
# 'i' is INDEX!!!!! RAAAAA

#node_list is defined within the function - passing a variable - 2 ways - either pass by reference (mutable), or pass by value (immutable)
def visvalingam_whyatt(node_list, n_nodes):
    # using range() function to loop from second-to-first to second-to-last - to ensure the start and end points are NOT deleted!
    # we are using an index(1) at the beginning of our range function to highlight that this starts from the SECOND point
    # we use the '-1' at the end to remove the final point from the list?
    areas = [{"point": node_list[i], "area": get_effective_area(node_list[i-1], node_list[i], node_list[i+1])} for i in range(1,(len(node_list)-1)) ]  
    #for i in range(1, len(node_list)-1): --------------> THIS DOWN TO AREAS.APPEND HAS BEEN SUBJECT TO LIST COMPREHENSION :]
# getting the effective area and storing it in a dictionary called 'area'
       # area = get_effective_area(node_list[i-1], node_list[i], node_list[i+1])
# ^^ we are initialising a dictionary here to allow the computer to recognise that the effective area calcs we will undertake will occur before and after the selected point (node_list[i])
    # .append() (adding to...) the node and effective area to the empty 'areas' list
    #    areas.append({"point": node_list[i], "area": area})
     #NOW - add a fake effective area of 0 to the list by using the .insert() function at index locations [0] (start) and len(areas) end of list (len(areas) is the end of the list because the list is empty - so it generates the value of the total length of that list to find the final value)
    areas.insert(0,{"point": node_list[0], "area": 0})
     #refer to the functions in week 1 if the insert confuses you still...DUMMY!!
     # note - we complete the total length of the list-1 index to take us to the FINAL index value for that list
    areas.insert(len(areas), {"point": node_list[len(node_list)-1], "area": 0})
    #END OF 'FOR' LOOP -----------------------------------------------------
 #   print(f"The number of areas is {len(areas)}")
 #   print(f"The number of nodes is {len(node_list)}")
 #   print(f"The coordinates of the specified area is {areas[22]['point']}")
    nodes = areas.copy() # create a 'sticky note' list that we can loop through to individually pick out the smallest effective area values - so the computer can identify the smallest in the sticky note list - NEVER DELETE FROM MAIN LIST
    # we can now do whatever we want with the 'nodes' variable without altering the 'areas' original copy
    # now we want to start the process of repeatedly deleting nodes until reduced to desired number - use a DIFF type of loop!? a 'while' loop? CRAZY
    # similar to a 'for' loop, but repeats until a condition is met - we want to loop continually until we have the value of the 'n_nodes' variable below
    # REMEMBER - the 'n_nodes' variable has our desired simplification %
    while len(nodes) > n_nodes: # MAKE SURE YOU KNOW THAT THIS ('NODES') IS A SHALLOW COPY
        min_area = float("inf") # we are defining a minimum area variable using the a float() - converts into a floating-point number (decimal point number)
        for i in range(1, len(nodes)-1): # this range is always highlighting that we always have -1 less in areas list than nodes list # '1' in square brackets is the second value in an index but '1' is circle brackets is always the first
            if nodes[i]['area'] < min_area:
                min_area = nodes[i]['area']
                node_to_delete = i
        nodes.pop(node_to_delete) #remove the node (w/ 3 coords) related to the min_area (smallest area in list)
        print(len(nodes)) # print the amount of nodes left within the list - you SHOULD be able to see it counting down if all is CORRECT! :) 

# recalculate effective area for point to left and rigt of the point that we removed
# CLARIFICATION - these two nodes will be, the one to the left of the deleted node, and also the node at the location of 'node_to_delete' (node_to_delete stays the same due to every node to the right of the deleted node moving to the left)(refer to notes for examples on what this looks like)
        if node_to_delete > 1: # if there is a node to the left of the deleted node, recalc effective area - we are still traversing through the node list - dont delete but recalculate the area - the '1' here represents the start of the list
            nodes[node_to_delete-1]['area'] = get_effective_area(nodes[node_to_delete-2]['point'],
                nodes[node_to_delete-1]['point'], nodes[node_to_delete]['point'])
# 'point' and 'area' are for reusability of the function
# if there is a node to the right of the deleted node..recalc effective area
        if node_to_delete < len(nodes)-1: # telling the computer that it has reached the end of the nodes (sticky note) list ('-1' represents the penultimate value in the list - REMEMBER - that we cannot calculate the effective area with the end points of a line!!)
            nodes[node_to_delete]['area'] = get_effective_area(nodes[node_to_delete-1]['point'],
                nodes[node_to_delete]['point'], nodes[node_to_delete+1]['point'])
# the ['point] also highlights to the computer that we are using the coordinates of the specified points in the 'nodes' list - we have 3 pairs of coords within these two 'if' statements!!

#extract the nodes and return - we will use list comprehension (see paper notes) to extract just the coords (NOT effective areas which we no longer require) from the nodes (sticky note) list!

    return [ node['point'] for node in nodes] 
    
# we dont need another for loop because 'while' is already in the for loop!!!

osgb = "+proj=tmerc +lat_0=49 +lon_0=-2 +k=0.9996012717 +x_0=400000 +y_0=-100000 +ellps=airy +towgs84=446.448,-125.157,542.06,0.15,0.247,0.842,-20.489 +units=m +no_defs"

#open dataset of all countries across the world
world = read_file("P:/UGIS/data/natural-earth/ne_10m_admin_0_countries.shp")

uk = world[(world.ISO_A3 == 'GBR')].to_crs(osgb).geometry.iloc[0]
#extract the UK from the dataset using the ISO_A3 initialism, project + extract the geometry - this is how we pull different pieces of the dataset

#this accesses the .geom_type property - stores (lineString, point, polygon properties!)
# you are printing with an 'f' string - prints text based on the data identified.
# knowing the type of an object is SO important for analysis - you can't use a .within() for a LineString!!!
# good practice to combine the .geom_type property with a conditional statement - ensure that your code is ROBUST if the analysis depends on geometry!

#if uk.geom_type == 'MultiPolygon':
    #anything within this block of code wouold only run if the geometry was a multipolygon
    
# BUT BUT BUT why is the UK a multipolygon? - made up of multiple territories - NORTH IRELAND
# 'multi' - can hold 1+ geometry in the same feature
# multipolygons contain lists of individual polygon objects - accessed using .geoms property

# we want to extract mainland Great Britain from the 'uk' multipolygon - remove other polygons such as North Ireland!
# HOW?! simple. loop through each polygon (via the .geoms property), then use the .area property to calc area - ONLY APPLICABLE TO multipolygons!
# we add a FAILSAFE - quit the analysis if we are dealing with anything other than a multipolygon:
#if uk.geom_type != 'MultiPolygon':
#        print("Geometry is not a MultiPolygon, exiting...")
#        exit()
        #look before you leap programming...checking to make sure we are not gonna make an error - YA DUMMY! DUMMYPROOFING
#.geom_type is the conditional statement to ensure it is only a multipolygon!
# '!=' MEANS not equal to! if you didn't already get that YA DUMMY!
# potential for if-elif-else statements? if criteria is not met!
EXCLUSION_AREA = 500000000
SIMPLIFICATION_PERC = 98
# why is the variable 'SIMPLIFICATION' used - we can interchange the desired level of simplification - easier than if we'd have hard-coded '98' into the script
# DONT REPEAT YOURSELF - this variable stops us from repeating the desired simplification % and thus prevents mistakes
# ELEGANT CODING!!! keep in mind FOR ASSESSMENTS
#----------------------------------------------------------------------------------------------
#working out which of it's polygons are the largest:

    
#initialise counter variables 
original_nodes = 0
original_length = 0
original_islands = 0

simplified_nodes = 0
simplified_length = 0
simplified_islands = 0

#empty list for coordinates to drop into
coord_list = []
original_lines = []
simplified_lines = []
#initialise the variables to hold coords + area of largest polygon - making your dropbox!!
biggest_area = 0
# we are then looping through each polygon in multi to see the biggest in mainland GBR
for poly in uk.geoms:
    #if it is biggest so far?
    if poly.area > biggest_area:
    #store the new value for biggest area
        biggest_area = poly.area
        #store the coords of the biggest polygon into this EMPTY LIST YA DUMME
        coord_list = list(poly.boundary.coords)
        #ensure minimum 3 nodes (minimum required for a polgyon)
        #make a linestring out of coords 
    before_line = LineString(coord_list)
    original_lines.append(before_line)
    
    #make sure to update the counter vairables previously initialised
    original_nodes += len(coord_list)
    original_length += before_line.length / 1000
    original_islands += 1
    
    
    
    if poly.area > EXCLUSION_AREA:
                   
        n_nodes = int(len(coord_list) / 100.0 * (100 - SIMPLIFICATION_PERC))
        #int() function converts a specified value into an integer number - FYI
    #NOW. we must ensure that there are minimum 3 nodes with this beauty
    
        if n_nodes < 3:
           nodes = 3    
        
#testing the new V-W function to remove one node and overwrite with a new, shorter list
        simplified_nodes = visvalingam_whyatt(coord_list, n_nodes)
        
        #make the resulting list of coords into a line
        after_line = LineString(simplified_nodes)
        simplified_lines.append(after_line)
#print(len(simplified_nodes)) # HURRAH you have your very own list of coords for the simplified_nodes
        

print(f"original node count: {original_nodes}")
print(f"original length: {original_length:.2f}km/n") # dividing by 1000 for kilometres  
        
        #making the resultant list of coords into a line
after_line = LineString(simplified_nodes)
print(f"simplified node count: {simplified_nodes}")
print(f"simplified length: {after_line:.2f}km/n")

# using the .length function to calculate the overall length if we were to connect the dots between all the coords!


        
     
#print(coords_list) # creating and outputting a list of predefined coordinates that define the boundary for the largest polygon within this multipolygon!
#biggest_area_km = biggest_area / 100000000
#print(biggest_area)
# how do we use .geoms here? we access the uk multipolygon and iterate over the underlying list of polygons within
# what the hell is list(poly.boundary.coords)?? Simple. extracts the boundary of the polygon (boundary interior) using the .boundary() and then extracts the relevant coords that define this polygon boundary! with .coords()
# we then use list() to .... well.. you know!
# last bit we convert to kilometres...well done mate!

#FIXED!!! HAHAHAHAHAHAAHA I WIN! - MY COORD_LIST WAS NOT IN THE FOR (in UK.GEOMS) loop!!!


#reporting the geometry type - in this case it is multipolygon! - CORRECT!
print(f"geometry type: {uk.geom_type}")


        
# NOTE! we are using a conditional statement - to ensure we have a MINIMUM of 3 nodes - think to triangles within Visvalingam-Whyatt algorithm


#----------------------------------------------------------------------------------------
# Now we know effective area for each point - MUST loop through + start removing nodes. 
# How can we do this? - repeatedly find the point w the smallest effective area + remove from list!
# BUT - FIRST - we need to make a copy (.copy() or deepcopy() if we are removing items from a list that we want to keep the original version of...
# simply using the assignment operator '=' n lists/dictionaries/immutable objects will simply produce a reference to the same location in memory
# HENCEFORTH (idk anymore) any changes made to the new copy will be reflected within origibal
# copy is a member function of 'list' object...you can import from a library called 'copy'
# are the contents of the list copied? (deep copy) 
# we are only going to be removing items from our list rather than editing items within it - SHALLOW COPY
  
# the .copy() function is ADDED to the V-W FUNCTION!

 


   # NOW we can do what we want with 'nodes' (shallow copy) without affecting 'areas' (the original)
    #repeatedly remove nodes until we have reduced to desired number - use a 'while' loop
    




# functions help avoid repetition - if you are using an algorithm or a mathematical formula - you should definitely turn it into a function to simplify




#PREPARE FOR GENERALISATION!
#Visvalingam-Whyatt algorithm - reduces a line to a defined # of nodes (points along line) (or vertices) - % of nodes that will be removed!



#THE Visvalingam-Whyatt Algorithm
# rather than adding the algorithm straight into our code - use function instead!
#Why? Uno) Makes it neater and keeps the code for a discrete job separate from rest of code
# Dos) We are able to call the function multiple times afterward , rather than copy-pasting code for who algorithm each time!

#ELEGANCE within code = MARKS WITHIN ASSESSMENTS!








# WE ARE NOW BUILDING THE MAP :)

# create map axis object, with two axes (maps)
fig, my_axs = subplots(1, 2, figsize=(16, 10))

# get the proj string definition for British National Grid (OSGB)
osgb = "+proj=tmerc +lat_0=49 +lon_0=-2 +k=0.9996012717 +x_0=400000 +y_0=-100000 +ellps=airy +towgs84=446.448,-125.157,542.06,0.15,0.247,0.842,-20.489 +units=m +no_defs"

# set titles
fig.suptitle("The Length of the Coastline of Mainland Great Britain")
my_axs[0].set_title(f"Original:\n{original_islands} islands, {original_length:,.0f}km, {original_nodes} nodes.")
my_axs[1].set_title(f"{SIMPLIFICATION_PERC}% Simplified & ${EXCLUSION_AREA / 1000000:,.0f}km^2$ Exclusion:\n{simplified_islands} islands, {simplified_length:,.0f}km, {simplified_nodes} nodes.")

# reduce the gap between the subplots
subplots_adjust(wspace=0)

# add the original coastline
GeoSeries(original_lines, crs=osgb).plot(
    ax=my_axs[0],
    color='blue',
    linewidth = 0.6,
	)

# add the new coastline
GeoSeries(simplified_lines, crs=osgb).plot(
    ax=my_axs[1],
    color='red',
    linewidth = 0.6,
	)

# edit individual axis
for my_ax in my_axs:

	# remove axes
	my_ax.axis('off')

	# add north arrow
	x, y, arrow_length = 0.95, 0.99, 0.1
	my_ax.annotate('N', xy=(x, y), xytext=(x, y-arrow_length),
		arrowprops=dict(facecolor='black', width=5, headwidth=15),
		ha='center', va='center', fontsize=20, xycoords=my_ax.transAxes)

	# add scalebar
	my_ax.add_artist(ScaleBar(dx=1, units="m", location="lower right"))
    

# save the result
savefig(f"P:/UGIS/understandinggis/week4/out/4.png", bbox_inches='tight')
print("done! ;]")
