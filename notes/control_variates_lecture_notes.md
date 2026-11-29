# Control Variates (Class Context)

Target quantity:

$$
\theta=\mathbb{E}[Y].
$$

Control variate setup with known $\mathbb{E}[X]$:

$$
Y_i(b)=Y_i-b\,(X_i-\mathbb{E}[X]),\qquad
\hat\theta_n(b)=\frac{1}{n}\sum_{i=1}^n Y_i(b).
$$

For fixed $b$, $\hat\theta_n(b)$ is unbiased:

$$
\mathbb{E}[\hat\theta_n(b)]=\mathbb{E}[Y].
$$

Variance of one adjusted sample:

$$
\mathrm{Var}(Y_i(b))=\sigma_Y^2+b^2\sigma_X^2-2b\,\mathrm{Cov}(X,Y).
$$

Optimal coefficient:

$$
b^*=\frac{\mathrm{Cov}(X,Y)}{\mathrm{Var}(X)}.
$$

Minimum variance:

$$
\mathrm{Var}(Y_i(b^*))=\sigma_Y^2(1-\rho_{XY}^2).
$$

So the method helps whenever $|\rho_{XY}|>0$, and improves as correlation magnitude increases.

In practice:

$$
\hat b=\frac{\sum_i (X_i-\bar X)(Y_i-\bar Y)}{\sum_i (X_i-\bar X)^2}
$$

is used (OLS slope). Using $\hat b$ from the same sample introduces a small finite-sample bias. A two-stage variant estimates $\hat b$ on a pilot sample, then prices on an independent sample.
