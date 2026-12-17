# Weight-space reasoning and neural-network symmetry

**Status:** Active research · Protocol development

## Motivation

A neural network can implement the same function under several parameter representations. If a reasoning model responds differently to equivalent representations, its predictions may depend on incidental ordering rather than functional properties.

## Research question

Can measurements of sensitivity to hidden-neuron permutations help predict when symmetry-aware aggregation improves probabilistic reasoning about networks?

## Mathematical perspective

For a one-hidden-layer MLP, write

$$f(x)=W_2\,\sigma(W_1x+b_1)+b_2.$$

For a permutation matrix $P$, the transformed parameters are $PW_1$, $Pb_1$ and $W_2P^{-1}$. For a componentwise activation, the function is unchanged. This motivates treating equivalent representations as elements of an orbit.

## Approach

Compare prediction aggregation across equivalent representations with a repeated-prediction baseline under matched inference budgets. Use disjoint evaluation sets and probabilistic scoring rules. Document uncertainty and the limits of generalization.

## Evidence and next steps

The mathematical symmetry is a property of the network architecture. The proposed empirical relationship remains a hypothesis. A pilot protocol has been developed; completed LLM experiments and measured gains have not been verified for this website. Next steps include implementing checks, locking the execution configuration, and evaluating the pilot.

Detailed unpublished protocols, manuscripts, and results are withheld pending review.
