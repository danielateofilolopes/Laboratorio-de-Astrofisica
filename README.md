# Redshift Drift in LTB Cosmological Models

Research project developed at IAstro on the redshift drift
in inhomogeneous Lemaître–Tolman–Bondi (LTB) cosmological models.

The project is divided into two parts: analytical calculations
in Mathematica, followed by a numerical implementation in Python.

## Part I — Mathematica

`part-1-mathematica/analytical_calculations.nb`

Analytical integration and inversion of the scale factor
solutions, including:

- $R(t) = (3t)^{2/3}$
- A solution involving $\sinh$, obtained from
  $\int \sqrt{3x}/\sqrt{6+x^3}\,dx$

## Part II — Python

`part-2-python/`

Numerical computation of the LTB redshift drift $dz/dt_0$
as a function of redshift $z$, for a GBH model with
$h = 0.65$ and $\Omega_{in} = 0.25$.

- `redshift_drift_original.py` — original code provided for the project
- `redshift_drift_adapted.py` — my adaptation, truncating the data
  to the first 169 points and implementing a manual
  finite-difference derivative
- `numerical_derivative.py` — numerical derivative tests
- `analytical_derivative.py` — analytical derivative tests

The calculation uses NumPy, SciPy (`UnivariateSpline`) and
Matplotlib to differentiate, integrate and plot the redshift drift.

## Tools

Python · NumPy · SciPy · Matplotlib · Mathematica
