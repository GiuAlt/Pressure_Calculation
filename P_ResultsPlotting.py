#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon May 27 15:22:49 2024

@author: giuliaam
"""

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 11 11:07:24 2022

@author: giuliaam
"""


import pandas as pd
import numpy as np
import seaborn as sb
pal =sb.color_palette("Paired")
from scipy import stats
from scipy.stats import mannwhitneyu
from scipy.stats import kruskal 
from scipy.stats import wilcoxon, normaltest



# D= pd.DataFrame()
# D = pd.concat([D,T])
# D = D[D["Interval"]!=4.5]
# T = T[T["Cell number"]!=111]
# C = C[C["E"]>0]



# T = pd.read_excel("/Users/giuliaam/Desktop/Experiments/DataProject1/300s/Results.xlsx")

pal = "tab10"
# T['Interval'] = T['Interval'].replace([0.1],'-10')
# T['Interval'] = T['Interval'].replace([0],'-5')

# # T['Interval'] = T['Interval'].replace([0],'-5')
# # T["Fad"] = T["Fad"].astype(float)
Dat = D#[T["Norm"]<2]

f,ax = plt.subplots(1,1)    
sb.swarmplot(x ="Interval", y = "pressure", size = 5,dodge=False,  data=Dat,palette =(pal))
sb.boxplot(x ="Interval", y = "pressure",color = "gray",dodge=False, data=Dat,palette =(pal),boxprops=dict(alpha=.2))

handles, labels = ax.get_legend_handles_labels()
plt.legend( bbox_to_anchor=(1, 0.8), ncol=1, )
# plot.legend(handles[:4], labels[:4],ncol=4,title = "",loc='upper right',frameon=False)


D.to_excel('/Users/giuliaam/Desktop/Experiments/250509_NINJKO_ML162_02/ML162_ninjKO_02.xlsx',sheet_name='Sheet1')


# # # # # Dt = Dat
# x = T[T["Interval"]==0]["E"]
# y = T[T["Interval"]==1]["E"]
# # # U1, p1 = mannwhitneyu(x, y, method="exact")
# statistic, p_value2 = wilcoxon(x, y)
# print(p_value2)




