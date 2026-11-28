### PP M24 HL 1 TZ1 8
(a)(i)
$\sin x=x-\dfrac{x^3}6+\ldots$ with $x\to x^2$ || M1
$\sin(x^2)\approx x^2-\dfrac{x^6}6$ || A1
(a)(ii)
$\sin^2(x^2)\approx\left(x^2-\dfrac{x^6}6\right)^2$ || M1
$=x^4-\dfrac{x^8}3+\ldots$ || A1A1
[5 marks]
(b)
$4x\sin(x^2)\cos(x^2)=\dfrac{\mathrm d}{\mathrm dx}\left(\sin^2(x^2)\right)$ || M1
$\approx4x^3-\dfrac{8x^7}3$ || A1
[2 marks]
Total [7 marks]

### PP N25 HL 3 TZ3 2
(a)
geometric with $u_1=1,\ r=-x^2$ || (M1)
$S_\infty=\dfrac1{1+x^2}$ || A1
[2 marks]
(b)
$\arctan x=\displaystyle\int_0^x\dfrac1{1+t^2}\,\mathrm dt=\int_0^x(1-t^2+t^4-\ldots)\,\mathrm dt$ || M1A1
$=x-\dfrac{x^3}3+\dfrac{x^5}5-\dfrac{x^7}7+\ldots$ || A1AG
[3 marks]
(c)
$\arctan\dfrac1{\sqrt3}=\dfrac\pi6$ || (M1)
$\pi\approx6\left(\dfrac1{\sqrt3}-\dfrac1{9\sqrt3}+\dfrac1{45\sqrt3}\right)$ || M1
$=3.156$ ($3.15618\ldots$) || A1
[3 marks]
(d)
using $n$ terms, the error is at most $\dfrac{x^{2n+1}}{2n+1}$ with $x=\dfrac1{\sqrt3}$ || M1
$n=5$: $0.000215\ldots$; $n=6$: $0.0000614\ldots<0.0001$ || (A1)
$6$ terms || A1
[3 marks]
(e)
$u=\arctan x,\ \mathrm dv=\mathrm dx$: $x\arctan x-\displaystyle\int\dfrac x{1+x^2}\,\mathrm dx$ || M1A1
$=\left[x\arctan x-\dfrac12\ln(1+x^2)\right]_0^{1/\sqrt3}$ || A1
$=\dfrac1{\sqrt3}\times\dfrac\pi6-\dfrac12\ln\dfrac43=\dfrac\pi{6\sqrt3}-\dfrac12\ln\dfrac43$ || A1AG
[4 marks]
(f)
$\left[\dfrac{x^2}2-\dfrac{x^4}{12}+\dfrac{x^6}{30}-\dfrac{x^8}{56}\right]_0^{1/\sqrt3}$ || (M1)
$=0.158422$ ($0.1584215\ldots$) || A1
[2 marks]
(g)
$\dfrac\pi{6\sqrt3}\approx0.158422+\dfrac12\ln\dfrac43$ || M1
$\pi\approx3.1412$ ($3.14120\ldots$) || A1
[2 marks]
(h)
the integrated terms $\dfrac{x^{2k}}{(2k-1)2k}$ alternate in sign and decrease in magnitude || R1
actual error $=|0.158458\ldots-0.158421\ldots|=3.73\times10^{-5}$ || M1A1
next term $\dfrac{x^{10}}{90}=4.57\times10^{-5}$ || A1
$3.73\times10^{-5}\le4.57\times10^{-5}$, so the theorem holds || R1
[5 marks]
(i)
using $n$ terms, the error is at most $\dfrac{x^{2n+2}}{(2n+1)(2n+2)}$ || M1A1
$\le1\times10^{-6}$ || M1
$n=6$: $2.51\times10^{-6}$; $n=7$: $6.35\times10^{-7}$ || A1
$7$ terms || A1
[5 marks]
Total [29 marks]

### RV calculus 138
(a)(i)
$-\csc^2x=-\dfrac{a_1}{x^2}+a_2+3a_3x^2$, so $\csc^2x=\dfrac{a_1}{x^2}-a_2-3a_3x^2$ || M1A1
(a)(ii)
$1+\cot^2x=1+\dfrac{a_1^2}{x^2}+2a_1a_2+(a_2^2+2a_1a_3)x^2+\ldots$ || M1A1
[4 marks]
(b)
$a_1^2=a_1\ \Rightarrow\ a_1=1$ || A1
$-a_2=1+2a_2\ \Rightarrow\ a_2=-\dfrac13$ || A1
$-3a_3=\dfrac19+2a_3\ \Rightarrow\ a_3=-\dfrac1{45}$ || A1
[3 marks]
Total [7 marks]

### RV calculus 139
$f(0)=0$ || A1
$f'(x)=\mathrm e^{-x}(\cos x-\sin x)-1+2x$, $f'(0)=0$ || M1A1
$f''(x)=-2\mathrm e^{-x}\cos x+2$, $f''(0)=0$ || A1
$f'''(x)=2\mathrm e^{-x}(\cos x+\sin x)$, $f'''(0)=2$ || A1
first non-zero term $\dfrac{2x^3}{3!}=\dfrac{x^3}3$ || M1A1
Total [7 marks]

