# Monte Carlo Option Pricing with Time-Dependent Volatility and Control Variates

Educational project on risk-neutral pricing of a European call when volatility is a deterministic function of time. The notebook compares plain Monte Carlo with a control-variate estimator and checks both against a Black–Scholes benchmark.

This repository is a personal learning record for Bocconi course 21040, Group 20. It is not a published research paper. The numbers below are the saved output of `notebooks/Group_20.ipynb` with `np.random.seed(145)`. The benchmark price was checked independently against the same formula. The Monte Carlo paths were not re-simulated outside that notebook.

Check the course rules before publishing assignment work in a public repository.

## Overview

The call depends on the underlying only through its value at maturity. With deterministic volatility, that terminal value is lognormal, and the price is the Black–Scholes call evaluated at the root-mean-square volatility over $[0,T]$.

A second call, on an auxiliary geometric Brownian motion with constant volatility and the same Brownian motion, has a known price. It is used as a control variate. It is not a hedge and it does not change the value of the target option.

## Mathematical model

$$
\frac{dS(t)}{S(t)}=(r-q)\,dt+\sigma(t)\,dW^Q(t),
$$

with $\sigma(t)>0$ deterministic. The effective volatility used in the benchmark is

$$
\sigma_{\mathrm{eff}}=\sqrt{\frac{1}{T}\int_0^T\sigma^2(t)\,dt}.
$$

$\sigma(t)$ is the piecewise-linear interpolant of $(t,\sigma)=(0,0.20),\ (0.25,0.22),\ (0.50,0.25),\ (0.75,0.28),\ (1,0.30)$. On each time step $\sigma$ is linear, so

$$
\int_{t_j}^{t_{j+1}}\sigma^2(t)\,dt=\frac{\Delta t}{3}\big(\sigma_j^2+\sigma_j\sigma_{j+1}+\sigma_{j+1}^2\big)
$$

is exact for that piece. The notebook gets $\sigma_{\mathrm{eff}}=0.2519$.

The benchmark is the Black–Scholes call with continuous dividend yield $q$ and volatility $\sigma_{\mathrm{eff}}$:

$$
C(0)=S(0)e^{-qT}N(d_1)-Ke^{-rT}N(d_2),
$$

$$
d_1=\frac{\ln(S(0)/K)+(r-q+\sigma_{\mathrm{eff}}^2/2)T}{\sigma_{\mathrm{eff}}\sqrt{T}},\qquad
d_2=d_1-\sigma_{\mathrm{eff}}\sqrt{T}.
$$

For these parameters, $C(0)=11.1968$.

| Parameter | Value |
| --- | --- |
| Initial price $S(0)$ | 100 |
| Strike $K$ | 100 |
| Maturity $T$ | 1 year |
| Risk-free rate $r$ | 0.05 |
| Dividend yield $q$ | 0.02 |
| Paths in the main table | 10,000 |
| Time steps $M$ | 250 |
| Seed | 145 |

## Pricing methods

$Y$ is the discounted payoff of $S$, and $X$ is the discounted payoff of the auxiliary price $\widetilde{S}$. Both use $e^{-rT}(S(T)-K)^+$. The notebook letters follow that order.

1. **Standard Monte Carlo.** Sample mean of $Y$, standard error, 95% confidence interval, and absolute error against $C(0)$.
2. **Control variate.** $\widetilde{S}$ has constant volatility $\widetilde{\sigma}>0$ and uses the same normal draw as $S$ on every time step. Its known mean is the Black–Scholes price at $\widetilde{\sigma}$. The estimator is

$$
\bar{Y}-\hat{b}\bigl(\bar{X}-\mathbb{E}[X]\bigr),\qquad
b^\star=\frac{\mathrm{Cov}(X,Y)}{\mathrm{Var}(X)}.
$$

$\hat{b}$ is the sample slope from the same simulated pairs. That is what the assignment asks for. Using one sample for $\hat{b}$ and for the price makes the estimator slightly biased; at 10,000 paths that bias is small next to the standard error.

