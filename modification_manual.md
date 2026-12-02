# GPAge modifications to CLASS v3.3.3

This guide follows a model evaluation from the input file to the matter power spectrum. Some internal symbols use the earlier names `page` and `mapage`. The implementation described here is the one selected by the [test input](test_gpage.ini). The upstream reference is [CLASS v3.3.3](https://github.com/lesgourg/class_public/tree/v3.3.3).

## 1. Model inputs

Set `mapage_mode = strict_udf` and supply the shape parameters below. The example sets `omega_cdm = 0` and `Omega_Lambda = 0` because the unified fluid accounts for both components. Photons, baryons and neutrinos remain explicit CLASS species.

| Input | Meaning |
| --- | --- |
| `p_age` | Present cosmic age in Hubble units, $p_{\rm age}=H_0t_0$ |
| `eta1_page`, `eta2_page`, `eta3_page` | Shape coefficients $\eta_1,\eta_2,\eta_3$. The three-parameter model fixes $\eta_3=0$. The two-parameter model also fixes $\eta_2=0$. |
| `H0tau0_page`, `H0taus_page` | Initial guesses for $y_0=H_0\tau_0$ and $y_*=H_0\tau_*$, respectively. CLASS solves for both at each model point. |

The input parser reads these names and handles the zero-CDM case in synchronous gauge. The background structure holds the parameters and the dark-fluid interpolation table. [Input parser](CLASS_GPAge/source/input.c) · [Background declarations](CLASS_GPAge/include/background.h)

## 2. Background and shooting

In `source/background.c`, `background_page_E` evaluates $E=H/H_0$ as a function of $x=H_0t$ and $y=H_0\tau$. For a trial pair $(y_0,y_*)$, `background_page_rhs` evolves

$$
\frac{d\ln a}{d\ln x}=xE,\qquad \frac{dy}{d\ln x}=\frac{x}{a}.
$$

The integration starts with the radiation density of the explicit species. At $x=p_{\rm age}$, `background_page_init` adjusts the two trial values until $\ln a=0$ and $y=y_0$. These conditions connect the early radiation normalization to today's scale factor and conformal age.

The code subtracts the densities of the explicit species from the total density implied by the GPAge expansion. It tabulates the residual dark-fluid density $\rho_{\rm df}(a)$ and obtains its pressure from energy conservation,

$$
p_{\rm df}=-\rho_{\rm df}-\frac{1}{3}\frac{d\rho_{\rm df}}{d\ln a}.
$$

The routine `background_page_lookup` supplies the interpolated density and its derivatives. [Background implementation](CLASS_GPAge/source/background.c)

## 3. Perturbations and the matter spectrum

The dark fluid has adiabatic initial perturbations and zero effective rest-frame sound speed, $c_{\rm s,eff}^2=0$. In the comoving synchronous gauge used by the test, $\theta_{\rm df}=0$. The density contrast obeys

$$
\delta_{\rm df}'=-(1+w_{\rm df})\frac{h'}{2}
                 +3\mathcal H w_{\rm df}\delta_{\rm df}.
$$

Here $w_{\rm df}=p_{\rm df}/\rho_{\rm df}$, $h$ is the synchronous-gauge metric trace, $\mathcal H=a'/a$, and a prime denotes a conformal-time derivative. The code adds the fluid perturbations to the Einstein sources. When building the total matter transfer function, its contribution to the background matter density is $\rho_{\rm df}+p_{\rm df}$ and its contribution to the perturbed matter density is $\delta\rho_{\rm df}+\delta p_{\rm df}$. This is the matter definition relevant to the spectrum in the example. [Perturbation implementation](CLASS_GPAge/source/perturbations.c) · [Perturbation declarations](CLASS_GPAge/include/perturbations.h)

## 4. Python interface and numerical changes

- The Cython declarations and `Class.get_current_derived_parameters` expose the solved values under `H0tau0_page` and `H0taus_page`. The supplied regression test exercises these names and their aliases. [Cython declarations](CLASS_GPAge/python/cclassy.pxd) · [Python interface](CLASS_GPAge/python/classy.pyx) · [Regression test](CLASS_GPAge/python/test_mapage_derived.py)
- In `source/thermodynamics.c`, the `inter_closeby` branch uses `array_interpolate_spline_growing_hunt` to locate the redshift interval in the thermodynamics table. [Thermodynamics implementation](CLASS_GPAge/source/thermodynamics.c)

To run the standalone three-parameter example and check the two shooting results, follow the [README](README.md#run-the-example).
