# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 09:57:36 2026

@author: w98860mm
"""

class Schelling:
    
    def __init__(self, width, height, empty_ratio, similarity_threshold, n_iterations):
        
        self.width = width
        self.height = height 
        self.empty_ratio = empty_ratio
        self.similarity_threshold = similarity_threshold
        self.n_iterations = n_iterations
        

schelling = Schelling(25, 25, 0.25, 0.6, 500)




