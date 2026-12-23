# Localizing before taking the free spectral splitting

Use the notation of [the Coulomb estimates](coulomb.md). We prove the bound in the README with an arbitrary mass $m>0$ (multiply the final constant by $m$). Let
$$
 a=A/\sqrt{137},\qquad b=\|\operatorname{curl}a\|_2,\qquad
 D=D_0+\boldsymbol\alpha\cdot a+\beta m,\qquad T=|D|.
$$
A state $\psi$ of norm one lies in the positive subspace of $D$. Write $z_i=Z_i/137$ for each of the finitely many nuclei.

## Analytic preliminaries

Write $S_r$ for the Sobolev constant from $\|P^r f\|_2$ to $\|f\|_{6/(3-2r)}$. For $r=1,1/2$ use [the sharp inequality, equations (1)–(2)](https://arxiv.org/pdf/1205.5666#page=1), with differential order $2r$ in the quadratic form. The squared constants are
$$
 S_r^2=(4\pi)^{-r}\frac{\Gamma(3/2-r)}{\Gamma(3/2+r)}
 \left(\frac{\Gamma(3)}{\Gamma(3/2)}\right)^{2r/3}.
$$
Thus $S_1 S_{1/2}=\sqrt{2/(3\pi^2)}<0.261$. Interpolating $P^{-z/2}$ at $\Re z=0,1$ also gives $S_{1/4}^2\le S_{1/2}$ (imaginary powers are unitary on the input side). These estimates work for spinors and finite tuples by the triangle inequality in the half target exponent applied to squared components.

Divergence zero and the curl assumption give $\|\nabla a\|_2=b$ by the Fourier identity, with the $L^6$ condition excluding polynomial ambiguities. Hence $\|a\|_6\le S_1 b$. Since the pointwise matrix norm is $|a|$, Hölder with input exponents $3$ and $12/5$, respectively, gives, with $u=0.261 b$,
$$
 \|(\boldsymbol\alpha\cdot a)g\|\le u\|P^{1/2}g\|,\qquad
 |\langle g,(\boldsymbol\alpha\cdot a)g\rangle|\le u\|P^{1/4}g\|^2. \tag{2}
$$
In particular the operator perturbation has relative bound zero on $H^1$. By Kato–Rellich the operator $D$ is self-adjoint there. Anticommutation of $\beta$ with $D_0+\boldsymbol\alpha\cdot a$ gives $\|D\xi\|^2=\|(D_0+\boldsymbol\alpha\cdot a)\xi\|^2+m^2\|\xi\|^2$ on $H^1$, hence $T\ge m$. Equivalence of graph norms and interpolation give $\mathcal D(T^{1/2})=H^{1/2}$. We can first use positive spectral cutoffs $0<D\le L$ (and normalize), then pass to the limit in $H^{1/2}$ by the spectral theorem. All Coulomb forms are continuous there. In what follows $P$ and free spin projections act diagonally on tuples when required.

## Reducing to critical poles

The energy at fixed state and field is affine separately in each $z_i\in[0,\kappa]$. Its minimum on the box is attained at a vertex. Discard zero charges. With none left the bound is immediate. Otherwise let
$$
 B=\sum_{i<j}|R_i-R_j|^{-1},\qquad \rho=\min_{i<j}|R_i-R_j|,\qquad G=4/\rho.
$$
With just one nucleus take $\rho=\infty$, $G=B=0$, and $J$ the identity. With at least two take $J\psi=(\chi_i\psi)_{i\ge0}$ with components for the poles and one exterior component. In the disjoint open balls of radius $\rho/2$, set the pole component to $\cos\theta$ and exterior component to $\sin\theta$. Here $\theta$ starts at zero up to radius $\rho/10$ and increases linearly to $\pi/2$ at $\rho/2$. All other components vanish. Outside the balls only the exterior component is nonzero, equal to one. Then $J$ is isometric and
$$
 \left(\sum_i|\nabla\chi_i|^2\right)^{1/2}\le5\pi/(4\rho)\le G .
$$
Let $V$ be the diagonal Coulomb potential on this tuple, one unit pole per corresponding component and zero on the exterior. At a nearest pole $j$ the part of its potential missed by localization is at most $10/\rho$. For every other pole $i$, $|x-R_i|\ge |R_i-R_j|/2$. Thus the total missed attraction is at most $12\kappa B$, including the trivial single-pole case. The nuclear repulsion leaves at least
$$
 (137\kappa^2-12\kappa)B \ \ge\ 100 B\ \ge\ 25 G . \tag{3}
$$
Also $\langle J\psi,DJ\psi\rangle=\langle\psi,D\psi\rangle$ because $\sum_i\chi_i\nabla\chi_i=0$. The norm of the differentiated-cutoff part of $D_0J-JD_0$ is bounded by $G$.

## Normalization and reduction to a negative component

Dilate to $y=W x$ with $W=b^2+4(G+m)>0$. Replace $\psi$ by $W^{-3/2}\psi(y/W)$, $a$ by $a(y/W)/W$ and $R_i$ by $W R_i$. Energies, $G$, $m$ and $b^2$ are divided by $W$, preserving the positive projection under the unitary identification. Suppress primes. Now $b\in[0,1]$ and
$$
 d=G+m=(1-b^2)/4 .
$$
Write $J\psi=f+v$ using the positive and negative **free massless** projections in that order. Put $X=\|P^{1/4}f\|^2$, $Y=\|P^{1/4}v\|^2$. By [(1)](coulomb.md) on each component, the localized energy obeys
$$
 \langle J\psi,(D-\kappa V)J\psi\rangle
 \ge 0.026 X^2 - 2\|P^{1/2}v\|^2
       -0.92\sqrt X\,\|P^{3/4}v\| -u(X+Y)-m . \tag{4}
$$
Indeed, the sum of the positive remainders is bounded below using Cauchy–Schwarz and $\sum\|f_i\|^2\le1$. The pole-free component satisfies the same estimate by interpolation. The diagonal negative contribution uses $\kappa V\le P$ as a form on the free negative subspace. The other terms use the mixed estimate, orthogonality for powers of $P$, and (2).

## Low and high positive magnetic energies

Split $\psi=\psi_l+\psi_h$ at $K=0.32-0.24 b^2>0$ in the positive spectrum of $D$, assigning equality to the high part. Write $v_l,v_h$ for the corresponding free negative components after $J$. Set
$$
 V_0=u/2+\sqrt{K+d+u^2/4},\quad
 h=(u/2+\sqrt{K+u^2/4})/\sqrt K,\quad
 w=u h+d/\sqrt K .
$$
For unit low input $\xi$,
$\|PJ\xi\|=\|D_0J\xi\|\le K+d+u\sqrt{\|PJ\xi\|}$ by (2) and the commutator bound. Hence $\|PJ\xi\|\le V_0^2$, and for $0\le r\le1$,
$\|P^r v_l\|\le V_0^{2r}\|\psi_l\|$.

On the high space with spectral projection $E$,
$\|P\xi\|\le\|(D_0+m\beta)\xi\|\le\|D\xi\|+u\sqrt{\|P\xi\|\|\xi\|}$.
Applying this to $\xi=E T^{-1}\zeta$ for unit $\zeta$ gives $\|P E T^{-1}\|\le h^2$. Interpolating $P^z E T^{-z}$ between real parts zero and one gives $\|P^{1/2} E T^{-1/2}\|\le h$. This argument may first be tested on vectors with bounded spectral support away from zero on each side. Thus the operator
$$
 F=P_- (J D-D_0 J) E T^{-1/2}
$$
has norm at most $w$ by (2) and the commutator estimate. With $U=P_- J$ restricted to the high space, we have $PU+UT=FT^{1/2}$ there. Differentiating $e^{-tP}Ue^{-tT}$ on domain vectors and integrating gives
$$
 P^r v_h=\int_0^\infty P^r e^{-tP}F T^{1-r} e^{-tT} T^{r-1/2}\psi_h\,dt .
$$
The endpoint at infinity vanishes since $T\ge K$ on this space. Interpret the integral weakly, first against test vectors in $\mathcal D(P^r)$. Apply Cauchy–Schwarz with weights $t^{2r-1}$ and $t^{1-2r}$ to the two semigroup factors. By the spectral theorem the two squared integrals cost at most $\Gamma(2r)/2^{2r}$ and $\Gamma(2-2r)/2^{2-2r}$ times the respective squared input norms. For $r=1/2,3/4$ this gives
$$
 \|P^r v_h\|\le \frac{\sqrt{\Gamma(2r)\Gamma(2-2r)}}2 w\|T^{r-1/2}\psi_h\| .
$$
The multipliers are $1/2$ and $\sqrt{\pi/8}<0.627$. Combining low and high estimates (using orthogonality of the inputs in the first one) gives
$$
 \|P^{1/2}v\|^2\le H=V_0^2+w^2/4,\qquad Y\le y=\sqrt H,\qquad
 \|P^{3/4}v\|\le V_0^{3/2}+0.627w\|T^{1/4}\psi\| . \tag{5}
$$

## Closing the estimate

For tuple inputs $\Phi$ the adjoint partition gives
$$
 \|D J^*\Phi\|\le \|P\Phi\|+u\|P^{1/2}\Phi\|+d\|\Phi\|
 \le 1.15\|P\Phi\|+(d+u^2/0.6)\|\Phi\|
 \le \sqrt2\|(1.15 P+d+u^2/0.6)\Phi\|.
$$
Here the differentiated-cutoff term is bounded by the norm of the adjoint commutator. The last inequality uses positivity of $P$. Interpolate the contraction $J^*$ with this graph bound, using powers of $T$ on the left and inverse powers of the last positive operator inside the norm on the right. At exponent $1/4$, square and apply $\sqrt{s+t}\le\sqrt s+\sqrt t$ by spectral calculus to $\Phi=J\psi$. This gives
$$
 \|T^{1/4}\psi\|^2\le 2^{1/4}(\sqrt{1.15}(X+Y)+\sqrt{d+u^2/0.6})
 \le 1.28 X + L,\qquad L=1.28y+1.19\sqrt{d+u^2/0.6}.
$$
Now $\sqrt{X(1.28X+L)}\le1.132 X+L/2.26$ and $\sqrt X\le (X+9)/6$. Insert (5) into (4). The loss apart from the mass is at most
$$
 -0.026 X^2 + l X+c\ \le\ c+l^2/(4\cdot0.026),
$$
where
$$
 l=u+0.92(0.627w\cdot1.132+V_0^{3/2}/6),\qquad
 c=2H+uy+0.92(0.627wL/2.26+3V_0^{3/2}/2).
$$
The [rational check](verify.py) proves uniformly on $0\le b\le1$ that
$$
 c+l^2/(4\cdot0.026)<6.25-0.81 b^2=5.44 b^2+25d .
$$
Specifically split this interval into 1024 equal closed cells. Use upper endpoints for $u$, lower endpoints for $d$'s argument $b$, and enclose $K$ separately above in numerators and below in denominators. Each remaining operation forming the costs is monotone in these bounds. Square roots use integer square root on scaled rationals, rounded outwards. The constants use Machin's formula with alternating-series bounds and the positive atanh series for $\log 2$.

Finally the field term $137 b^2/(8\pi)$ pays at least $5.44 b^2$, and (3) pays $25G$. The remaining lower bound is $-25m-m$. Undoing the dilation proves the claim.
