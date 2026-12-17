# Orbit averaging and invariance

**Study note · Mathematical machine learning**

Let a finite group $G$ act on a set $X$. For a scalar function $h:X\to\mathbb R$, define the group average

$$\overline h(x)=\frac1{|G|}\sum_{g\in G}h(g\cdot x).$$

## Invariance

For any $a\in G$,

$$\overline h(a\cdot x)=\frac1{|G|}\sum_{g\in G}h((ga)\cdot x)=\overline h(x).$$

The last equality follows because right multiplication by $a$ is a bijection of $G$. Thus the full group average is invariant under the group action.

## Connection to learning

Neuron permutations form a finite symmetry group for a standard MLP with consistently transformed adjacent weights. Averaging scalar predictions over all permutations gives an invariant function of parameters. A finite random sample of permutations need not be exactly invariant for a particular sample. Invariance alone also does not guarantee improved prediction quality relative to another aggregation method.
