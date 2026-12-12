import pandas as pd
import numpy as np
from scipy.interpolate import CubicSpline

def contact_tr(csv,elevation_gain):
    tr=pd.read_csv(csv)
    tr1=tr[['X','Y','Z']].to_numpy()
    tx=[x[0] for x in tr1]
    ty=[x[1] for x in tr1]
    telv=[x[2]+elevation_gain for x in tr1]
    return [tx,ty,telv]

# Box

box=contact_tr('box_AB.csv',0)

# Main F

BB_Fault=contact_tr('csv definitivos/Barranco_Blanco_Fault.csv',0)
V_Fault=contact_tr('csv definitivos/Ventos_Fault.csv',0)

# Secundary Faults

F1=contact_tr('csv definitivos/Secondary_Fault_1.csv',0)
F2=contact_tr('csv definitivos/Secondary_Fault_2.csv',0)
F3=contact_tr('csv definitivos/Secondary_Fault_3.csv',0)
F4=contact_tr('csv definitivos/Secondary_Fault_4.csv',0)
F5=contact_tr('csv definitivos/Secondary_Fault_5.csv',0)
F6=contact_tr('csv definitivos/Secondary_Fault_6.csv',0)
F7=contact_tr('csv definitivos/Secondary_Fault_7.csv',0)
SeF=[F1,F2,F3,F4,F5,F6,F7]

# Salt walls
swe=contact_tr('csv definitivos/Salt Wall East.csv',0)
sww=contact_tr('csv definitivos/Salt Wall West.csv',0)

# Blocks
# Sarganella Block
SarganellaB1=contact_tr('csv definitivos/Sarganella Block1.csv',0)
SarganellaB2=contact_tr('csv definitivos/Sarganella Block2.csv',0)
SarganellaB3=contact_tr('csv definitivos/Sarganella Block3.csv',0)
# Ventos Block
VentosBintra=contact_tr('csv definitivos/Ventos Block intra.csv',0)
VentosBmedio=contact_tr('csv definitivos/Ventos Block medio.csv',0)
VentosBup=contact_tr('csv definitivos/Ventos Block up.csv',0)


# Bordes

# Serravallian
Seborde=contact_tr('csv definitivos/Serravallian borde.csv',0)

# Tortonienses
T1borde_dwn=contact_tr('csv definitivos/Tor1borde dwn.csv',0)
T1borde_up=contact_tr('csv definitivos/Tor1borde up.csv',0)

T2borde_dwn=contact_tr('csv definitivos/Tor2borde dwn.csv',0)
T2borde_up=contact_tr('csv definitivos/Tor2borde up.csv',0)

T3borde_dwn=contact_tr('csv definitivos/Tor3borde dwn.csv',0)
T3borde_up=contact_tr('csv definitivos/Tor3borde up.csv',0)

T4borde_dwn=contact_tr('csv definitivos/Tor4borde dwn.csv',0)
T4borde_up=contact_tr('csv definitivos/Tor4borde up.csv',0)

T5borde_dwn=contact_tr('csv definitivos/Tor5borde dwn.csv',0)
T5borde_up=contact_tr('csv definitivos/Tor5borde up.csv',0)
