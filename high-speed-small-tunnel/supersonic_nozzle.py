# -*- coding: utf-8 -*-
"""
Planar Nozzle Calculation

Inlet and Outlet are 0.75 inch square channels

based on the example:
    https://pygasflow.readthedocs.io/en/stable/examples/tut-1.html

"""
import numpy as np
import matplotlib.pyplot as plt
from pygasflow.isentropic import get_ratios_from_mach
from pygasflow.nozzles import CD_Min_Length_Nozzle
from pygasflow.solvers import De_Laval_Solver

#plt.close('all')


# Mach Number
M = 4

# width of nozzle (not used in calc)
W = 0.75     # inch

# inlet radius (half height of inlet)
Ri = 0.375

# exit radius (half height of exit)
Re = 0.375

# supply air pressure
P0_psi = 300




# throat radius (half height)
#A = 2*R*W, so area ratio is just the ratio of R
info = get_ratios_from_mach(M,gamma=1.4)
ar = info[7]    # A/A*
Rt = Re/ar

fig,ax = plt.subplots(3,1,figsize=(8,12))

# planar nozzle calc, looks like the MOC approach, which for some reason is only implemented for planar nozzles? the axi soln is identical to the planar, so i think the keyword arg is ignored
nozzle = CD_Min_Length_Nozzle(Ri, Re, Rt, theta_c=30, n_lines=20, geometry_type='planar')





x1, y1 = nozzle.build_geometry()
ax[0].plot(x1, y1, 'C0')
ax[0].plot(x1, -y1, 'C0')
ax[0].set_xlabel("Length [in]")
ax[0].set_ylabel("Nozzle Wall [in]")
ax[0].minorticks_on()
ax[0].grid(which='major', linestyle='-', alpha=0.7)
ax[0].grid(which='minor', linestyle=':', alpha=0.5)
ax[0].axis('equal')


solver = De_Laval_Solver(gamma=1.4, R=287.05, T0=298, P0=P0_psi*6895, nozzle=nozzle, Pb_P0_ratio=11.6/P0_psi)

L, M,  P_ratios, rho_ratios, T_ratios = solver.flow_results
print(solver.current_flow_condition)

# this is kg/s with the standard inputs to De_Leval_Solver, so convert to CFM to gauge how long we can run with a fixed upstream supply
print(f'Mass Flow Rate: {solver.mass_flow_rate*293*287*2119/(90*6895)} CFM @ 90 psi')


ax[1].plot(L,M)
ax[1].set_xlabel("Length [in]")
ax[1].set_ylabel("Mach")
ax[1].minorticks_on()
ax[1].grid(which='major', linestyle='-', alpha=0.7)
ax[1].grid(which='minor', linestyle=':', alpha=0.5)

ax[2].plot(L,11.6*np.ones_like(L),'k--',label='room')
ax[2].plot(L,P0_psi*P_ratios,label='flow')
ax[2].set_xlabel("Length [in]")
ax[2].set_ylabel("Static Pressure [psi]")
ax[2].legend()
ax[2].minorticks_on()
ax[2].grid(which='major', linestyle='-', alpha=0.7)
ax[2].grid(which='minor', linestyle=':', alpha=0.5)

fig.tight_layout()
