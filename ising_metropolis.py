#!/usr/bin/env python3
# -*- coding: utf-8 -*-


import math as m
import numpy as np
import matplotlib.pyplot as plt
import random as r
import time


thermalization = 1000	# number of sweeps to equilibrate at each T
num_mc_steps = 10000    # number of Monte Carlo sweeps for each T

cnt_L = 0

# Tc = 2/ln(1+sqrt(2)) = 2.269185314213 ..

Temperatures = [4, 3.5, 3, 2.7, 2.5, 2.4, 2.35, 2.3, 2.29, 2.28, 2.27, 2.2, 2.25, 2.24, 2.23, 2.22, 2.21, 2.2, 2.1, 2.0, 1.8, 1.5, 1, 0.5]

# Testing purposes:
# Sizes = [5,10,20]
Sizes = [22,50,70]

M=np.zeros((len(Sizes),len(Temperatures)))      # initialize a matrix where we insert the values of the magnetization |M|
M2=np.zeros((len(Sizes),len(Temperatures)))     # initialize a matrix where we insert the values of M^2
M4=np.zeros((len(Sizes),len(Temperatures)))     # initialize a matrix where we insert the values of M^4
En=np.zeros((len(Sizes),len(Temperatures)))     # initialize a matrix where we insert the values of the energy
En2=np.zeros((len(Sizes),len(Temperatures)))    # initialize a matrix where we insert the values of the energy square

UL=np.zeros((len(Sizes),len(Temperatures)))     # initialize a matrix for Binder cumulant UL
C=np.zeros((len(Sizes),len(Temperatures)))      # initialize a matrix for specific heat C

# one sweep

def sweep(lattice):
    for i in range(L):
        for j in range(L):
            neighbours = []
            if (i % 2 == 0 and j % 2 == 0) or (i % 2 == 1 and j % 2 == 1):  # vertices
                neighbours = [(i, (j + 1) % L), ((i + 1) % L, j), (i, (j - 1) % L), ((i - 1) % L, j)]
            else:  # midpoints of the sides
                neighbours = [((i - 1) % L, (j - 1) % L), ((i + 1) % L, (j + 1) % L), ((i - 1) % L, (j + 1) % L), ((i + 1) % L, (j - 1) % L)]
            dE = 2*lattice[i][j]*sum([lattice[x][y] for x, y in neighbours])
            if dE < 0 or r.random() < m.exp(-dE/T):
                lattice[i][j] = -lattice[i][j]
    return lattice
                
# measure magnetization

def magnetization(lattice):
        return(np.sum(lattice))


# measure energy

def energy(lattice):
    E = 0
    for i in range(L):
        for j in range(L):
            if (i % 2 == 0 and j % 2 == 0) or (i % 2 == 1 and j % 2 == 1):  
                E += -lattice[i][j]*(lattice[(i+1)%L][j]+lattice[i][(j+1)%L])
    return E

# do simulations

for L in Sizes:
	lattice=[[np.sign(-1 + 2 *r.random()) for i in range(L)] for i in range(L)]   # initialize the lattice with random spins
	cnt_T =0
	for T in Temperatures:
		print("L =", L, ", T =", T)

# Thermalize (required for each T)
		print("thermalization")
		for mc_step in range(thermalization):
			sweep(lattice)

# Start Monte Carlo simulation with calculation of M, U, and C
		print("measuring")
		mean, mean2, mean4 = 0, 0, 0
		meanE, meanE2 = 0, 0
		for mc_step in range(num_mc_steps):
			sweep(lattice)
			Mact = magnetization(lattice)/L/L  # L squared = N
			mean += abs(Mact)
			mean2 += Mact**2
			mean4 += Mact**4
			Eact = energy(lattice)
			meanE += Eact
			meanE2 += Eact**2
    #if mc_step % 10 ==0:
				#plt.imshow(lattice)
				#plt.pause(0.1)
				#plt.clf()
		mean = mean/num_mc_steps
		mean2 = mean2/num_mc_steps
		mean4 = mean4/num_mc_steps
		meanE = meanE/num_mc_steps
		meanE2 = meanE2/num_mc_steps
		print("|M| =", mean, ", E =", meanE)
		M[cnt_L][cnt_T] = mean # for each size and each temperature
		M2[cnt_L][cnt_T] = mean2 
		M4[cnt_L][cnt_T] = mean4 # Binder cumulant
		En[cnt_L][cnt_T] = meanE
		En2[cnt_L][cnt_T] = meanE2 # for the specific heat 
		print("# =======")

		cnt_T += 1
		
	cnt_L += 1
  
# magnetization per site

plt.subplot(221)
line1, = plt.plot(Temperatures, M[0], label = "L = " + str(Sizes[0]))  
line2, = plt.plot(Temperatures, M[1], label = "L = " + str(Sizes[1])) 
line3, = plt.plot(Temperatures, M[2], label = "L = " + str(Sizes[2]))
plt.legend(handles = [line1,line2,line3])
plt.xlabel('T')
plt.ylabel('<|M|>')	

# Binder cumulant

for L in range(len(Sizes)):
        for T in range(len(Temperatures)):
                UL[L][T] = 1-M4[L][T]/(3*M2[L][T]**2)
plt.subplot(222)
line1, = plt.plot(Temperatures, UL[0], label = "L = " + str(Sizes[0]))
line2, = plt.plot(Temperatures, UL[1], label = "L = " + str(Sizes[1]))
line3, = plt.plot(Temperatures, UL[2], label = "L = " + str(Sizes[2]))
plt.legend(handles = [line1,line2,line3])
plt.xlabel('T')
plt.ylabel('B')

# Specific heat per site

for L in range(len(Sizes)):
        for T in range(len(Temperatures)):
                C[L][T] = (En2[L][T] - En[L][T]**2)/(Temperatures[T]*Sizes[L])**2
plt.subplot(223)
line1, = plt.plot(Temperatures, C[0], label = "L = " + str(Sizes[0]))
line2, = plt.plot(Temperatures, C[1], label = "L = " + str(Sizes[1]))
line3, = plt.plot(Temperatures, C[2], label = "L = " + str(Sizes[2]))
plt.legend(handles = [line1,line2,line3])
plt.xlabel('T')
plt.ylabel('U_L')
plt.show()		