In the base case $\widetilde{\sigma}=\sigma_{\mathrm{eff}}$. The saved run gives $\hat{b}=0.989$, correlation $0.990$, and a variance ratio of $48.4$, matching $1/(1-\rho^2)$. The standard error falls from $0.178$ to $0.026$.

| | Standard Monte Carlo | Control variate |
| --- | ---: | ---: |
| Price | 11.0813 | 11.1926 |
| Standard error | 0.1776 | 0.0255 |
| 95% interval | 10.7332 to 11.4293 | 11.1426 to 11.2426 |
| Absolute error vs $C(0)$ | 0.1156 | 0.0042 |

Freezing $\sigma(t_j)$ on each step replaces $\int\sigma^2$ by a left Riemann sum. For this grid the corresponding Black–Scholes price is about $11.189$, so the time-step gap versus $C(0)$ is about $0.0075$. The control variate removes variance. It does not remove that gap. At 100,000 paths the control-variate error in the notebook is $0.0072$, which is that gap.

Random numbers use `np.random.seed(145)`.

## Numerical experiments

All three are in the notebook, with saved plots and tables.

1. **Paths.** $N$ from 50 to 100,000. Both confidence-interval radii fall like $1/\sqrt{N}$. The control-variate radius stays about 6 to 7 times smaller. With 500 paths it is already tighter than plain Monte Carlo at 10,000 paths.
2. **Auxiliary volatility.** $\widetilde{\sigma}$ from 0.05 to 0.60, at 50,000 paths. The variance reduction is largest near $\sigma_{\mathrm{eff}}$.
3. **Shape of $\sigma(t)$.** Each curve uses its own $\sigma_{\mathrm{eff}}$ as $\widetilde{\sigma}$. The flat curve gives a control-variate radius of 0. Increasing and decreasing term structures reduce the variance about 47 times. A non-monotone curve reduces it about 10 times, and a steep curve about 6 times. The limit is the correlation between $\int\sigma(t)\,dW$ and $W_T$, which equals 1 only when $\sigma$ is constant.

## Repository structure

```
monte-carlo-control-variates/
├── README.md
├── requirements.txt
├── .gitignore
├── notebooks/
│   └── Group_20.ipynb
├── src/                # reusable helper functions
├── tests/              # lightweight unittest checks
├── notes/              # class-aligned derivations/notes
└── figures/            # plots live in the notebook
```

The notebook is the computational deliverable. It runs in Google Colab with NumPy, SciPy, and Matplotlib only, without installing this folder as a package. `src/` and `tests/` now contain minimal reusable helpers and sanity checks.

## Installation

From this directory:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

Open `notebooks/Group_20.ipynb` and run it from the top. The first code cells set the seed, so a full rerun reproduces the saved tables.

## Implementation status

| Piece | Status |
| --- | --- |
| Analytical benchmark | In the notebook. $\sigma_{\mathrm{eff}}=0.2519$, $C(0)=11.1968$ |
| Coupled simulation of $S$ and $\widetilde{S}$ | In the notebook, same normal draw on each step |
| Monte Carlo estimator | In the notebook, with standard error and 95% interval |
| Control-variate estimator | In the notebook. $\hat{b}$ from the same sample |
| Path, $\widetilde{\sigma}$, and $\sigma(t)$ experiments | Run in the notebook. Plots are stored in the file |
| Separate figures exported to `figures/` | Not done |
| `src/` and `tests/` | Basic helpers and sanity tests added |

## References

- Black, F., and Scholes, M. (1973). The pricing of options and corporate liabilities. *Journal of Political Economy*, 81(3), 637–654.
- Merton, R. C. (1973). Theory of rational option pricing. *Bell Journal of Economics and Management Science*, 4(1), 141–183.
- Glasserman, P. (2003). *Monte Carlo Methods in Financial Engineering*. Springer.
