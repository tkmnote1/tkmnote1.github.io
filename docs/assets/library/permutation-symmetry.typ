#set page(paper: "a4", margin: 2.5cm)
#set text(size: 11pt)
= Permutation symmetry of a ReLU network
_Tuấn Khương — Expository study note_

Consider a network with one hidden layer,
$ f(x) = W_2 sigma(W_1 x + b_1) + b_2. $
Let $P$ be a permutation matrix and let $sigma$ act componentwise. Define
$ W_1' = P W_1, quad b_1' = P b_1, quad W_2' = W_2 P^(-1). $
Because $sigma(P z) = P sigma(z)$, the transformed network satisfies
$ f'(x) = W_2 P^(-1) P sigma(W_1 x + b_1) + b_2 = f(x). $
Thus consistent hidden-neuron permutations preserve the represented function.

== Scope
This is an architectural identity. It does not imply that a reasoning model reading serialized parameters is invariant to the same permutations.
