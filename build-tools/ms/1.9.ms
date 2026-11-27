### PP M23 HL 1 TZ2 7
$n=1$: LHS $=\dfrac1{2!}=\dfrac12$, RHS $=1-\dfrac1{2!}=\dfrac12$, so true for $n=1$ || A1
assume true for $n=k$: $\displaystyle\sum_{r=1}^k\dfrac{r}{(r+1)!}=1-\dfrac1{(k+1)!}$ || M1
$\displaystyle\sum_{r=1}^{k+1}\dfrac r{(r+1)!}=1-\dfrac1{(k+1)!}+\dfrac{k+1}{(k+2)!}$ || M1
$=1-\dfrac{(k+2)-(k+1)}{(k+2)!}$ || M1A1
$=1-\dfrac1{(k+2)!}$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge1$ by induction || R1
Total [7 marks]

### PP N23 HL 1 TZ1 6
$n=1$: $25-8=17$, divisible by $17$ || A1
assume $25^k-8^k=17m$, $m\in\mathbb Z$ || M1
$5^{2(k+1)}-2^{3(k+1)}=25\cdot25^k-8\cdot8^k$ || M1
$=25(25^k-8^k)+25\cdot8^k-8\cdot8^k$ || M1
$=25(17m)+17\cdot8^k$ || A1
$=17(25m+8^k)$, divisible by $17$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [7 marks]

### PP M24 HL 1 TZ1 7
$n=1$: LHS $={}^1C_1=1$, RHS $={}^2C_2=1$, so true for $n=1$ || A1
assume $\displaystyle\sum_{r=1}^k{}^rC_1={}^{k+1}C_2$ || M1
$\displaystyle\sum_{r=1}^{k+1}{}^rC_1={}^{k+1}C_2+{}^{k+1}C_1$ || M1
$=\dfrac{(k+1)!}{2!(k-1)!}+\dfrac{(k+1)!}{1!k!}=\dfrac{(k+1)k}2+(k+1)$ || A1
$=\dfrac{(k+1)(k+2)}{2}$ || A1
$=\dfrac{(k+2)!}{2!\,k!}={}^{k+2}C_2$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [7 marks]

### PP M25 HL 1 TZ1 8
(a)
$1+\log_2n=\log_22+\log_2n=\log_2(2n)$ || M1
$2n\ge n+1$ for $n\ge1$ and $\log_2$ is increasing, so $\log_2(2n)\ge\log_2(n+1)$ || R1AG
[2 marks]
(b)
$n=1$: $1>\log_21=0$, so true for $n=1$ || A1
assume $k>\log_2k$ || M1
$k+1>1+\log_2k$ || M1
$\ge\log_2(k+1)$ (by part (a)) || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
[5 marks]
Total [7 marks]

### PP M26 HL 1 TZ2 7
$n=1$: $1+5=6$, a multiple of $6$ || A1
assume $k^3+5k=6m$, $m\in\mathbb Z$ || M1
$(k+1)^3+5(k+1)=k^3+3k^2+3k+1+5k+5$ || M1
$=(k^3+5k)+3k(k+1)+6$ || A1
$=6m+3k(k+1)+6$; $k(k+1)$ is even, so $3k(k+1)$ is a multiple of $6$ || R1
so $(k+1)^3+5(k+1)$ is a multiple of $6$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [7 marks]

### PP M26 HL 1 TZ3 9
$n=2$: $\dfrac13+\dfrac14=\dfrac7{12}\ge\dfrac7{12}$, so true for $n=2$ || A1
assume $S_k=\dfrac1{k+1}+\ldots+\dfrac1{2k}\ge\dfrac7{12}$ || M1
$S_{k+1}=\dfrac1{k+2}+\ldots+\dfrac1{2k}+\dfrac1{2k+1}+\dfrac1{2k+2}$ || M1
$=S_k-\dfrac1{k+1}+\dfrac1{2k+1}+\dfrac1{2k+2}$ || A1
$=S_k+\dfrac1{2k+1}-\dfrac1{2k+2}$ || A1
$\dfrac1{2k+1}-\dfrac1{2k+2}>0$ || R1
so $S_{k+1}>S_k\ge\dfrac7{12}$ || A1
true for $n=2$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge2$ by induction || R1
Total [8 marks]

### RV numbers-and-algebra 62
$n=1$: LHS $=1$, RHS $=\dfrac{1(2)(3)}6=1$, so true for $n=1$ || A1
assume $\displaystyle\sum_{r=1}^kr^2=\dfrac{k(k+1)(2k+1)}6$ || M1
$\displaystyle\sum_{r=1}^{k+1}r^2=\dfrac{k(k+1)(2k+1)}6+(k+1)^2=\dfrac{(k+1)\left(k(2k+1)+6(k+1)\right)}{6}$ || M1
$=\dfrac{(k+1)(2k^2+7k+6)}6$ || A1
$=\dfrac{(k+1)(k+2)(2k+3)}6$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [6 marks]

### RV numbers-and-algebra 63
$n=1$: LHS $=2$, RHS $=2+0=2$, so true for $n=1$ || A1
assume $\displaystyle\sum_{r=1}^kr\cdot2^r=2+(k-1)2^{k+1}$ || M1
$\displaystyle\sum_{r=1}^{k+1}r\cdot2^r=2+(k-1)2^{k+1}+(k+1)2^{k+1}$ || M1
$=2+2k\cdot2^{k+1}$ || A1
$=2+k\cdot2^{k+2}$ || A1
which is the formula with $n=k+1$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [7 marks]

