# from matplotlib import pyplot as plt
# import numpy as np
# from scipy.interpolate import interp1d

#!/usr/bin/env python3
import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import scipy
import math
import matplotlib.ticker as ticker
from matplotlib.ticker import MultipleLocator, MaxNLocator, AutoMinorLocator
import scipy.ndimage as spndimg
import sys
from scipy.interpolate import interp1d
import matplotlib.colors as colors
from pylab import *
plt.rcParams["text.usetex"] =True
plt.rcParams["font.family"] = "Helvetica"
mpl.rcParams['text.latex.preamble'] = r'\usepackage{tgheros}\usepackage{amsmath}\usepackage{sansmath}\sansmath\usepackage{siunitx}\sisetup{detect-all}'

# tmp2 = "MCP_constrain_MD_check_SIBYLL.pdf"

tmp2 = "constraint.pdf"

# tmp2 = "MCP_constrain_existed.pdf"

# tmp2 = "MCP_constrain_SuperK_check.pdf"

# RMA = np.loadtxt("R_data.txt")

# xA = RMA[:,0]

# yA = RMA[:,1]

# f1 = interp1d(xA,yA,kind='linear')

# dataz6 = np.loadtxt("constraint_sk_123_meson_data_2104.dat")

data1 = np.loadtxt("constraint_lmu_no_daynight.dat")

data2 = np.loadtxt("constraint_lmu_with_daynight.dat")

data3 = np.loadtxt("constraint_lmu-ltau_no_daynight.dat")

data4 = np.loadtxt("constraint_lmu-ltau_with_daynight.dat")

data5 = np.loadtxt("ωzlimit_JPARC_μ.dat")

data6 = np.loadtxt("ωzlimit_JPARC_μ-τ.dat")

# dataa = np.loadtxt("Heckel_2008.dat")

# dataa1 = np.loadtxt("Earth.dat")

# dataa2 = np.loadtxt("combined_bounds.dat")

# datac1 = np.loadtxt("constraint_DayaBay_ee.dat")

# datac1m = np.loadtxt("constraint_DayaBay_ee_m.dat")

# datac2 = np.loadtxt("constraint_KamLAND_ee.dat")

# datac2m = np.loadtxt("constraint_KamLAND_ee_m.dat")

# datac3 = np.loadtxt("constraint_solar_ee.dat")

# datac3m = np.loadtxt("constraint_solar_ee_m.dat")

# upperlim=datac1[-1,0]

# print(upperlim)

# dayabay1=np.log10(datac1[-1,1])

# kamland1=np.log10(datac2[-1,1])

# print(dayabay1)

fig, ax = plt.subplots(figsize=(10,8))

# plt.fill_between(10**dataa[:,0],10**dataa[:,1]/4,1, facecolor= 'lightgray')

# plt.fill_between(10**dataa1[:,0],10**dataa1[:,1]/4,1, facecolor= 'lightgray')

# plt.plot(10**dataa[:,0],10**dataa[:,1]/4,color='gray')

# plt.plot(10**dataa1[:,0],10**dataa1[:,1]/4,color='gray')

# plt.plot(10**dataa2[:,0],10**dataa2[:,1],linewidth=2,color='lightgray',linestyle='dotted')

# x1 = 0.267*np.ones(1000)

# y1 = np.linspace(0,1,1000)

# plt.plot(x1,y1,linewidth=2.5,color='gray',linestyle='dotted')

# x2 = 0.423*np.ones(1000)

# y2 = np.linspace(0,1,1000)

# plt.plot(x2,y2,linewidth=2.5,color='gray',linestyle='dashed')

# plt.plot(0,0,linewidth=2.5,color='k',label=r'sign $= +$')

# plt.plot(0,0,linewidth=2.5,color='k',linestyle='dashed',label=r'sign $= -$')

plt.plot(data1[:,0],1.31607*data1[:,1],linewidth=2.5,color='r',linestyle='dashed',label=r'$L^{\rm AV}_\mu$ No daily modulation')

plt.plot(data2[:,0],1.73205*5.41295*data2[:,1],linewidth=2.5,color='r',label=r'$L^{\rm AV}_\mu$ With daily modulation')

plt.plot(data5[:,0], data5[:,1],linewidth=2.5,color='r',linestyle='dotted',label=r'$L^{\rm AV}_\mu$ J-PARC')

plt.plot(data3[:,0],1.31607*data3[:,1],linewidth=2.5,color='b',linestyle='dashed',label=r'$L^{\rm AV}_\mu - L^{\rm AV}_\tau$ No daily modulation')

