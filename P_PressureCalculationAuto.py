#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri May 24 21:44:12 2024

@author: giuliaam
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jun  4 12:13:38 2022

@author: giuliaam
"""
import jpkfile
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from scipy import interpolate
import math
import seaborn as sb
 # 
from numpy.polynomial import polynomial as poly
from scipy import interpolate as interp

#import jpkfile
#### Get current imput directory######
# Import the os modul0
import os
#skript3.groupby(['Waiting time', 'Moment'])['Norm'].mean()

cwd = os.getcwd()

def Herz(d, E, F_0):
    v = 0.5 #poisson Ratio
    R = 2.5*1e-6 #indenter radius (m)
    return  4/3 *(E * math.sqrt(R)*d**(3/2))/(1-v**2)+F_0 

# dat1 = pd.read_excel("/Users/giuliaam/Desktop/Experiments/220603/DMSOData/P2M1.xlsx")
############CHANGE THE FITTING LENGTH ACORDING TO THE CELL LINE!!!!!!
##### !1!!######4###D
T= pd.DataFrame()
##########97# Pick the curve: 
for i in range(1,30):
    t=i
    
    data = All[All["Curve"]==t]
    
    Replicate = 3
    raggioB = 3
    
    
    
    arr = []
    total = pd.DataFrame()
    
    M = "S"
    C = "DMSO-ML162"
    Location = "Nucleus"
    Cell_type = "WT"
    # All["Timepoint"] = All["Full"].str.split("-").str[0].str[1:].astype(float)[0]
    Cell_numberTot = All[All["Curve"] ==t]["Full"][i]
    Cell_number = int(Cell_numberTot.split("-")[1].split(".")[0])
    CN = All[All["Curve"] ==t]["Bin"][0]
    # Cell_number = All[All["Curve"]==t, "Cell_number"][0]
    ####################### cell: 
    Deflection = data["Deflection"].values 
    tip_sample = data["TS"].values
    
    lD = len(Deflection)
    end = int(lD/3)
    
    peak = Deflection[0:end].std()
    peak = 0.15
    # Deflection= Deflection[Deflection<0.99]
    
    # tip_sample = tip_sample[0:len(Deflection)]
    i = True
    
    # if not np.any(tip_sample[-1]-tip_sample[0] < 1):
    #        print(f"Skipping Curve {t} — no Deflection > {peak}")
    #        continue
    if not np.any(max(Deflection) > peak):
            print(f"Skipping Curve {t} — no Deflection > {peak}")
            continue
            
    
    #while r ==True: 
    while i == True:
        
            # Check the critical condition before proceeding
            
            CPx = tip_sample[Deflection > peak][0]
            CPy = Deflection[Deflection > peak][0]
           
            #contact_point = contact_points[speed] 
            d_app_sep = tip_sample - CPx
            
            F = Deflection[d_app_sep <= 0].flatten()
            d =  np.abs(d_app_sep[d_app_sep <= 0]).flatten()
            
            Setpoint = max(F)
            popt, pcov = curve_fit(Herz, d, F)
           
            #Create the fitted line
            x_line = np.linspace(0,max(d),len(F))
            y_line = Herz(x_line, popt[0],popt[1])
            #calculate RMSE
            y_actual = F
            y_predicted = y_line
            
            MSE = np.square(np.subtract(y_actual,y_predicted)).mean() 
            
            RMSE = math.sqrt(MSE)
            print("RMSE: ", RMSE)
               
            if RMSE > raggioB:
                peak = peak +0.001
               
            else:
                
                i = False
    
            print("Elastic modulus: ", popt[0],popt[1])
            print(np.sqrt(np.diag(pcov)))
               
            #Create the fitted line
            x_line = np.linspace(0,max(d),len(F))
            y_line = Herz(x_line, popt[0],popt[1])
    # 
    # CPx =50.3
    CPy =0
    
    
    Ind_press = tip_sample - CPx
    s_press = Deflection[Ind_press <= 0].flatten()
    D_press =  np.abs(Ind_press[Ind_press <= 0]).flatten()
    
    ID_press = max(D_press)
    
    D_press = 0.5
    d_stop =  tip_sample - CPx - D_press
    
    F_press = Deflection[tip_sample== d_stop]
    
    CPx_p =CPx - D_press
    if not np.any( Deflection[tip_sample< CPx_p]):
            print(f"Skipping Curve {t} — no Deflection > {peak}")
            continue   
            
    CPy_p = Deflection[tip_sample< CPx_p][0]
    
    
    fig,ax = plt.subplots(1,1)    
    ax.plot(tip_sample, Deflection, color = "g")
    plt.xlabel("tDistance (µm)")
    plt.ylabel("Force (nN)")
    ax.plot(CPx, CPy, marker='o', color='r' )
    ax.plot(CPx_p, CPy_p, marker='o', color='r' )
    # # plt.ylabel("Force (nN)")
    plt.title(CN)
    plt.grid(True)  
    plt.show()
    
    ### Area della calotta ##
    Area = 2*math.pi*2.5*0.5*1e-12
    
    p = CPy_p *1e-9/(Area)
    
    
    tf = pd.DataFrame({
        "Type": [Cell_type],
        "Treatment": [C],
        "Morphology": [M],
        "Cell number": [Cell_number],
        "Interval": [Timepoint],
        "Curve": [t],
        "pressure": [p],
        "id": f,
        "bin": CN
    }, index=[0])
    tf["Bin"] = np.arange(len(tf)) // 1   
    T = pd.concat([T, tf])
    
    # # Pressure = calculate pressure from 
    
    # # ## Make the linear fit for this part of the curve
    # # Defl_lf = Deflection[Deflection <CPy_p]
    # # Defl_lf = Defl_lf[Defl_lf >CPy]
    
    # # ts_lf = tip_sample[tip_sample >CPx_p]
    # # ts_lf = ts_lf [ts_lf<CPx]
    
    # # z = np.polyfit(ts_lf, Defl_lf, 1) 
    # # #Find the force where 
    
    
    # # d_app_sepFinal = tip_sample - CPx
    
    # # s = Deflection[d_app_sepFinal <= 0].flatten()
    # # D =  np.abs(d_app_sepFinal[d_app_sepFinal <= 0]).flatten()
    
    # # IndentationDepth = max(D)
    # # # MaxInd =0.6815806925040775
    
    # # if IndentationDepth < 0.8:
    # #     Maxind = IndentationDepth
    # # else:
    # #     Maxind = 0.8
        
    # # # Maxind = IndentationDepth    
    
    # # FL = CPx - Maxind
    
    # # DF = Deflection[tip_sample <= FL][0]
    
    # # SetPoint = s[s > DF]
    # # maxInd = s[s < DF]
    # # SP = len(maxInd)
    
    
    # # #Define array for the fit:
    # # FFinal = s[0:SP]
    # # dFinal = D[0:SP]
    
    # # FittingLength = max(dFinal)- min(dFinal)
    
    
    # # poptF, pcovF = curve_fit(Herz, dFinal, FFinal)
       
    # # #Create the fitted line
    # # x_line = np.linspace(0,max(dFinal),len(FFinal))
    # # y_line = Herz(x_line, poptF[0],poptF[1])
    # # #calculate RMSE
    # # y_actual = FFinal
    # # y_predicted = y_line
    
    # # MSE = np.square(np.subtract(y_actual,y_predicted)).mean() 
    
    # # RMSE = math.sqrt(MSE)
    # # print("RMSE: ", RMSE)            
       
    # # #plot the fit:
    # # f,ax = plt.subplots(1,1)
    # # ax.plot(dFinal,FFinal)
    # # ax.plot(x_line,y_line, label = 'Fitted line')
    
    # # #------------------------------------------------------------------------------
    # # #Find indentation depth:
    # # #------------------------------------------------------------------------------
    # # cDefl = (Deflection/k)#nanometri   
    # # #print (cDefl)
    # # Distance = min(d_app_sep)
    # # print(Distance)
    # # Cut = max(F)
       
    # # # #Extract parameters:
    # # CantileverDeflection = max(cDefl)
    # # SetpointForce = max(Deflection)
    # # # Height_cell = "NaN"#CPx- CPxG 
    # # Error = np.diag(pcovF)
    
    # # arr.append( [])
    
       
    # # Base = pd.DataFrame()
    # # Base = Base.append(arr)
    # # Base.columns =[]
    
    
    # # total = pd.concat([total, Base], axis =0)
    
    
    
