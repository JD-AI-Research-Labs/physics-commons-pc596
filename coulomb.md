# Two estimates for the free massless splitting

Use the unitary Fourier transform in three dimensions. Write $P=|p|$, $D_0=\boldsymbol\alpha\cdot p$ (massless), $P_\pm=(1\pm D_0/P)/2$ and $\kappa=2/(\pi/2+2/\pi)$. Let $u=P_+u$, $v=P_-v$ and $V=1/|x|$. We need

$$
 \langle u,(P-\kappa V)u\rangle
 \ \ge\ 0.026\,\frac{\langle u,P^{1/2}u\rangle^2}{\|u\|^2},\qquad
 2\kappa|\langle u,Vv\rangle|
 \ \le\ 0.92\,\|P^{1/4}u\|\ \|P^{3/4}v\|. \tag{1}
$$

The first right side is zero for $u=0$. The first estimate also holds for negative spinors with $P$ as kinetic energy. Both are translation invariant with the pole translated. The gain from the angular **difference** kernel in the second estimate will matter. For the standard sum kernel see [the Brown–Ravenhall Hardy–Lieb–Thirring analysis, pp. 9–11](https://arxiv.org/pdf/0809.3797#page=9).

## Reduction to scalar kernels

At momentum $\xi=e^s\omega$ the spinor for either sign has the form
$2^{-1/2}e^{-2s}(f(s,\omega),\pm(\boldsymbol\sigma\cdot\omega)f(s,\omega))$.
Here $f$ takes values in two-spinors. Set $F(s)=\|f(s,\cdot)\|_{L^2(S^2)}$. The expectation of $P^a$ is $\int e^{(a-1)s} F(s)^2\,ds$. Start with smooth Fourier data in annuli. The Coulomb momentum kernel is $1/(2\pi^2|\xi-\xi'|^2)$. After the radial substitution, the scalar angular convolution at log difference $w$ has kernel
$1/[4\pi^2(\cosh w-\omega\cdot\omega')]$.
On harmonic degree $l$ its eigenvalue is $Q_l(\cosh w)/\pi$, where
$Q_l(z)=\frac12\int_{-1}^1 P_l(y)/(z-y)\,dy$ with $P_l$ the Legendre polynomial. This follows by the spherical harmonic addition formula.

For detail on the spin coupling let $\mathcal L$ be orbital angular momentum, $K=1+\boldsymbol\sigma\cdot\mathcal L$, $S=\boldsymbol\sigma\cdot\omega$. The Pauli relations and $[\mathcal L_i,\omega_j]=i\sum_k\epsilon_{ijk}\omega_k$ give $KS+SK=0$ and $K^2-K=\mathcal L^2$. On degree $l$ the possible eigenvalues of $K$ are $l+1,-l$, with only $1$ at $l=0$. Thus $S$ interchanges degrees $l$ and $l+1$ on the paired subspaces with eigenvalues $\pm(l+1)$. The angular matrix of Coulomb between equal signs is the half sum of the scalar angular convolution and its conjugate by $S$. Between opposite signs it is the half difference.

For $z>1$ one has
$$
 Q_l(z)=\int_0^\infty(z+\sqrt{z^2-1}\cosh w)^{-l-1}\,dw.
$$
For example substituting $\tanh(w/2)$ gives $Q_0$, and integrating the derivative of $\sqrt{z^2-1}\sinh w/(z+\sqrt{z^2-1}\cosh w)^{l+1}$ gives $Q_1=zQ_0-1$ and the Legendre three-term recurrence. Each integrand is a power of a number in $(0,1)$, so both $Q_l$ and $Q_l-Q_{l+1}$ are positive and decrease with $l$. Therefore the absolute angular operator norms after multiplication by $\kappa$ are bounded by

$$
 k_\pm(w)=\frac{\kappa}{2\pi}(Q_0(\cosh w)\pm Q_1(\cosh w))
$$

for equal and opposite signs respectively. In particular these bounds can be used on the norms of the two-spinors without taking absolute values before angular integration.

## Logarithmic shifts

For $|\delta|<1$ the integrals of $e^{\delta w} Q_l(\cosh w)/\pi$ over the whole line for $l=0,1$ are
$$
 I_0(\delta)=\frac{\tan(\pi\delta/2)}{\delta},\qquad
 I_1(\delta)=\frac{\delta\cot(\pi\delta/2)}{1-\delta^2}.
$$
Indeed $Q_0(\cosh w)=2\sum_{j\ge0}e^{-(2j+1)|w|}/(2j+1)$ and $Q_1(\cosh w)=\sum_{j\ge1}4j e^{-2j|w|}/(4j^2-1)$. Integrate the positive series and use the partial fractions of cotangent (or the sine product). Use the continuous limits at zero. Thus $\int k_+=1$. For the opposite signs use the factors $e^{-s/4}F(s)$ and $e^{s'/4}F_v(s')$, where $F_v$ denotes the analogous negative-branch norm. Convolution on $L^2$ costs at most the integral of $e^{w/4}k_-(w)$. Twice this integral is
$\kappa[4(\sqrt2-1)-4(\sqrt2+1)/15]<0.92$,
giving the second estimate.

For equal signs the critical deficit is at least
$$
 \frac12\int_{\mathbb R} k_+(w)\|F-F(\cdot-w)\|_2^2\,dw .
$$
Write $M=\int e^{-s/2}F^2$ and $N=\int e^{-s}F^2$. Subtract the same weighted first integral for $F(\cdot-w)$ and apply Cauchy–Schwarz to the difference of squares. This gives
$$
 |1-e^{-w/2}|M\le \|F-F(\cdot-w)\|_2(1+e^{-w/2})\sqrt N .
$$
Since $k_+(w)\ge \kappa e^{-|w|}/\pi$, the coefficient of $M^2/N$ is at least
$$
 \frac{\kappa}{\pi}\int_0^\infty e^{-w}\tanh^2(w/4)\,dw
 =\frac{\kappa}{\pi}(16\log 2-11)>0.026 .
$$
The equality follows by $x=e^{-w/2}$. These estimates extend by density in the indicated norms, using the usual $H^{1/2}$ Coulomb form bound when identifying the forms. The scalar bound also follows from the same angular computation using $Q_0$ alone. The elementary strict numerical comparisons are included in [the rational verification](verify.py).
