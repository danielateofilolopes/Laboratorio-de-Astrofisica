#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Feb  5 13:23:42 2022

@author: antonio
"""
import numpy as np
from matplotlib import pyplot as plt
from scipy.interpolate import UnivariateSpline

file1='fnz'
#np.loadtxt(file, skiprows=1)

# Lists of variables computed in Bubble fnz file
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

# Get data
f = open(file1, 'r')
for line in f.readlines():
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
        
f.close()

# Rename arrays
r_arr=np.array(r)
z_arr=np.array(bzz)
a1_arr=np.array(a1)
a1dot_arr=np.array(a1dot)
a2_arr=np.array(a2)
a2dot_arr=np.array(a2dot)

c=1.
dx=20.
# Computation of the derivative of a2dot
a2dotprime_arr=np.gradient(a2dot_arr,dx, edge_order=2)

#This is the function we need to compute the antiderivative (primitiva)
tointegrate=a2dotprime_arr/a2dot_arr * c/(z_arr+1.)**2.

# compute the antiderivatie (primitiva) of the function "tointegrate"
spl = UnivariateSpline(z_arr, tointegrate, s=0)              
print(spl(0.12), spl.antiderivative()(0.12), spl.antiderivative().derivative()(0.12))

#computation of the LTB redshift drift
zdrift=[]
for ind in range(len(z_arr)):
    xz=z_arr[ind]
    zdrift.append(float( spl.antiderivative()(xz) * (xz+1) ) )
    
print(zdrift)
#zdrift=(z_arr+1)*np.array(F)

# we plot the results
#plt.plot(z_arr, a2dotprime_arr, '-+', label='a2dotprime')
#plt.plot(z_arr, tointegrate, '-+', label='data')
#plt.ylabel('d_r [dz/dt0 / (1+z)]')
plt.plot(z_arr,z_arr-z_arr,'-', linestyle='dotted', color='black')
plt.plot(z_arr, zdrift, '-', label='GBH h=0.65; Om_in=0.25; r=1100')
#plt.ylabel('dz/dt0 / (z+1)')
plt.ylabel('dz/dt0')
plt.xlabel('z')
plt.legend()


