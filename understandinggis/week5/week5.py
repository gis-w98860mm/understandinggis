#importing the trigonometry function
from math import sin, cos, tan, radians 

# we are computing the point offset (change in x and y from one point to another - using triangles and trig)
def compute_offset(origin, distance, direction):
    # calculating the adj (x) and the opp (y)
    offset_x = origin[0] + cos(radians(direction)) * distance 
    offset_y = origin[1] + sin(radians(direction)) * distance
    return (offset_x, offset_y)
    
origin = (345678, 456789)
destination = compute_offset(origin, 1011, 123) # moving 1011m in a direction of 123 degrees
print("CORRECT!!:D" if (int(destination[0]), int(destination[1])) == (345127, 457636) else f"INCORRECT!! Error: {(int(destination[0])-345127, int(destination[1])-457636)}")
#prints my output