plt.plot(data4[:,0],1.73205*5.41295*data4[:,1],linewidth=2.5,color='b',label=r'$L^{\rm AV}_\mu - L^{\rm AV}_\tau$ With daily modulation')

plt.plot(data6[:,0],data6[:,1],linewidth=2.5,color='b',linestyle='dotted',label=r'$L^{\rm AV}_\mu - L^{\rm AV}_\tau$ J-PARC')

# plt.plot(10**datac2[:,0],datac2[:,1],linewidth=2.5,color='r',linestyle='dashed')

# plt.plot(10**datac2m[:,0],datac2m[:,1],linewidth=2.5,color='r',label=r'KamLAND')

# plt.plot(10**datac3[:,0],datac3[:,1],linewidth=2.5,color='k',linestyle='dashed')

# plt.plot(10**datac3m[:,0],datac3m[:,1],linewidth=2.5,color='k',label=r'Solar $\nu$')

# y2 = 10**np.linspace(kamland1,-35,1000)

# plt.plot(x1,y2,linewidth=2.5,color='r')

# plt.plot(dataa2[:,0],np.square(dataa2[:,1]),color='r',linewidth=2.5)

# plt.plot(dataa11[:,0],np.square(dataa11[:,1]),color='r',linewidth=2.5,linestyle='dotted')

# plt.plot(dataa22[:,0],3*np.square(dataa22[:,1]),color='r',linewidth=2.5,linestyle='dashed')

# plt.plot(dataa2[:,0],np.square(dataa2[:,1])/3.16,color='g',linewidth=2.5,linestyle='dashed')

# plt.plot(data[:,0],data[:,1],color='r',linewidth=2.5,linestyle='dashed',label="example")

# plt.plot(datab1[:,0],np.square(datab1[:,1]),linewidth=2.5,color='blue')

# plt.plot(datac1[:,0],np.square(datac1[:,1]),color='blue',linewidth=2.5,linestyle='dashed')

# plt.plot(dataz6[:,0],np.square(dataz6[:,4])/np.sqrt(2),color='green',linestyle='dotted',label=r"rescaled by $\sqrt{2}$")

# plt.plot(dataz6[:,0],np.square(dataz6[:,4])/2,color='green',linestyle='dashdot',label="rescaled by 2")

# xx = 0.45*np.ones(1000)

# yy = np.linspace(0.000001,500,1000)

# xxx =np.linspace(0.1,0.45,1000)

# plt.fill_between(dataa[:,0],dataa[:,1],1, facecolor= 'lightblue', alpha=0.7)

# plt.fill_between(dataz[:,0],dataz[:,1],1, facecolor= 'gray', alpha=0.7)

# plt.text(1,0.00015,"millicharge constraint",rotation=90,fontsize=25)

# plt.fill_between(dataf[:,0],dataf[:,1],1, facecolor= 'lightgray', alpha=0.7)

# plt.fill_between(datae[:,0],np.square(datae[:,1]),1, facecolor= 'red', alpha=0.5)

# plt.fill_between(datad[:,0],np.square(datad[:,1]),1, facecolor= 'skyblue', alpha=0.7)

# plt.fill_between(datac[:,0],np.square(datac[:,1]),1, facecolor= 'gray', alpha=0.7)

# plt.text(0.15,4.5*10**-5,"ArgoNeuT",fontsize=25,rotation=10,color='blue')

# plt.text(0.3,0.3,r"$E_{\nu} = 0.267$ MeV",fontsize=23,color='gray',rotation=90)

# plt.text(0.5,0.3,r"$E_{\nu} = 0.423$ MeV",fontsize=23,color='gray',rotation=90)

# plt.text(0.87,0.0001,"demonstrator",fontsize=25,color='r')

# plt.text(0.3,0.04,"Colliders",fontsize=25,color='dimgray')

# plt.text(0.11,3*10**-6,"Dashed: MCP from MD, Result from 2104.13924",fontsize=25,color='k')

# plt.text(0.11,2*10**-6,"Solid: MCP from PB and MD, RF's result",fontsize=25,color='k')

# plt.text(0.082,6.5*10**-7,"SLAC mQ",fontsize=20,rotation=90,color='k', alpha=0.6)

# plt.text(0.06,4*10**-6,"LSND",fontsize=22,rotation=82,color='darkorange')

# plt.text(0.028,4*10**-8,"LSND",fontsize=20,color='k', alpha=0.6)

# plt.text(0.042,2.1*10**-7,"LSND",fontsize=20,color='k',rotation=69, alpha=0.6)

