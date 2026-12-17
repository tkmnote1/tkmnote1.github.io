# Permutation symmetry of a ReLU network

**Study note · Linear algebra / ML**

Let $f(x)=W_2\sigma(W_1x+b_1)+b_2$, where $\sigma$ acts coordinatewise. Let $P$ be a hidden-unit permutation matrix. Define $W'_1=PW_1$, $b'_1=Pb_1$ and $W'_2=W_2P^{-1}$.

Since $\sigma(Pz)=P\sigma(z)$,

$$\begin{aligned} f'(x)&=W_2P^{-1}\sigma(P(W_1x+b_1))+b_2\\ &=W_2P^{-1}P\sigma(W_1x+b_1)+b_2\\ &=f(x).\end{aligned}$$

Thus permuting hidden neurons and adjusting adjacent weights consistently preserves the represented function. The result does not imply that a model reading serialized weights is invariant to their order.

**Exercise.** Show that composing two such transformations corresponds to multiplying their permutation matrices.
