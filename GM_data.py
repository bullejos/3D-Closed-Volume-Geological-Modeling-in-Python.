# math libraries
import numpy as np
from numpy.linalg import norm
import sympy
from sympy import *

import pandas as pd


from scipy.interpolate import CubicSpline
from scipy.interpolate import interp2d
from scipy.interpolate import griddata
from scipy.interpolate import LinearNDInterpolator
from scipy.interpolate import NearestNDInterpolator


# Custom functions
def contact_tr(csv,elevation_gain):
    tr=pd.read_csv(csv)
    tr1=tr[['X','Y','Z']].to_numpy()
    tx=[x[0] for x in tr1]
    ty=[x[1] for x in tr1]
    telv=[x[2]+elevation_gain for x in tr1]
    return [tx,ty,telv]


def suave(coorx,coory):
    xr=[round(x) for x in coorx]
    yr=[round(x) for x in coory]
    ax=np.array(xr)
    ay=np.array(yr)
    cs=CubicSpline(ax,ay) # más suave con make_smoothing_spline(ax, ay, lam=1.0)
    x_suave = np.linspace(ax.min(),ax.max(), 200)
    y_suave = cs(x_suave)
    return (x_suave,y_suave)

# La topo
DATADIR='data/' # Directory with the data
topo=pd.read_csv(DATADIR+'cuadricula.csv')

topo1=topo[['X','Y','SAMPLE_1']].to_numpy()
topox=[x[0] for x in topo1]
topoy=[x[1] for x in topo1]
topoelv=[x[2] for x in topo1]
interp_topo = LinearNDInterpolator(list(zip(topox,topoy)),topoelv)
