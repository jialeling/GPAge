# GPAge in CLASS

This repository implements the GPAge expansion history and its unified dark-fluid perturbations in CLASS v3.3.3. The dark fluid accounts for cold dark matter and dark energy, and its effective rest-frame sound speed is zero.

## Run the example

From the repository root, run the following commands with Make and a C/C++ compiler installed.

```sh
cd CLASS_GPAge
make -j4 class
mkdir -p output
./class ../test_gpage.ini
```

The [test input](test_gpage.ini) selects the three-parameter model and computes the linear matter power spectrum at $z=0$. With an empty output directory, the total matter spectrum is written to `CLASS_GPAge/output/gpage_00_pk.dat`. The background solver should give `H0tau0_page` close to 3.20454 and `H0taus_page` close to 0.0619100.

The [modification manual](modification_manual.md) explains how the GPAge parameters enter CLASS, how the two background conditions are solved, and how the dark fluid enters the perturbation and matter equations.

## References

- **GPAge model** — Jia-Le Ling and Shao-Jiang Wang, *GPAge: a Global Parameterization based on cosmic Age for some unified early-time and late-time solutions to the Hubble tension*.
- **CLASS** — D. Blas, J. Lesgourgues and T. Tram, *The Cosmic Linear Anisotropy Solving System (CLASS). Part II: Approximation schemes*. [arXiv:1104.2933](https://arxiv.org/abs/1104.2933). The original authors’ documentation and citation instructions are included in the [CLASS README](CLASS_GPAge/README.md).
