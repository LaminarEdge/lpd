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
offset_L1 = 8.85
offset_L2 = 15.6
offset_img = 21.85*25.4

# Laser Diode
P_Obj = Kos.surf()
P_Obj.Rc = 0.0
P_Obj.Thickness = offset_L1                               # location of first lens
P_Obj.Glass = "AIR"
P_Obj.Diameter = 5.0

# Thorlabs 1942 Cyl lens, curved side first
L1a = Kos.surf()
L1a.Rc = 0.0
L1a.Thickness = 4.3
L1a.Glass = "BK7"
L1a.Diameter = 10.0

L1b = Kos.surf()
L1b.Rc = -6.6
L1b.Thickness = offset_L2 - (offset_L1 + 4.3)              # location of second lens
L1b.Glass = "AIR"
L1b.Diameter = 10
L1b.Cylinder_Rxy_Ratio = 0.0
L1b.TiltZ = 0


# Thorlabs 1095 Cyl lens, plano side first
L2a = Kos.surf()
L2a.Rc = 0.0
L2a.Thickness = 6.1
L2a.Glass = "BK7"
L2a.Diameter = 16.0

L2b = Kos.surf()
L2b.Rc = -9.1
L2b.Thickness = offset_img - (offset_L2 + 6.1)             # location of image
L2b.Glass = "AIR"
L2b.Diameter = 16.0
L2b.Cylinder_Rxy_Ratio = 0.0
L2b.TiltZ = 90


P_Ima = Kos.surf()
P_Ima.Rc = 0.0
P_Ima.Thickness = 0.0
P_Ima.Glass = "AIR"
P_Ima.Diameter = 50.0


A = [P_Obj, L1a, L1b, L2a, L2b, P_Ima]
config = Kos.Setup()


System = Kos.system(A, config)
Rays = Kos.raykeeper(System)

for theta_x in np.linspace(-11,11,5):
    for theta_y in np.linspace(-4,4,5):
        dCos = [np.sin(np.deg2rad(theta_x)), np.sin(np.deg2rad(theta_y)),1.]
        System.Trace([0.,0.,0.], dCos, 520./1000.)
        Rays.push()


# plot the side and top views
Kos.display2d(System,Rays, 0)
Kos.display2d(System,Rays, 1)

# plot the ray positions on the image plane
X, Y, Z, L_out, M_out, N_out = Rays.pick(-1)
fig,ax = plt.subplots(1,1,figsize=(6,6))
ax.plot(X,Y,'.')

print(f'{offset_L1:1.3f},{offset_L2:1.3f}  -  {np.max(X) - np.min(X):1.3f},{np.max(Y) - np.min(Y):1.3f}')
