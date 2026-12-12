
# math libraries
import numpy as np
from numpy.linalg import norm
import sympy
from sympy import *

import pandas as pd


#interpolación

from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from scipy.interpolate import make_smoothing_spline
from scipy.spatial import Delaunay
from scipy.interpolate import interp2d
from scipy.interpolate import griddata
from scipy.interpolate import LinearNDInterpolator
from scipy.interpolate import NearestNDInterpolator


# plotting libraries
from matplotlib.path import Path
import plotly.offline as go_offline
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import matplotlib as mpl
import matplotlib.ticker as ticker

import GM_data
from GM_data import *

# Superficie de interpolación
def surface(grid,metodo,leng): #metodo='linear', 'cubic' o 'nearest', leng=puntos en linespace

    tx=grid[0]
    ty=grid[1]
    tz=grid[2]

    X = np.linspace(min(tx), max(tx),leng)
    Y = np.linspace(min(ty), max(ty),leng)
    X,Y = np.meshgrid(X, Y)  # 2D grid for interpolation
    Z = griddata((tx,ty),tz,(X,Y),method=metodo)
    
    return [tx,ty,tz,X,Y,Z]

def surface_dat(surface,color,op,t,nam,gr):
    return go.Surface(  x=surface[3],y=surface[4],z=surface[5],
                           colorscale=color,
                           opacity = op,
                           name=nam,
                           legendgroup=gr,
                           showlegend=t,
                           showscale=False)

#  El plano vertical por debajo de una curva

def debajo(a,b,c,prof, opac, co ,nombre,gr,tr):
    # 1. Crear los datos de la curva en el espacio 
    x = a
    y = b
    z = c  # Altura de la curva

    # 2. Definir la base de la "pared" (el suelo)
    # Proyectamos la misma X e Y pero con Z = 0 (o cualquier altura base fija)
    z_base=np.array([prof for i in range(len(z))])

    # 3. Combinar los puntos de la curva y de la base
    # Los primeros N puntos serán la curva de arriba; los siguientes N serán la base
    X_mesh = np.concatenate([x, x])
    Y_mesh = np.concatenate([y, y])
    Z_mesh = np.concatenate([z, z_base])

    # 4. Crear los índices de triangulación (i, j, k) para conectar los puntos
    # Cada segmento vertical se compone de dos triángulos (un cuadrilátero)
    N = len(x)
    i = []
    j = []
    k = []

    for idx in range(N - 1):
        # Primer triángulo del cuadrilátero
        i.append(idx)
        j.append(idx + 1)
        k.append(idx + N)

        # Segundo triángulo del cuadrilátero
        i.append(idx + 1)
        j.append(idx + N + 1)
        k.append(idx + N)

    return go.Mesh3d(
            x=X_mesh,
            y=Y_mesh,
            z=Z_mesh,
            i=i,
            j=j,
            k=k,
            color=co,
            opacity=opac,
            name=nombre,
            legendgroup=gr,
            showlegend=tr
        )

# un plano horizontal limítado por un polígono

def tapa_dwn(datos,dwn,color,op,nom,gr,tr):
    vertices_2d = np.array([[datos[0][i],datos[1][i]] for i in range(len(datos[0]))])

    # Definir la coordenada Z fija para situarlo en el espacio 3D
    z_coord = dwn
    z = np.full(len(vertices_2d), z_coord)
    x = vertices_2d[:, 0]
    y = vertices_2d[:, 1]

    # 2. Triangulación de Delaunay en 2D
    tri = Delaunay(vertices_2d)

    # 3. Filtrar los triángulos que caen FUERA del polígono no convexo
    # Creamos un camino (Path) con los vértices para evaluar si el centro de cada triángulo está dentro
    path = Path(vertices_2d)
    triangulos_filtrados = []

    for t in tri.simplices:
        # Calculamos el baricentro (centro de gravedad) del triángulo
        baricentro = vertices_2d[t].mean(axis=0)
        # Si el centro está dentro del polígono, conservamos el triángulo
        if path.contains_point(baricentro):
            triangulos_filtrados.append(t)

    triangulos_filtrados = np.array(triangulos_filtrados)

    # Índices para go.Mesh3d
    i = triangulos_filtrados[:, 0]
    j = triangulos_filtrados[:, 1]
    k = triangulos_filtrados[:, 2]
    # Añadir el relleno del polígono (Mesh3D)
    return go.Mesh3d(
            x=x, y=y, z=z,
            i=i, j=j, k=k,
            color=color,
            opacity=op,
            name=nom,
            legendgroup=gr,
            showlegend=tr)

def interp_topo2(x,y):
    return interp_topo(x,y)-15

#from shapely.geometry import Polygon, Point

from shapely.geometry import LineString
import shapely
from shapely import LineString, Point, Polygon


def tapa_up(w,color,nombre,gr,tr,d):
    # 1. Definir los vértices del polígono NO CONVEXO en el plano XY (ejemplo en forma de L)
    # El último vértice se repite para cerrar el polígono
    vertices_poligono = [[w[0][i],w[1][i]] for i in range(len(w[0]))]
    xmin=min(w[0])
    xmax=max(w[0])
    ymin=min(w[1])
    ymax=max(w[1])
    # Crear el objeto Path de matplotlib (maneja nativamente formas no convexas)
    camino_poligono = Path(vertices_poligono)

    # 2. Crear la malla de la superficie 3D (X, Y)
    x = np.linspace(xmin,xmax+100, d)
    y = np.linspace(ymin,ymax, d)
    X, Y = np.meshgrid(x, y)

    # Definir la función Z de la superficie (ejemplo: un paraboloide invertido)
    Z = interp_topo2(X,Y)
    # 3. Filtrar los puntos que están fuera del polígono no convexo
    # Aplanamos las matrices para evaluar punto por punto
    puntos = np.vstack((X.flatten(), Y.flatten())).T

    # Comprobar si cada punto (x, y) está dentro del polígono no convexo
    dentro_del_poligono = camino_poligono.contains_points(puntos)

    # Reseccionar Z para que tenga la misma forma tridimensional
    Z_recortada = Z.copy().flatten()

    # Asignar NaN (Not a Number) a los puntos de Z que están fuera. 
    # Plotly no dibuja las celdas cuyos vértices contienen NaN.
    Z_recortada[~dentro_del_poligono] = np.nan
    Z_recortada = Z_recortada.reshape(Z.shape)
    # Añadir la superficie 3D recortada
    return go.Surface(x=X,
                  y=Y,
                  z=Z_recortada, 
                  name=nombre,
                  legendgroup=gr,
                  colorscale=color,
                  showscale=tr)


