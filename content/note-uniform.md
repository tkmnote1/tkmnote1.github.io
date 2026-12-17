# Uniform convergence and metrics

**Study note · Analysis**

A sequence of functions $f_n:X\to\mathbb R$ converges uniformly to $f$ if for every $\varepsilon>0$ there exists $N$ such that for every $n\ge N$ and every $x\in X$, $|f_n(x)-f(x)|<\varepsilon$.

For bounded functions, this is equivalent to convergence under the supremum metric $d_\infty(f,g)=\sup_{x\in X}|f(x)-g(x)|$.

On $[0,1]$, $f_n(x)=x^n$ converges pointwise to a function equal to zero on $[0,1)$ and one at $1$. The supremum error equals one for every $n$, so convergence is not uniform. This also illustrates why a pointwise limit of continuous functions need not be continuous.
