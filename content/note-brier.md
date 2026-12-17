# Brier score and probabilistic predictions

**Study note · Probability / ML**

For a binary outcome $Y\in\{0,1\}$ and a predicted probability $p\in[0,1]$, the Brier loss is $L(p,Y)=(p-Y)^2$.

If $q=\Pr(Y=1)$, then

$$\mathbb E L(p,Y)=(p-q)^2+q(1-q).$$

The expectation is minimized at $p=q$, so the score is strictly proper for binary probability forecasts.

For probabilities $p_1,\ldots,p_K$ and their arithmetic mean $\bar p$, the exact identity

$$\frac1K\sum_{k=1}^K(p_k-y)^2=(\bar p-y)^2+\frac1K\sum_{k=1}^K(p_k-\bar p)^2$$

shows that averaging improves or matches the mean individual Brier loss for the same outcome. This does not imply that one aggregation scheme necessarily beats a different aggregation baseline.
