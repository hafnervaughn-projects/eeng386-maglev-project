"""Original ideal EMS time simulation; not a Linimo controller or safety model.

Run from any directory. Dependencies: numpy scipy matplotlib.
Reference force model: FTA-MD-26-7029-2002.1, section5.3.2.
All controller gains and limits are explicitly illustrative.
"""
from pathlib import Path
import csv, hashlib, json, platform
import numpy as np
import scipy
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parents[2]/'figures'/'backbone'
OUT.mkdir(parents=True,exist_ok=True)
MU0=4*np.pi*1e-7; N=304; A=.028*.616; D0=.008; G=9.81; M=625
I0=(2*D0/N)*np.sqrt(M*G/(MU0*A)); TS=np.sqrt(D0/G)
KP=2.; KD=2.; UMAX=1.5

def command(y,feedback):
    return np.clip(1+KP*(y[0]-1)+KD*y[1],0,UMAX) if feedback else 1.

def rhs(t,y,feedback):
    x,v=y; u=command(y,feedback)
    return np.array([v,1-u*u/(x*x)])

def boundary(t,y):
    return min(y[0]-.5,1.5-y[0])
boundary.terminal=True
boundary.direction=-1

def integrate(feedback,epsilon=.025,end=4.):
    sol=solve_ivp(lambda t,y:rhs(t,y,feedback),[0,end],[1+epsilon,0],
                  rtol=1e-11,atol=1e-13,dense_output=True,events=boundary,max_step=.01)
    assert sol.success,sol.message
    return sol

def rk4(feedback,y0,end,h):
    steps=round(end/h);h=end/steps;y=np.array(y0,dtype=float); hist=[y.copy()]
    for j in range(steps):
        t=j*h;k1=rhs(t,y,feedback);k2=rhs(t+h/2,y+h*k1/2,feedback)
        k3=rhs(t+h/2,y+h*k2/2,feedback);k4=rhs(t+h,y+h*k3,feedback)
        y=y+h*(k1+2*k2+2*k3+k4)/6;hist.append(y.copy())
    return np.linspace(0,end,steps+1),np.array(hist)

assert np.allclose(rhs(0,[1,0],False),[0,0])
assert rhs(0,[1.001,0],False)[1]>0
assert rhs(0,[.999,0],False)[1]<0
open_sol=integrate(False);closed_sol=integrate(True)
grid=np.linspace(0,4,1601);closed=closed_sol.sol(grid)
assert abs(closed[0,-1]-1)<.004 # illustrative response, not a train acceptance criterion
assert np.max(closed[0])<=1.025000001

# Independent fixed-step integration and refinement, not only solver tolerances.
errors=[]
for step in [.1,.05,.025]:
    tx,yy=rk4(True,[1.025,0],4,step)
    errors.append(float(np.max(np.abs(yy-closed_sol.sol(tx).T))))
assert errors[0]/errors[1]>10 and errors[1]/errors[2]>10,errors

# Compare nonlinear integration with independently solved linearized theory.
tiny=1e-5; tlin=np.linspace(0,2,501); validation={}; curves={}
for feedback in [False,True]:
    sol=integrate(feedback,tiny,2);z=(sol.sol(tlin)[0]-1)/tiny
    if feedback:
        r1=-2+np.sqrt(2);r2=-2-np.sqrt(2)
        linear=(-r2*np.exp(r1*tlin)+r1*np.exp(r2*tlin))/(r1-r2)
    else: linear=np.cosh(np.sqrt(2)*tlin)
    error=float(np.max(np.abs(z-linear))/np.max(np.abs(linear)))
    assert error<.001,error
    validation['feedback' if feedback else 'open_loop']=error
    curves[feedback]=(z,linear)

# Open-loop mechanical energy is conserved with an ideal fixed-current source.
# Dimensionless potential V=-x-1/x; x''=-dV/dx.
to=np.linspace(0,open_sol.t[-1],601);yo=open_sol.sol(to)
energy=.5*yo[1]**2-yo[0]-1/yo[0]
energy_drift=float(np.max(np.abs(energy-energy[0])))
assert energy_drift<1e-8,energy_drift

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'axes.spines.top':False,
 'axes.spines.right':False,'text.color':'#152A38','axes.labelcolor':'#152A38'})