### RV calculus 165
(a)
$f'(x)=-2\ln(1-x)-2+2=-2\ln(1-x)$ || M1A1
$f''(x)=\dfrac2{1-x},\ f'''(x)=\dfrac2{(1-x)^2},\ f^{(4)}(x)=\dfrac4{(1-x)^3}$ || A1
$f^{(5)}(x)=\dfrac{12}{(1-x)^4},\ f^{(6)}(x)=\dfrac{48}{(1-x)^5}$ || A1
at $x=0$: $f=f'=0$, $f''=2,\ f'''=2,\ f^{(4)}=4,\ f^{(5)}=12,\ f^{(6)}=48$ || M1
$f(x)\approx x^2+\dfrac{x^3}3+\dfrac{x^4}6+\dfrac{x^5}{10}+\dfrac{x^6}{15}$ || A1A1A1
[8 marks]
(b)
$f^{(n)}(0)=2(n-2)!$ for $n\ge2$ || M1
coefficient $=\dfrac{2(n-2)!}{n!}=\dfrac2{n(n-1)}$ || A1AG
[2 marks]
Total [10 marks]

### RV calculus 176
(a)
$f'(x)=\mathrm e^x(\cos x-\sin x)$ || M1A1
$f''(x)=\mathrm e^x(\cos x-\sin x)+\mathrm e^x(-\sin x-\cos x)=-2\mathrm e^x\sin x$ || A1
$2(f'-f)=2\mathrm e^x(-\sin x)$, so $f''=2(f'-f)$ || A1AG
[4 marks]
(b)
$f'''=2(f''-f'),\ f^{(4)}=2(f'''-f''),\ f^{(5)}=2(f^{(4)}-f''')$ || M1
$f(0)=1,\ f'(0)=1,\ f''(0)=0$ || A1
$f'''(0)=-2,\ f^{(4)}(0)=-4,\ f^{(5)}(0)=-4$ || A1
$f(x)\approx1+x-\dfrac{x^3}3-\dfrac{x^4}6-\dfrac{x^5}{30}$ || A1A1
[5 marks]
Total [9 marks]

### RV calculus 187
(a)
$f'(x)=2\arccos x\times\left(-\dfrac1{\sqrt{1-x^2}}\right)$ || M1
$f'(0)=2\times\dfrac\pi2\times(-1)=-\pi$ || A1AG
[2 marks]
(b)
$(1-x^2)f'''-2xf''-f'-xf''=0$, ie $(1-x^2)f'''-3xf''-f'=0$ || M1A1
$(1-x^2)f^{(4)}-2xf'''-3f''-3xf'''-f''=0$ || M1
$(1-x^2)f^{(4)}-5xf'''=4f''$ || A1AG
[4 marks]
(c)
$f(0)=\dfrac{\pi^2}4$ || A1
$f''(0)=2$ (from the given equation) || A1
$f'''(0)=f'(0)=-\pi$ || A1
$f^{(4)}(0)=4f''(0)=8$ || A1
$f(x)\approx\dfrac{\pi^2}4-\pi x+x^2-\dfrac\pi6x^3+\dfrac{x^4}3$ || A1AG
[5 marks]
(d)
$f\left(\dfrac12\right)=\left(\dfrac\pi3\right)^2\approx\dfrac{\pi^2}4-\dfrac\pi2+\dfrac14-\dfrac\pi{48}+\dfrac1{48}$ || M1
$\dfrac{\pi^2}9\approx\dfrac{\pi^2}4-\dfrac{25\pi}{48}+\dfrac{13}{48}$; multiplying by $48$ || A1
$25\pi-\dfrac{20}3\pi^2\approx13$ || A1
[3 marks]
Total [14 marks]

### RV calculus 203
(a)
$f'(x)=-\sin(p\arccos x)\times p\times\left(-\dfrac1{\sqrt{1-x^2}}\right)$ || M1
$f'(0)=p\sin\left(\dfrac{p\pi}2\right)$ || A1AG
[2 marks]
(b)
at $x=0$: $(1)f^{(n+2)}(0)=0+(n^2-p^2)f^{(n)}(0)$ || A1AG
[1 mark]
(c)
$f(0)=\cos\left(\dfrac{p\pi}2\right)$ || A1
$f''(0)=-p^2\cos\left(\dfrac{p\pi}2\right)$ || A1
$f'''(0)=(1-p^2)p\sin\left(\dfrac{p\pi}2\right)$ || A1
$f^{(4)}(0)=(4-p^2)f''(0)=-(4-p^2)p^2\cos\left(\dfrac{p\pi}2\right)$ || A1
dividing by $n!$ gives the stated series || A1AG
[5 marks]
(d)
$p$ odd: $\cos\left(\dfrac{p\pi}2\right)=0$, so $f(0)=0$ || R1
$\lim_{x\to0}\dfrac{f(x)}x=f'(0)$ || M1
$=p\sin\left(\dfrac{p\pi}2\right)$ ($=(-1)^{\frac{p-1}2}p$) || A1
[3 marks]
(e)
$f^{(|p|+2)}(0)=(p^2-p^2)f^{(|p|)}(0)=0$ || M1
so every later derivative of the same parity is $0$ (by the recurrence) || R1
if $p$ is even, $\sin\left(\dfrac{p\pi}2\right)=0$ so all odd derivatives at $0$ vanish; if $p$ is odd, $\cos\left(\dfrac{p\pi}2\right)=0$ so all even derivatives vanish || R1
hence only finitely many terms are non-zero: the series is a polynomial (of degree $|p|$) || A1
[4 marks]
Total [15 marks]
