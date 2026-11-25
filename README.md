# Monte Carlo Option Pricing with Time-Dependent Volatility and Control Variates

Educational project on risk-neutral pricing of a European call when volatility is a deterministic function of time. The computational goal is to compare plain Monte Carlo with a control-variate estimator and to check both against a Black–Scholes benchmark.

This repository is a personal learning record for Bocconi course 21040. It is not a published research paper. No numerical experiment has been run here yet, so no speedup or accuracy claim is made.

Check the course rules before publishing assignment work in a public repository.

## Overview

The call depends on the underlying only through its value at maturity. With deterministic volatility, that terminal value is lognormal, and the price is the Black–Scholes call evaluated at the root-mean-square volatility over \([0,T]\).

A second call, on an auxiliary geometric Brownian motion with constant volatility and the same Brownian motion, has a known price. It is used as a control variate. It is not a hedge and it does not change the value of the target option.

## Mathematical model

\[
\frac{dS_t}{S_t}=(r-q)\,dt+\sigma(t)\,dW_t^Q,
\]

with \(\sigma(t)>0\) deterministic. The effective volatility used in the benchmark is

\[
\sigma_{\mathrm{eff}}=\sqrt{\frac{1}{T}\int_0^T\sigma^2(t)\,dt}.
\]

The benchmark is the Black–Scholes call with continuous dividend yield \(q\) and volatility \(\sigma_{\mathrm{eff}}\):

\[
C_0=S_0e^{-qT}N(d_1)-Ke^{-rT}N(d_2),
\]

\[
d_1=\frac{\ln(S_0/K)+(r-q+\sigma_{\mathrm{eff}}^2/2)T}{\sigma_{\mathrm{eff}}\sqrt{T}},\qquad
d_2=d_1-\sigma_{\mathrm{eff}}\sqrt{T}.
\]

Preliminary parameter choices, not yet coded:

| Parameter | Value |
| --- | --- |
| Initial price \(S_0\) | 100 |
| Strike \(K\) | 100 |
| Maturity \(T\) | 1 year |
| Risk-free rate \(r\) | 0.03 |
| Dividend yield \(q\) | 0.01 |
| Paths \(N\) | 100,000 |
| Time steps \(M\) | 252 |

The planned volatility is piecewise linear and increases from 15% to 35%. The knots are not fixed in code yet. The integral of \(\sigma^2\) on each linear piece should be computed in closed form so the benchmark does not add quadrature error.

## Pricing methods

Both estimators use the discounted payoff \(e^{-rT}(S_T-K)^+\).

1. **Standard Monte Carlo.** Sample mean, standard error, 95% confidence interval, and absolute error against the Black–Scholes benchmark.
2. **Control variate.** An auxiliary price \(\widetilde S\) has constant volatility \(\widetilde\sigma>0\) and is driven by the same Brownian increments as \(S\). Its discounted call payoff is \(Y\), with known mean \(\mathbb E[Y]\) from Black–Scholes. The estimator is

\[
\bar X-\hat\beta\,(\bar Y-\mathbb E[Y]),\qquad
\beta^\star=\frac{\mathrm{Cov}(X,Y)}{\mathrm{Var}(Y)}.
\]

\(\beta^\star\) is the population coefficient. A finite sample only estimates it. The planned implementation estimates \(\hat\beta\) on an independent pilot sample, then prices on a fresh sample, so the pricing sample does not also choose the coefficient.

\(\widetilde\sigma\) changes how tightly \(Y\) tracks \(X\). The true target price stays the Black–Scholes price at \(\sigma_{\mathrm{eff}}\).

The time discretization of \(\sigma(t)\) introduces a bias. The number of paths controls the sampling error. Those two errors will be measured separately.

Random numbers will use `numpy.random.default_rng` with fixed seeds.

## Numerical experiments

Planned only. None of these have been executed in this repository.

1. Convergence of both estimators as the number of paths increases.
2. Standard errors, confidence intervals, and absolute pricing errors.
3. Variance reduction of the control variate relative to plain Monte Carlo.
4. Sensitivity to the auxiliary volatility \(\widetilde\sigma\).
5. Sensitivity to the shape of \(\sigma(t)\).

## Repository structure

```
monte-carlo-control-variates/
├── README.md
├── requirements.txt
├── .gitignore
├── notebooks/          # Colab notebook will go here
├── src/                # local functions, not written yet
├── tests/              # unittest modules, not written yet
└── figures/            # plots saved from later experiments
```

Intended modules, still empty:

- `notebooks/option_pricing_control_variates.ipynb`
- `src/models.py`
- `src/pricing.py`
- `src/simulation.py`
- `tests/test_pricing.py`

The notebook is the submission artifact. It should run in Google Colab with NumPy, SciPy, and Matplotlib only, without installing this folder as a package. Local modules are for tests and for reading the code outside Colab.

## Installation

From this directory:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS or Linux, activate with `source .venv/bin/activate`.

There is no notebook in the workspace yet, so there is no launch command to document. Dependencies were not executed against project code, and versions are not pinned.

## Implementation status

| Piece | Status |
| --- | --- |
| Analytical benchmark | Not implemented |
| Coupled simulation of \(S\) and \(\widetilde S\) | Not implemented |
| Monte Carlo estimator | Not implemented |
| Control-variate estimator | Not implemented |
| Experiments and figures | Not run |
| Tests | Not written |
| Notebook in this repository | Not present |

## Implementation checklist

Work in this order. Each step should be explainable and testable before the next one starts.

1. **Black–Scholes call and \(\sigma_{\mathrm{eff}}\).** Closed-form integral of a piecewise-linear \(\sigma^2\), then the dividend Black–Scholes formula. Check the constant-volatility case, where \(\sigma_{\mathrm{eff}}\) equals that constant.
2. **Coupled discretization.** Log-Euler steps for \(S\) and \(\widetilde S\) that consume the same normal draws. Constant \(\sigma(t)\) must reproduce a geometric Brownian motion, including an exact match of the auxiliary law for every number of steps.
3. **Plain Monte Carlo.** Discounted sample mean, standard error, and 95% interval. On a flat volatility, the interval should cover the benchmark at a large path count.
4. **Control variate.** Pilot estimate of \(\beta\), then an independent pricing sample. With \(\widetilde\sigma=\sigma\) and flat volatility, the control residuals should collapse.
5. **Experiments.** Path convergence, time-step bias at a large path count, then the \(\widetilde\sigma\) and \(\sigma(t)\) comparisons. Report variance-reduction factors from standard errors, not from a single price difference.
6. **Notebook write-up.** Move the tested functions into the Colab sections: model, benchmark, simulation, estimators, experiments, validation.

## References

- Black, F., and Scholes, M. (1973). The pricing of options and corporate liabilities. *Journal of Political Economy*, 81(3), 637–654.
- Merton, R. C. (1973). Theory of rational option pricing. *Bell Journal of Economics and Management Science*, 4(1), 141–183.
- Glasserman, P. (2003). *Monte Carlo Methods in Financial Engineering*. Springer.
