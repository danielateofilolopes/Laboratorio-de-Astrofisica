# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import matplotlib.pyplot as plt

fnz = open("fnz","r")
lines = fnz.readlines()

r = [] 
z = []

for line in lines:
    values = line.split()
    r.append(values[0])
    z.append(values[11])

#print (r)
#print (z)

#plt.figure()
#plt.xlabel('r')
#plt.ylabel('z')
#plt.plot(r, z, 'k')
#plt.show()
    
dr = []
dz = []

r0 = 0
for r0 in range(len(r)-1):
    dR = float(r[r0+1]) - float(r[r0])
    dr.append(dR)
    
#print (dr)    

z0 = 0
for z0 in range(len(z)-1):
    dZ = float(z[z0+1]) - float(z[z0])
    dz.append(dZ)

#print (dz)
    
der = []
# dz/dt = (dz/dr)*(dr/dt) = c*(dz/dr)
# unidades de dz/dr = Mpc^(-1)
c = 3e8 #m/s

for idz in range (len(dz)):
    div = (dz[idz]/dr[idz])*c
    der.append(div)

z_array = np.asfarray(z,float)
dx = 20.0
yprime = np.gradient(z_array, dx)

r2 = r[0:len(r)-1]     
plt.figure()
plt.title('(dz/dr)*c')
#plt.axis()
plt.plot(z, yprime, '*', label='gradient')
#plt.plot(r2, der, '+', label='finite')
plt.legend()
plt.show()