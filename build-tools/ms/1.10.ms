### RV numbers-and-algebra 139
(a)
$\dfrac{\mathrm dy}{\mathrm dx}=(2x+x^2)\mathrm e^x$ || A1
[1 mark]
(b)
$n=2$: $\dfrac{\mathrm d^2y}{\mathrm dx^2}=(2+2x)\mathrm e^x+(2x+x^2)\mathrm e^x=(2+4x+x^2)\mathrm e^x$ || M1
RHS $=(2(1)+4x+x^2)\mathrm e^x$, so true for $n=2$ || A1
assume true for $n=k$: $\dfrac{\mathrm d^k}{\mathrm dx^k}(x^2\mathrm e^x)=(k(k-1)+2kx+x^2)\mathrm e^x$ || M1
$\dfrac{\mathrm d^{k+1}}{\mathrm dx^{k+1}}(x^2\mathrm e^x)=(2k+2x)\mathrm e^x+(k(k-1)+2kx+x^2)\mathrm e^x$ || M1A1
$=\left(k^2+k+2(k+1)x+x^2\right)\mathrm e^x=\left((k+1)k+2(k+1)x+x^2\right)\mathrm e^x$ || A1
true for $n=2$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge2$ by induction || R1
[7 marks]
Total [8 marks]

### RV numbers-and-algebra 147
(a)
$f'(x)=\mathrm e^{-2x}-2(x+1)\mathrm e^{-2x}$ || M1
$=(-2x-1)\mathrm e^{-2x}$ || A1
[2 marks]
(b)
$n=1$: RHS $=\left[1+(-2)(x+1)\right]\mathrm e^{-2x}=(-2x-1)\mathrm e^{-2x}$, so true for $n=1$ || A1
assume true for $n=k$: $\dfrac{\mathrm d^kf}{\mathrm dx^k}=\left[k(-2)^{k-1}+(-2)^k(x+1)\right]\mathrm e^{-2x}$ || M1
$\dfrac{\mathrm d^{k+1}f}{\mathrm dx^{k+1}}=(-2)^k\mathrm e^{-2x}-2\left[k(-2)^{k-1}+(-2)^k(x+1)\right]\mathrm e^{-2x}$ || M1A1
$=\left[(-2)^k+k(-2)^k+(-2)^{k+1}(x+1)\right]\mathrm e^{-2x}$ || A1
$=\left[(k+1)(-2)^k+(-2)^{k+1}(x+1)\right]\mathrm e^{-2x}$ || A1
true for $n=1$, and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
[7 marks]
Total [9 marks]
