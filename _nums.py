import math
print("--- aero ---")
rho=1.225
V=60
S=18
CL=0.5
q=0.5*rho*V**2
L=q*S*CL
print("q", q, "L", L)
b=12
AR=b**2/S
e=0.8
CDi=CL**2/(math.pi*e*AR)
Di=q*S*CDi
print("AR", AR, "CDi", CDi, "Di", Di)
a=340
print("M", V/a)
mu=1.81e-5
c=1.5
Rec=rho*V*c/mu
print("Rec", Rec)
Rex=5e5
print("cf", 0.664/math.sqrt(Rex))
print("mach angle deg", math.degrees(math.asin(1/1.5)))

print("--- stall overview ---")
W=15000
CLmax=1.4
Vs=math.sqrt(2*W/(rho*S*CLmax))
print("Vs", Vs)
print("Isp", 20000/(8*9.81))

print("--- performance ---")
CD=0.032
D=q*S*CD
print("D", D, "Preq", D*V)
W=15000
ROC=(110000-D*V)/W
print("ROC", ROC)
print("100ft/min m/s", 100*0.3048/60)
print("endurance ratio", math.sqrt(15000/12000))
print("wingload scale", math.sqrt(15000/(rho*S)))
m=15000/9.81
print("a", 200/m, "m", m)
print("eta", 2/(1+180/60))

print("--- stability ---")
print("Kn", (1.20-1.05)/1.50)
print("n", 1/math.cos(math.radians(30)))
psidot=9.81/60*math.tan(math.radians(30))
print("psidot", psidot, "deg/s", math.degrees(psidot))
print("Cla per deg", 2*math.pi/180)
I1,I2,I3=2500,4000,6000
w1dot,w2,w3=0.1,0.2,0.05
M1=I1*w1dot-(I2-I3)*w2*w3
print("M1", M1)

print("--- flight ---")
rho=1.2
V=50
S=16
CL=0.5
q=0.5*rho*V*V
L=q*S*CL
print("q", q, "L", L)
W=12000
CLmax=1.4
print("Vs", math.sqrt(2*W/(rho*S*CLmax)))
print("ln1.25", math.log(1.25))
c=1.6e-4
LD=15
R=(220/c)*LD*math.log(1.25)
print("R m", R, "km", R/1000)
print("gamma deg", math.degrees(math.atan(1/15)))
print("ROC", (80000-50000)/12000)
b=10
AR=b*b/S
e=0.75
CDi=0.25/(math.pi*e*AR)
print("AR", AR, "CDi", CDi, "Di", q*S*CDi)
print("TR", q*S*0.04)
print("scale", math.sqrt(W/(rho*S)))

print("--- propulsion ---")
print("Isp", 50000/(20*9.81))
print("dv", 2500*math.log(1500/600))
R=8.314462618
print("Vgas", 1*R*3000/2e6)
print("eta", 2/(1+750/250))

print("--- turbofan ---")
m9,V9,m19,V19,mc,mb,V0=20.4,400,100,320,20,100,250
FN=m9*V9+m19*V19-(mc+mb)*V0
print("FN", FN, "Fs", FN/120, "TSFC", 0.40/FN)
print("shaft MW", 20*350)

print("--- biomaterials ---")
print("Ec GPa", (70*0.45+3*0.55))
print("rho", 2500*0.45+1150*0.55)
print("C", 5e-6/8e3)

print("--- biomech shear ---")
mu,Q,r=0.0035,2e-6,0.0015
tau=4*mu*Q/(math.pi*r**3)
print("tau", tau)
print("dP sphere", 2*0.05/50e-6)
print("allom", 2**0.75)
print("dR/R", 2.1*800e-6, "dR", 2.1*800e-6*350)

print("--- poiseuille overview ---")
r,L,mu,dp=0.002,0.05,0.0035,200
Q=math.pi*r**4*dp/(8*mu*L)
print("Q", Q)

