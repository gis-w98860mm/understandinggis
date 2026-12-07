# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 09:57:36 2026

@author: w98860mm

"""
"""
--------------------IMPORTS---------------------------------
"""
from random import shuffle, choice
from matplotlib.pyplot import subplots, savefig, subplots_adjust
from copy import deepcopy

"""
-------------CLASS DEF------------------------------------------------------------------------
"""

class Schelling:
    
    # class variable containing list of neighbours
    neighbours = [ (i, j) for i in range(-1, 2) for j in range(-1, 2) if (i, j) != (0, 0) ] 
    
    print(neighbours)
    
    
    def __init__(self, width, height, empty_ratio, similarity_threshold, n_iterations):
        
        self.width = width
        self.height = height 
        self.empty_ratio = empty_ratio
        self.similarity_threshold = similarity_threshold
        self.n_iterations = n_iterations
        self.agents = {}
        
        
        # get all house addresses...
        all_houses = [(x, y) for x in range(self.width) for y in range(self.height)]
        
        # randomise houses list
        random_houses = shuffle(all_houses)
        
        # find a proportion of the all houses - using an empty_ratio parameter
        n_empty = int(len(all_houses) * empty_ratio)
        
        # instance variable for empty houses list
        self.empty_houses = all_houses[:n_empty]
        
        #print(n_empty, len(self.empty_houses))
        
        # all houses outside of those that are empty
        remaining_houses = all_houses[n_empty:]
        
        # different groups are defined - looping through remaining occupied houses
        red_group = [[coords, 'red'] for coords in remaining_houses[0::2]] # every other cell from 0 to the end
        
        blue_group = [[coords, 'blue'] for coords in remaining_houses[1::2]]
        
        # list slicing - these numbers in each group indicate the structure of the list being created - we start at 0 and move 2 intervals
        # secondly blue group - we start at 1 and move 2 interval - alternation
        
        
        #print(len(remaining_houses))
        #print(len(self.empty_houses))
        #print(len(all_houses))
        #print(red_group, blue_group)
        #print(all_houses)
        
        # concatenate - smash the two lists together into a single dictionary with 'dict()'
        self.agents.update(dict(red_group + blue_group))
        
        #print(self.agents)
        
    def is_unsatisfied(self, agent):
        
        count_similar = 0
        count_different = 0
        
        for n in self.neighbours:
            try:
            	# log whether the group of the neighbour matches the agent
            	if self.agents[(agent[0]+n[0], agent[1]+n[1])] == self.agents[agent]:
            		count_similar += 1
            	else:
            		count_different += 1
            
            # if we go off the edge of the map or house is empty, there is nothing to do
            except KeyError:
            	continue
        try:
          # return whether or not the proportion of similar neighbours meets the threshold
          return count_similar / (count_similar + count_different) < self.similarity_threshold
        
        # catch the situation when there are only empty neighbours
        except ZeroDivisionError:
          
          # if this is the case they will be satisfied
          return False
     

       
    


    def plot(self, my_ax, title):
      """
      * Plot the current state of the model
      """
      my_ax.set_title(title, fontsize=10, fontweight='bold')
      my_ax.set_xlim([0, self.width])
      my_ax.set_ylim([0, self.height])
      my_ax.set_xticks([])
      my_ax.set_yticks([])
    
      # plot agents one by one
      for agent in self.agents:
    
        # we can use the agent's group name as the colour directly!
        my_ax.scatter(agent[0]+0.5, agent[1]+0.5, color=self.agents[agent])
        
        
    def run(self):
        for i in range(1, self.n_iterations + 1):
            
            n_changes = +1
            
            self.old_agents = deepcopy(self.agents)
            
            for agent in self.old_agents:
                
                if self.is_unsatisfied(agent) == True:
                    
                    # randomly choose an empty house for them to move to
                    empty_house = choice(self.empty_houses)
                    
                    # add the new / remove the old location of the agent's house
                    self.agents[empty_house] = self.agents[agent]
                    del self.agents[agent]
                    
                    # add the new / remove the old house from the list of empty houses
                    self.empty_houses.append(agent)
                    self.empty_houses.remove(empty_house)
                    
                    # update the user
                    print(f"Iteration: {i+1}, Number of changes: {n_changes}")

                    # stop iterating if no changes happened
                    if n_changes == 0:
                      print(f"\nFound optimal solution at {i+1} iterations\n")
                      break
                    
        return i
                    


"""
----------------------------------MAIN BODY-----------------------
"""



schelling = Schelling(25, 25, 0.25, 0.6, 500)

# initialise plot with two subplots (1 row, 2 columns)
fig, my_axs = subplots(1, 2, figsize=(14, 6))

# reduce the gap between the subplots
subplots_adjust(wspace=0.1)

# plot the initial state of the model into the first axis
schelling.plot(my_axs[0], 'Initial State')


iterations = schelling.run()


#print(schelling.is_unsatisfied(list(schelling.agents.keys())[0]))

"""
---------------------------MAPPING--------------------------
"""



# add the overall title into the model
fig.suptitle(f"Schelling Model of Segregation ({schelling.similarity_threshold * 100:.2f}% Satisfaction after {iterations} iterations)")


# plot the result into the second axis
schelling.plot(my_axs[1], "Final State")




# output image
savefig(f"./out/11.png", bbox_inches='tight')
print("done")