# plt.text(0.041,1.7*10**-7,"LSND",fontsize=20,color='k',rotation=69, alpha=0.6)

# plt.text(0.15,7.5*10**-5,"MiniBooNE",fontsize=20,rotation=65,color='k', alpha=0.6)

# plt.text(0.027,2*10**-7,"SLAC mQ",fontsize=20,rotation=72,color='k', alpha=0.6)

# plt.text(0.03,1.5*10**-7,"+attenuation",fontsize=20,rotation=72,color='k', alpha=0.6)

# plt.text(0.175,3*10**-5,"ArgoNeuT",fontsize=20,rotation=40,color='k', alpha=0.6)

# plt.text(0.87,2.5*10**-4,"MilliQan",fontsize=20,color='k',rotation=10, alpha=0.6)

# plt.text(0.87,2.5*10**-4,"MilliQan",fontsize=20,color='k',rotation=10, alpha=0.6)

# handles, labels = ax.get_legend_handles_labels()

# print(handles)
# print(labels)

# legend1 = plt.legend(handles[0:2], labels[0:2],frameon=True, loc='upper left', fontsize=21,framealpha=0.5)
# legend2 = plt.legend(handles[2:], labels[2:],frameon=True, loc='lower right', fontsize=21,framealpha=0.5)

# # 添加第一个图例到图形中
# ax.add_artist(legend1)

# # 添加第二个图例到图形中
# ax.add_artist(legend2)

plt.legend(frameon=False,loc='upper left', fontsize=20)
# plt.title(r"$\rm{Constraint}\ \rm{for}\ \rm{MCP}$",fontsize=25)
ax.set_xlabel(r"$m_{A'} \left[\rm{eV}\right]$",fontsize=32)
ax.set_ylabel(r"$g'_{\mu}$",fontsize=32)

# ax.xaxis.set_ticks_position('default')
# ax.yaxis.set_ticks_position('default')


# plt.tick_params(which='both', width=1)
# plt.tick_params(which='major', length=8)
# plt.tick_params(which='minor', length=4, color='k')
# ax.xaxis.set_ticks_position('default')
# ax.yaxis.set_ticks_position('default')
# ax.get_yaxis().set_tick_params(which='both', direction='in', labelsize=28)
# ax.get_xaxis().set_tick_params(which='both', direction='in', labelsize=28)



# plt.tick_params(labelsize=17)
# plt.tick_params(which='both', width=1, direction='in')
# plt.tick_params(which='major', length=8)
# plt.tick_params(which='minor', length=4, color='k')

# ax.xaxis.set_ticks_position('default')
# ax.yaxis.set_ticks_position('default')

# ticker setting

# ax.xaxis.set_ticks_position('default')
# ax.yaxis.set_ticks_position('default')
# ax.get_yaxis().set_tick_params(which='both', direction='in', labelsize=28)
# ax.get_xaxis().set_tick_params(which='both', direction='in', labelsize=28)


# plt.xlim([10**-2,4*10**-1])
# plt.xlim([10**-1,5*10**-1])
ax.set_xlim([10**-20,10**-16])
ax.set_ylim([10**-18,10**-15])
ax.set_yscale("log")
ax.set_xscale("log")

plt.tick_params(labelsize=28)
plt.tick_params(which='both', width=1, direction='in')
plt.tick_params(which='major', length=8)
plt.tick_params(which='minor', length=4, color='k')
# ax.xaxis.set_ticks_position('default')
# ax.yaxis.set_ticks_position('default')
# ax.xaxis.set_minor_locator(ticker.LogLocator(base=10, numticks=10))
# ax.yaxis.set_minor_locator(ticker.LogLocator(base=10, numticks=10))
ax.get_yaxis().set_tick_params(which='major',direction='in',labelsize=28, pad=+10)
ax.get_xaxis().set_tick_params(which='major',direction='in',labelsize=28, pad=+10)
ax.get_yaxis().set_tick_params(which='minor',direction='in',labelsize=0, pad=+10)
ax.get_xaxis().set_tick_params(which='minor',direction='in',labelsize=0, pad=+10)


# plt.xticks([0.1,0.2,0.3,0.4,0.5,0.6],(r'$10^{-1}$','',r'$3 \times 10^{-1}$','','',r'$6 \times 10^{-1}$'),fontsize=28)

plt.tight_layout()
plt.savefig(tmp2,bbox_inches='tight')

plt.show()



#fe = interp1d(massrange,preBRee,kind='linear')

#fm = interp1d(massrange,preBRmm,kind='linear')

#ft = interp1d(massrange,preBRtt,kind='linear')




# preBRh = 