print("--- instruments ---")
print("LSB uV", 3.3/65536*1e6)
print("T", 60/72)
print("dR", 2.0*1000e-6*350)
print("Z", 0.005/5e-6)

print("--- physio ---")
print("V2", 5e-4*0.2/2e-4)
rho,V,D,mu=1050,0.2,0.016,0.0035
Re=rho*V*D/mu
print("Re", Re, "f", 64/Re)
r,L,mu,dp=0.005,0.1,0.0035,200
Q=math.pi*r**4*dp/(8*mu*L)
Rpois=8*mu*L/(math.pi*r**4)
tau=4*mu*Q/(math.pi*r**3)
print("Q", Q, "L/min", Q*60000, "R", dp/Q, "Rpois", Rpois, "tau", tau)
print("CO L/min", (250e-6/60)/0.05*60000)
print("EF", (140-60)/140)
R=2e-6
V=1e-5
mu=0.0015
print("Re stokes", 1050*V*(2*R)/mu)
print("Fd", 6*math.pi*mu*R*V)

print("--- civil ---")
print("F", 1000*9.81*3*5)
print("sigma MPa", 800e3/0.012/1e6)
E=25e9
I=0.004
P=20000
L=8
delta=P*L**3/(48*E*I)
print("delta", delta)
print("sig bend MPa", 40000*0.25/0.004/1e6)
phi=math.radians(35)
Ka=(1-math.sin(phi))/(1+math.sin(phi))
print("Ka", Ka, "sin", math.sin(phi))
print("tau kPa", 5+50*math.tan(math.radians(30)))
E=200e9
I=5e-6
L=4
Pcr=math.pi**2*E*I/(L**2)
print("Pcr", Pcr)

print("--- manning ---")
b,y=4,1
A=b*y
Pwet=b+2*y
Rh=A/Pwet
n=0.015
S0=0.001
V=(1/n)*Rh**(2/3)*S0**0.5
print("Rh", Rh, "V", V, "Q", V*A)
print("Fr", V/math.sqrt(9.81*y))
print("Dh", 4*A/Pwet)
C=Rh**(1/6)/n
print("C", C, "Vchezy", C*math.sqrt(Rh*S0))
Cd=0.62
b=1
H=0.4
Q=Cd*(2/3)*b*math.sqrt(2*9.81)*H**1.5
print("Qweir", Q)
mu=1e-3
Dh=4*A/Pwet
# reuse channel V
print("Re ch", 1000*V*Dh/mu)

print("--- statics deflection ---")
P=12000
L=6
E=200e9
I=4e-5
delta=P*L**3/(48*E*I)
print("delta simple", delta)
print("sig", 18000*0.08/I/1e6)
print("S", I/0.08)
P=5000
L=2
print("cant", P*L**3/(3*E*I))
print("Fdiag", 10000/math.sin(math.radians(45)))
print("Ipar", 0.4+25*0.6**2)
print("U", 500*9.81*3)
print("ycp", 2/3*3)

print("--- strength ---")
P=40000
A=2e-4
L=2
E=200e9
sig=P/A
delta=P*L/(A*E)
print("sig MPa", sig/1e6, "delta", delta, "eps", delta/L)
M=18000
I=8e-6
c=0.05
print("S", I/c, "sigb", M*c/I/1e6)
V=6000
As=2e-3
print("tauavg", V/As/1e6)
T=500
r=0.02
J=math.pi*r**4/2
print("J", J, "taut", T*r/J/1e6)
s1=200e6
sv=math.sqrt(((s1-0)**2+(0-0)**2+(0-s1)**2)/2)
print("sv", sv/1e6)
print("n", 250/200)
tmax=math.sqrt(((80-20)/2)**2+30**2)
print("tmax", tmax)
print("thermal strain", 12e-6*50)
print("thermal stress MPa", 200e9*12e-6*50/1e6)
I=2e-6
L=3
K=1
print("Pcr", math.pi**2*E*I/(K*L)**2)
print("cant vs", (5000*2**3)/(3*E*4e-5))
