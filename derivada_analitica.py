# -*- coding: utf-8 -*-
"""
Created on Fri Feb  4 15:05:24 2022

@author: danie
"""

import numpy as np
from matplotlib import pyplot as plt

# we sample a sin(x) function
dx = np.pi/10
x = np.arange(0,2*np.pi,dx)
y=np.sin(x)

# we calculate the derivative, with np.gradient
yprime=np.gradient(y,dx, edge_order=2)
              
# we plot the data
plt.plot(x, y, '-+', label='data')
#then the derifiative of the data
plt.plot(x, yprime, '-*', label='data derivative')
# we compare it with the exact first derivative, i.e. cos(x)
plt.plot(x,np.cos(x), label='exact deriviative')
plt.legend()
