from scipy.stats import norm as N, binom as B
from scipy.optimize import brentq
import numpy as np
def close(a,b,t=5e-4): assert abs(a-b)<t,(a,b)
# Q1
M=N(180,12); close(M.cdf(204)-M.cdf(168),0.819,6e-4); close(M.ppf(0.9),195.4,0.06); close(500*M.cdf(168),79.3,0.06)
# Q2 (no calc, uses P(Z<1)=0.84 approx 0.8413)
sd=(82-70)/1; assert sd==12
close(N(70,12).cdf(58),0.1587,1e-4); assert abs((0.84-0.16)-0.68)<1e-9
assert abs(0.5/0.84-25/42)<1e-12
# Q3
z1=N.ppf(0.0228); z2=N.ppf(1-0.159); close(z1,-1.999,2e-3); close(z2,0.999,1e-3)
s=4.5/(z2-z1); mu=47-z1*s; close(s,1.50,2e-3); close(mu,50.0,2e-3)
# Q4
X=N(500,3); p=X.cdf(496); close(p,0.0912,1e-4); close(1-B.cdf(1,12,p),0.300,5e-4)
close((X.cdf(506)-X.cdf(503))/(X.cdf(506)-X.cdf(496)),0.153,5e-4); close(X.cdf(506)-X.cdf(496),0.886,5e-4)
# Q5
pa=N(400,5).cdf(392); pb=N(398,4).cdf(392); close(pa,0.0548,1e-4); close(pb,0.0668,1e-4)
tot=.6*pa+.4*pb; close(tot,0.0596,1e-4); close(.6*pa/tot,0.552,5e-4)
pa2=(0.05-.4*pb)/.6; close(pa2,0.0388,1e-4); sg=8/-N.ppf(pa2); close(sg,4.53,5e-3)
# Q6
T=N(45,6); p=T.sf(50); close(p,0.202,5e-4); k=6*N.ppf(.95); close(k,9.87,5e-3)
close(1-B.cdf(2,20,p),0.801,5e-4); close(B.pmf(3,20,p)/(1-B.pmf(0,20,p)),0.205,5e-4)
close(50-6*N.ppf(.95),40.1,0.05)
print("all verified")
close(B.pmf(3,20,p),0.2023,5e-5); close(B.pmf(0,20,p),0.0109,5e-5); close(0.2023/(1-0.0109),0.2045,5e-4)
