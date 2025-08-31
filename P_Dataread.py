#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Apr  1 15:02:51 2025

@author: giuliaam
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Dec  1 12:28:23 2024

@author: giuliaam
"""

import jpkfile
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from scipy import interpolate
import math
# import seaborn as sb
 
         
import glob
 
from numpy.polynomial import polynomial as poly
from scipy import interpolate as interp


import os

#cwd = os.getcwd()

def Herz(d, E, F_0):
    v = 0.5 #poisson Ratio
    R = 2.5*1e-6 #indenter radius (m)
    return  4/3 *(E * math.sqrt(R)*d**(3/2))/(1-v**2)+F_0 

directory = os.chdir("/Users/giuliaam/Desktop/Experiments/250509_NINJKO_ML162_02") # change directlry
#print("Current working directory: {0}".format(cwd))

# jpk.get_info('segments')

k = 0.056


All = pd.DataFrame()

### Upload of all files in the folder:
txtfiles = []
for file in glob.glob("*.jpk-force"):
    txtfiles.append(file)

lista = pd.DataFrame(txtfiles)    
lista.columns = ['Full']
lista["Timepoint"] = lista["Full"].str.split("-").str[0].str[1:].astype(float)
lista["CN"] = lista["Full"].str.split("-").str[1].str.split(".").str[0].astype(int)


# lista["Bin"] = np.arange(len(lista)) // 1
last = lista[lista["Timepoint"]==6.5]
Timepoint = 6.5
last = last.sort_values("CN")
last["Bin"] = np.arange(len(last)) // 1
##MetaData
# Condition = ""
# Day = "Nucleus"
# Line = "HLT"


for i in range(1,len(last)):
    
    d = last[last["Bin"] == i]
    f = d["Full"].tolist()[0]
    # print(f) 
    jpk = jpkfile.JPKFile(f)         
    #         #b = baseline.segments[segments[segment][1]]
    b = jpk.segments[0]   
    
    Deflection = pd.DataFrame()
    Height= pd.DataFrame()
    TS = pd.DataFrame()
    
    
    app_data, app_units = b.get_array(['height', 'vDeflection']) #approach 
    
    VDeflection_app = app_data['vDeflection']*1e9
    height_app = app_data['height']
    
    
    VDeflection_app = pd.DataFrame(app_data['vDeflection'])
    
    height_app = pd.DataFrame(app_data['height'])
      
    
    Deflection = pd.concat([Deflection, VDeflection_app], axis =1)
    Deflection["Average Deflection"] = Deflection.mean(axis = 1)
    
    Height = pd.concat([Height, height_app], axis =1)
    Height["Average Height"] = Height.mean(axis = 1) 
    
      
    Dt =[Deflection["Average Deflection"], Height["Average Height"]] 
    

    
    ### Tip_sample separation   
    Dt= pd.concat(Dt, axis=1)
    Dt["Tip_sample"] = ( Dt["Average Height"]-Dt['Average Deflection']/k )*1e6
    
    ### Baseline Correction
    tip_sample = Dt["Tip_sample"].values
    Deflection = Dt["Average Deflection"].values  
    Deflection = Deflection[1000:]
    tip_sample = tip_sample[1000:]
    

    lD = len(tip_sample)
    end = int(lD/1.5)
    x = tip_sample[0:end]
    y = Deflection[0:end]
    z = np.polyfit(x, y, 1) 
    Deflection = Deflection- (tip_sample*z[0] +z[1])
    
    
    ##Deflection in nN:
    Deflection = Deflection*1e9  
    
    
    fig, ax = plt.subplots(1,1,dpi= 300)
   
    ax.plot(tip_sample, Deflection, color = "g")
    plt.xlabel("tip-sample separation (µm)")
    plt.ylabel("Force (nN)")
    plt.title(f)
    plt.grid(True)   
    plt.show()
    
    
    B = pd.DataFrame()
    B["Deflection"] = Deflection
    B["TS"] = tip_sample 
    B["Curve"] = i
    B["Full"] = f
    B["Bin"] = d["Bin"].iloc[-1]
    
   
    All = pd.concat([All,B], axis = 0)






