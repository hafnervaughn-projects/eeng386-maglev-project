"""Reproducible ideal HSST reference analysis; not production Linimo measurements."""
from pathlib import Path
import json, csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parents[2]/'figures'/'presentation-review'
OUT.mkdir(parents=True,exist_ok=True)
mu0=4*np.pi*1e-7; N=304; A=.028*.616; d0=.008; g=9.81; m=625
F0=m*g; B0=np.sqrt(mu0*F0/A); I0=2*d0*B0/(mu0*N)
d=np.linspace(.006,.010,201)
force=lambda x,i:mu0*N*N*A*i*i/(4*x*x)
assert np.isclose(force(d0,I0), F0)
assert np.isclose(force(2*d0,I0),F0/4)
assert np.isclose(force(d0,2*I0),4*F0)
assert np.isclose(B0*B0*A/mu0,F0)
assert np.isclose((I0**2/2)*(mu0*N*N*A/(2*d0*d0)),F0)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':15,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#152A38','text.color':'#152A38','xtick.color':'#455968','ytick.color':'#455968'})
fig,axs=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
axs[0].plot(d*1000,force(d,I0)/F0,color='#087F8C',lw=3)
axs[0].axhline(1,color='#A2AFB6',ls='--')
axs[0].set(xlabel='Each air gap d (mm)',ylabel='Lift / rated reference lift',xticks=[6,7,8,9,10],yticks=[.5,1,1.5,2],ylim=(.4,2))
for mm,offset in [(6,(8,8)),(8,(8,8)),(10,(-65,12))]:
 y=(8/mm)**2; axs[0].plot(mm,y,'o',color='#F07832',ms=7)
 axs[0].annotate(f'{y:.2f}×',(mm,y),xytext=offset,textcoords='offset points',fontsize=14)
axs[0].set_title('Fixed current: 27.99 A',loc='left',fontweight='bold',pad=18)
axs[1].plot(d*1000,I0*d/d0,color='#087F8C',lw=3)
axs[1].set(xlabel='Each air gap d (mm)',ylabel='Equilibrium current (A)',xticks=[6,7,8,9,10],ylim=(19,38))
axs[1].set_title('Fixed reference load: 6.13 kN',loc='left',fontweight='bold',pad=18)
for mm in [6,8,10]:
 val=I0*mm/8;axs[1].plot(mm,val,'o',color='#F07832',ms=7)
 axs[1].annotate(f'{val:.1f} A',(mm,val),xytext=(-50,12) if mm==10 else (8,-18),textcoords='offset points',fontsize=14)
for ax in axs: ax.grid(axis='y',color='#E1E7EA');ax.set_xlim(5.8,10.2)
fig.savefig(OUT/'gap_sensitivity.png',dpi=180,facecolor='white');plt.close(fig)
rows=[]
for mm in [6,7,8,9,10]:
 for factor in [.8,1,1.2]:
  current=I0*(mm/8)*np.sqrt(factor)
  rows.append([mm,factor,current,(current/I0)**2])
with (OUT/'load_gap_sensitivity.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['gap_mm','rated_load_fraction','ideal_equilibrium_current_A','coil_loss_ratio_fixed_R']);w.writerows(rows)
results={'A_per_pole_m2':A,'F_ref_N':F0,'B_ref_T':B0,'I_ref_A':I0,'pressure_Pa':F0/(2*A),'dF_dd_N_per_m_at_fixed_I':-2*F0/d0,'ideal_open_loop_growth_rate_per_s':np.sqrt(2*g/d0),'checks':'equilibrium, pressure, coenergy and square-law scaling passed','boundary':'ideal historical HSST-100 reference; no measured Linimo current or validated controller'}
(OUT/'calculation_checks.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
