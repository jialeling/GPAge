# GPAge
CLASS_GPAge implements the GPAge expansion history and its unified dark-fluid perturbations in CLASS v3.3.3. The dark fluid accounts for cold dark matter and dark energy, and its effective rest-frame sound speed is set to zero.

## Run the example

```sh
cd CLASS_GPAge
make -j4 class
mkdir -p output
./class ../test_gpage.ini
```

The [test input](test_gpage.ini) selects the three-parameter model, you can set eta2_page=0 to get two-parameter model, and can set eta3_page $\neq 0$ to get four-parameter model.

The [modification manual](modification_manual.md) explains how the GPAge parameters enter CLASS, how the two background conditions are solved, and how the dark fluid enters the perturbation and matter equations.

## How to cite us

If you use GPAge or this code in your research, please cite [arXiv:2610.30961v1](https://arxiv.org/abs/2610.30961).
