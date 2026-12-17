# Bias–variance decomposition

**Study note · Statistical learning**

Let $T$ be a real-valued random estimator of a scalar parameter $\theta$, with finite second moment. Under squared error,

$$\mathbb E[(T-\theta)^2]=\operatorname{Var}(T)+(\mathbb E[T]-\theta)^2.$$

## Derivation

Write $T-\theta=(T-\mathbb E[T])+(\mathbb E[T]-\theta)$. Expanding the square and taking expectations makes the cross term vanish since $\mathbb E[T-\mathbb E[T]]=0$. The first term is variance and the second is squared bias.

## Interpretation

This decomposition describes estimation error at a fixed parameter under the stated distribution. It does not imply that reducing variance always reduces total risk: a method may introduce bias. In a predictive setting one must also account for the observation model and, where relevant, irreducible noise.
