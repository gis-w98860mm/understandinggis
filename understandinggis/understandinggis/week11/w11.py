# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 09:57:36 2026

@author: w98860mm

"""
"""
--------------------IMPORTS---------------------------------
"""
from random import shuffle

"""
-------------CLASS DEF------------------------------------------------------------------------
"""

class Schelling:
    
    def __init__(self, width, height, empty_ratio, similarity_threshold, n_iterations):
        
        self.width = width
        self.height = height 
        self.empty_ratio = empty_ratio
        self.similarity_threshold = similarity_threshold
        self.n_iterations = n_iterations
        self.agents = {}
        
        
        # get all house addresses...
        all_houses = [(x, y) for x in range(self.width) for y in range(self.height)]
        
        random_houses = shuffle(all_houses)
        
        n_empty = int(len(all_houses) * empty_ratio)
        
        self.empty_houses = all_houses[:n_empty]
        
        print(n_empty, len(self.empty_houses))
        
        remaining_houses = all_houses[n_empty:]
        print(n_empty)
        print(remaining_houses)
        
        #print(all_houses)
        




"""
----------------------------------MAIN BODY-----------------------
"""

schelling = Schelling(25, 25, 0.25, 0.6, 500)



