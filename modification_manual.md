# GPAge modifications to CLASS v3.3.3

GPAge specifies the expansion rate and describes cold dark matter and dark energy as a single fluid. The calculation below uses the flat, synchronous-gauge model in the [example input](test_gpage.ini).

## 1. Set the model inputs

Set `mapage_mode = strict_udf`, `omega_cdm = 0` and `Omega_Lambda = 0`. CLASS evolves photons, baryons and neutrinos separately from the unified dark fluid.

| Input | Role in the calculation |
| --- | --- |
| `p_age` | Present cosmic age in Hubble units, $p_{\rm age}=H_0t_0$. |
| `eta1_page`, `eta2_page`, `eta3_page` | Shape coefficients $\eta_1,\eta_2,\eta_3$. The three-parameter model fixes $\eta_3=0$. The two-parameter model fixes $\eta_2=\eta_3=0$. |
| `H0tau0_page`, `H0taus_page` | Initial guesses for $y_0=H_0\tau_0$ and $y_{\ast}=H_0\tau_{\ast}$, respectively. CLASS solves for both values at each parameter point. |

[Input parser](CLASS_GPAge/source/input.c) · [Background parameters](CLASS_GPAge/include/background.h)

## 2. Compute the expansion history and dark-fluid background

Let $x=H_0t$, $y=H_0\tau$ and $u=x/p_{\rm age}=t/t_0$, where $t$ is cosmic time and $\tau$ is conformal time. For a trial pair $(y_0,y_{\ast})$, `background_page_E` computes $H/H_0$ from Eq. (2.7) of the paper,

$$
\begin{aligned}
Ht-\frac{2}{3}f&=\left[p_{\rm age}-\frac{2}{3}f_0(1+\eta_1+\eta_2+\eta_3)\right]u\\
&+\frac{2}{3}f_0(\eta_1+2\eta_2+3\eta_3)u^2-\frac{2}{3}f_0(\eta_2+3\eta_3)u^3+\frac{2}{3}f_0\eta_3u^4.
\end{aligned}
\tag{2.7}
$$

Here $r=\tau/\tau_{\ast}=y/y_{\ast}$, $f=(r+1)(r+3)/(r+2)^2$ and $f_0=f(\tau_0)$.

The code starts deep in radiation domination with $a_{\rm ini}^2=2\sqrt{\Omega_{\rm r}}\,x_{\rm ini}$, where $\Omega_{\rm r}$ sets the radiation normalization from photons and relativistic neutrinos in the example. It sets $y(x_{\rm ini})=0$ at this starting point and integrates

$$
\frac{d\ln a}{d\ln x}=x\frac{H}{H_0},
\qquad
\frac{dy}{d\ln x}=\frac{x}{a}.
$$

At $x=p_{\rm age}$, the code evaluates the two residuals $\ln a(p_{\rm age})$ and $y(p_{\rm age})-y_0$. It adjusts $y_0$ and $y_{\ast}$ until both vanish to numerical tolerance. This procedure matches the early radiation density and makes the present conformal age agree with the integrated expansion history.

For the flat model, CLASS obtains the dark-fluid density and pressure from

$$
\rho_{\rm df}=3M_{\rm Pl}^2 H^2-\rho_b-\rho_\gamma-\rho_\nu,
\qquad
p_{\rm df}=-\rho_{\rm df}-\frac{1}{3}\frac{d\rho_{\rm df}}{d\ln a},
$$

where $M_{\rm Pl}$ is the reduced Planck mass. At the earliest grid points the density is a small difference between radiation-dominated terms. The code therefore matches the tabulated density to $\rho_{\rm df}\propto a^{-3}$ near $a=10^{-10}$ and uses this scaling at earlier points. It obtains the pressure by differentiating the interpolated density. [Background solver](CLASS_GPAge/source/background.c)

## 3. Evolve the dark-fluid perturbation

This implementation fixes the effective rest-frame sound speed to $c_{\rm s,eff}^2=0$ in the perturbation equations. With adiabatic initial conditions in the dark-fluid comoving synchronous gauge, the velocity divergence $\theta_{\rm df}$ stays zero and $\delta p_{\rm df}=0$. CLASS evolves the density contrast $\delta_{\rm df}=\delta\rho_{\rm df}/\rho_{\rm df}$ according to

$$
\delta_{\rm df}'=-(1+w_{\rm df})\frac{h'}{2}
                 +3\mathcal H w_{\rm df}\delta_{\rm df}.
$$

Here $w_{\rm df}=p_{\rm df}/\rho_{\rm df}$, $h$ is the synchronous-gauge metric trace, $\mathcal H=a'/a$, and a prime denotes a conformal-time derivative. The resulting $\delta\rho_{\rm df}$ enters the perturbed Einstein equations. [Perturbation solver](CLASS_GPAge/source/perturbations.c)