### RV numbers-and-algebra 76
$n=1$: LHS $=1+r$, RHS $=\dfrac{1-r^2}{1-r}=1+r$, so true for $n=1$ || A1
assume $1+r+\ldots+r^k=\dfrac{1-r^{k+1}}{1-r}$ || M1
$1+r+\ldots+r^{k+1}=\dfrac{1-r^{k+1}}{1-r}+r^{k+1}$ || M1
$=\dfrac{1-r^{k+1}+r^{k+1}-r^{k+2}}{1-r}$ || A1
$=\dfrac{1-r^{k+2}}{1-r}$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [6 marks]

### RV numbers-and-algebra 91
$n=1$: LHS $=a_1^2=1$, RHS $=a_1a_2=1$, so true for $n=1$ || A1
assume $a_1^2+\ldots+a_k^2=a_ka_{k+1}$ || M1
$a_1^2+\ldots+a_{k+1}^2=a_ka_{k+1}+a_{k+1}^2$ || M1A1
$=a_{k+1}(a_k+a_{k+1})$ || A1
$=a_{k+1}a_{k+2}$ (by (FS)) || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb Z^+$ by induction || R1
Total [7 marks]

### RV numbers-and-algebra 148
$n=1$: $1(6)=6$, divisible by $6$ || A1
assume $k^3+5k=6m$ || M1
$(k+1)^3+5(k+1)=(k^3+5k)+3k(k+1)+6$ || M1A1
$k(k+1)$ is even, so $3k(k+1)$ is divisible by $6$; hence the whole expression is divisible by $6$ || R1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge1$ by induction || R1
Total [6 marks]

### RV numbers-and-algebra 166
(a)
$x^2-2x-3\ge0\ \Rightarrow\ (x-3)(x+1)\ge0$ || M1
$x\le-1$ or $x\ge3$ || A1
[2 marks]
(b)
Note: the lower limit is read as $n\ge3$ (partly obscured in the source).
$n=3$: $8>7$, so true for $n=3$ || A1
assume $2^k>k^2-2$ for some $k\ge3$ || M1
$2^{k+1}=2\cdot2^k>2k^2-4$ || M1
$2k^2-4-\left((k+1)^2-2\right)=k^2-2k-3\ge0$ for $k\ge3$ (by part (a)) || M1A1
so $2^{k+1}>(k+1)^2-2$; true for $n=3$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge3$ by induction || R1
[6 marks]
Total [8 marks]

### RV numbers-and-algebra 171
(a)
$\sqrt{n+1}-\sqrt n=\dfrac{1}{\sqrt{n+1}+\sqrt n}$ || M1A1
$\sqrt n<\sqrt{n+1}$, so $\sqrt{n+1}+\sqrt n<2\sqrt{n+1}$ and $\dfrac1{\sqrt{n+1}+\sqrt n}>\dfrac1{2\sqrt{n+1}}$ || R1AG
[3 marks]
(b)
$n=1$: $\dfrac1{2\sqrt2}<\sqrt2-1$ || M1
multiplying by $2$: $\dfrac1{\sqrt2}<2\sqrt2-2$ || A1AG
[2 marks]
(c)
$n=2$: LHS $=\dfrac1{\sqrt2}<2\sqrt2-2$ by part (b), so true for $n=2$ || A1R1
assume $\displaystyle\sum_{r=2}^k\dfrac1{\sqrt r}<2\sqrt k-2$ || M1
$\displaystyle\sum_{r=2}^{k+1}\dfrac1{\sqrt r}<2\sqrt k-2+\dfrac1{\sqrt{k+1}}$ || M1A1
by part (a) with $n=k$: $\dfrac1{\sqrt{k+1}}<2(\sqrt{k+1}-\sqrt k)$ || M1A1
so $\displaystyle\sum_{r=2}^{k+1}\dfrac1{\sqrt r}<2\sqrt k-2+2\sqrt{k+1}-2\sqrt k=2\sqrt{k+1}-2$ || A1
true for $n=2$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\ge2$ by induction || R1
[9 marks]
Total [14 marks]

### RV numbers-and-algebra 173
(a)
$h_5=45$ || A1
[1 mark]
(b)
$h_{n+1}$ is formed from $h_n$ by adding $4$ new sides, each with $n+1$ points || M1
adjacent new sides share a corner point, so $3$ points are counted twice || R1
new points $=4(n+1)-3=4n+1$, so $h_{n+1}=h_n+4n+1$ || A1AG
[3 marks]
(c)
$h_n=1+\displaystyle\sum_{k=1}^{n-1}(4k+1)$ || M1
$=1+4\cdot\dfrac{(n-1)n}{2}+(n-1)$ || A1
$=2n^2-2n+n=2n^2-n$ || A1AG
[3 marks]
(d)
$2n^2-n=2016$ || M1
$2n^2-n-2016=0\ \Rightarrow\ n=32$ (or $n=-31.5$) || A1
$n=32\in\mathbb N$, so $2016=h_{32}$ is a hexagonal number || R1
[3 marks]
(e)
$2n^2-n>80\,000$ || M1
$n>200.25$ || A1
$n=201$ || A1
$h_{201}=2(201)^2-201$ || (M1)
$=80\,601$ || A1
[5 marks]
(f)
counterexample, eg $h_9=2(81)-9=153=9\times17$ || M1A1
[2 marks]
(g)
$n=1$: $2(1)^2-1=1=h_1$, so true for $n=1$ || A1
assume $h_k=2k^2-k$ || M1
$h_{k+1}=h_k+4k+1=2k^2-k+4k+1$ || M1
$=2k^2+3k+1$ || A1
$2(k+1)^2-(k+1)=2k^2+4k+2-k-1=2k^2+3k+1$ || A1
so $h_{k+1}=2(k+1)^2-(k+1)$ || A1
true for $n=1$ and true for $n=k$ implies true for $n=k+1$, so true for all $n\in\mathbb N$ by induction || R1
[7 marks]
Total [24 marks]
