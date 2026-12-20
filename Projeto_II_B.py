# -*- coding: utf-8 -*-
"""
Created on Wed Feb 16 15:59:40 2022

@author: danie
"""

import numpy as np
from matplotlib import pyplot as plt
from scipy.interpolate import UnivariateSpline

fnz = open("fnz","r")

r = []
density = []
a1 = []
a1dot = []
a2 = []
a2dot = []
Ht = []
Hr = []
k = []
pk = []
pm = []
bzz = []
dHr = []
dHt = []

for line in fnz.readlines():
	tmp = line.split("\t")
	if len(tmp) >= 11:
		r.append(float(tmp[0]))
		density.append(float(tmp[1]))
		a1.append(float(tmp[2]))
		a1dot.append(float(tmp[3]))
		a2.append(float(tmp[4]))
		a2dot.append(float(tmp[5]))
		Ht.append(float(tmp[6]))
		Hr.append(float(tmp[7]))
		k.append(float(tmp[8]))
		pk.append(float(tmp[9]))
		pm.append(float(tmp[10]))
		bzz.append(float(tmp[11]))
		dHr.append(float(tmp[12]))
		dHt.append(float(tmp[13]))     
fnz.close()

r_arr=np.array(r)
z_arr=np.array(bzz)
a1_arr=np.array(a1)
a1dot_arr=np.array(a1dot)
a2_arr=np.array(a2)
a2dot_arr=np.array(a2dot)

c=1.

d_a2dot = []
d_r = []

r0 = 0
for r0 in range(len(r)-1):
    dR = float(r[r0+1]) - float(r[r0])
    d_r.append(dR)
    
#print (d_r)    

a2dot0 = 0
for a2dot00 in range(len(a2dot)-1):
    dA2DOT = float(a2dot[a2dot0+1]) - float(a2dot[a2dot0])
    d_a2dot.append(dA2DOT)

#print (d_a2dot)
    
der = []

for idz in range (len(d_a2dot)):
    div = (d_a2dot[idz]/d_r[idz])
    der.append(div)
    
der_arr=np.array(der)
a2dot_array_2 = a2dot_arr[0:169]
z_array_2 = z_arr[0:169]
    
tointegrate=der_arr/a2dot_array_2 * c/(z_array_2+1.)**2.

spl = UnivariateSpline(z_array_2, tointegrate, s=0)              
print(spl(0.12), spl.antiderivative()(0.12), spl.antiderivative().derivative()(0.12))

zdrift=[]
for ind in range(len(z_array_2)):
    xz=z_array_2[ind]
    zdrift.append(float( spl.antiderivative()(xz) * (xz+1) ) )
    
print(zdrift)
#zdrift=(z_arr+1)*np.array(F)

#plt.plot(z_arr, a2dotprime_arr, '-+', label='a2dotprime')
#plt.plot(z_arr, tointegrate, '-+', label='data')
#plt.ylabel('d_r [dz/dt0 / (1+z)]')
plt.plot(z_array_2,z_array_2-z_array_2,'-', linestyle='dotted', color='black')
plt.plot(z_array_2,zdrift, '-', label='GBH h=0.65; Om_in=0.25; r=1100')
#plt.ylabel('dz/dt0 / (z+1)')
plt.ylabel('dz/dt0')
plt.xlabel('z')
plt.legend()