fig,ax=plt.subplots(1,2,figsize=(12,4.8),layout='constrained')
ax[0].plot(to*TS*1000,yo[0]*D0*1000,color='#F07832',lw=2.5,label='Fixed current (no feedback)')
ax[0].plot(grid*TS*1000,closed[0]*D0*1000,color='#087F8C',lw=2.5,label='Illustrative ideal-current feedback')
ax[0].axhline(8,ls='--',color='#778A94',label='Reference gap')
ax[0].set(xlabel='Time (ms; mapped to 8 mm reference)',ylabel='Each air gap (mm)',ylim=(7.9,12.2))
ax[0].legend(fontsize=10,loc='upper left')
u=np.array([command(y,True) for y in closed.T])
ax[1].plot(grid*TS*1000,u,color='#087F8C',lw=2.5)
ax[1].axhline(1,ls='--',color='#778A94')
ax[1].set(xlabel='Time (ms; mapped to 8 mm reference)',ylabel='Commanded current / reference current')
for a in ax:a.grid(axis='y',color='#E1E7EA')
fig.suptitle('Original ideal EMS simulation: equilibrium versus stability',fontweight='bold')
fig.savefig(OUT/'ideal_feedback_response.png',dpi=180);plt.close(fig)

fig,ax=plt.subplots(1,2,figsize=(12,4.5),layout='constrained')
for a,fb in zip(ax,[False,True]):
    z,linear=curves[fb];a.plot(tlin,z,color='#087F8C',lw=3,label='Nonlinear numerical model')
    a.plot(tlin,linear,'--',color='#F07832',lw=2,label='Analytical linearization')
    a.set(xlabel='Dimensionless time τ',ylabel='Gap perturbation / initial perturbation',title='Feedback' if fb else 'Fixed current')
    a.legend(fontsize=10);a.grid(axis='y',color='#E1E7EA')
fig.suptitle('Theory comparison for a small initial perturbation (ε = 10⁻⁵)',fontweight='bold')
fig.savefig(OUT/'linear_theory_comparison.png',dpi=180);plt.close(fig)

with (OUT/'time_response.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['tau','reference_time_ms','feedback_gap_mm','feedback_current_ratio','open_loop_gap_mm'])
    for t,x,uu in zip(grid,closed[0],u):
        ox=float(open_sol.sol(t)[0]*D0*1000) if t<=open_sol.t[-1] else ''
        w.writerow([t,t*TS*1000,x*D0*1000,uu,ox])
cfg={'reference':{'gap_m':D0,'mass_equivalent_kg':M,'turns_linked_interpretation':N,'pole_area_m2':A,'current_A':I0},
     'illustrative_controller':{'dimensionless_kp':KP,'dimensionless_kd':KD,'current_ratio_limits':[0,UMAX]},
     'initial_condition':{'gap_ratio':1.025,'velocity':0},'domain_stop_gap_ratio':[.5,1.5],
     'claim_boundary':'Ideal instantaneous current actuator; no coil resistance, delay, vehicle coupling or production controller data.'}
(OUT/'simulation_config.json').write_text(json.dumps(cfg,indent=2))
receipt={'checks_passed':True,'rk4_max_state_errors':errors,'rk4_refinement_ratios':[errors[0]/errors[1],errors[1]/errors[2]],
 'linearization_relative_errors':validation,'open_loop_energy_absolute_drift':energy_drift,
 'open_loop_domain_stop_reference_ms':float(open_sol.t[-1]*TS*1000),
 'final_feedback_gap_mm':float(closed[0,-1]*D0*1000),'feedback_current_ratio_minmax':[float(u.min()),float(u.max())],
 'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__,
 'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(OUT/'validation.json').write_text(json.dumps(receipt,indent=2))
print(json.dumps(receipt,indent=2))
