#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Example: doublet lens with a cylindrical surface term.

This example adds cylindrical behavior to one surface of a doublet and traces
the resulting astigmatic ray behavior in two 2D projections.

What this example teaches:
- how to use `Cylinder_Rxy_Ratio`
- how surface tilt and `AxisMove` interact with cylindrical geometry
- why inspecting more than one 2D projection can be useful

Expected output:
- two 2D plots from different viewing directions

Units:
- distances are in millimeters
- wavelengths are in micrometers
"""

import sys
from pathlib import Path

import numpy as np

sys.path.append(str(Path(__file__).resolve().parents[2]))
import KrakenOS as Kos

import matplotlib.pyplot as plt
plt.close('all')


# absolute locations of lenses
offset_z_L1 = 21
offset_x_L1 = -31.65
tilt_L1 = 2.72  
offset_img = 21.85*25.4

# Laser Diode
P_Obj = Kos.surf()
P_Obj.Rc = 0.0
P_Obj.Thickness = offset_z_L1                                # location of lens
P_Obj.Glass = "AIR"
P_Obj.Diameter = 5.0

# Thorlabs ACL50832 Asph lens, spherical side first
L1a = Kos.surf()
L1a.Rc = 99.63679
L1a.Thickness = 25
L1a.Glass = "B270"
L1a.Diameter = 50.8
L1a.TiltY = tilt_L1
L1a.DespX = offset_x_L1

L1b = Kos.surf()
L1b.Rc = -18.32253
L1b.k  = -0.7980728
L1b.AspherData = np.zeros(10)
L1b.AspherData[0] =  0.0              # 2nd Order
L1b.AspherData[1] =  3.4036234e-06    # 4th Order
L1b.AspherData[2] =  6.8362712e-09    # 6th Order
L1b.AspherData[3] = -1.9656086e-11    # 8th Order
L1b.Thickness =  np.abs(offset_x_L1)/np.sin(np.radians(tilt_L1)) -25 # this gets the image back centered on Z
L1b.Glass = "AIR"
L1b.Diameter = 50.8


P_Ima = Kos.surf()
P_Ima.Rc = 0.0
P_Ima.Thickness = 0.0
P_Ima.Glass = "AIR"
P_Ima.Diameter = 50.0
#P_Ima.TiltY = 90-tilt_L1
P_Ima.DespZ =  (offset_img - offset_z_L1 - np.abs(offset_x_L1)/np.tan(np.radians(tilt_L1))) * np.cos(np.radians(tilt_L1))
P_Ima.DespX = -(offset_img - offset_z_L1 - np.abs(offset_x_L1)/np.tan(np.radians(tilt_L1))) * np.sin(np.radians(tilt_L1))

A = [P_Obj, L1a, L1b, P_Ima]
config = Kos.Setup()


System = Kos.system(A, config)
Rays = Kos.raykeeper(System)

theta_y = 0
for theta_x in np.linspace(-30,35,5):
    dCos = [np.sin(np.deg2rad(theta_x)), np.sin(np.deg2rad(theta_y)),1.]
    System.Trace([-1.3*25.4,0.,0.], dCos, 520./1000.)
    Rays.push()

theta_x = 0
for theta_y in np.linspace(-25,25,5):
    dCos = [np.sin(np.deg2rad(theta_x)), np.sin(np.deg2rad(theta_y)),1.]
    System.Trace([-1.3*25.4,0.,0.], dCos, 520./1000.)
    Rays.push()

# plot the side and top views
Kos.display2d(System,Rays, 0)
Kos.display2d(System,Rays, 1)

# plot the ray positions on the image plane
X, Y, Z, L_out, M_out, N_out = Rays.pick(-1)
fig,ax = plt.subplots(1,1,figsize=(6,6))
ax.plot(X,Y,'.')

#print(offset_L2,np.max(Y) - np.min(Y))
