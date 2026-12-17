# Statistical inverse problems

**Status:** Developing research direction

## Motivation

An inverse problem asks what can be learned about a latent object from its observable consequences. In the presence of noise or non-identifiability, even an optimal algorithm can have unavoidable error.

## Mathematical framework

A generic observation model is $Y=\mathcal A(\theta)+\varepsilon$, where $\theta$ is unknown and $\mathcal A$ is the forward operator. For a parameter class $\Theta$ and loss $L$, the minimax risk is

$$R^*=\inf_{\widehat\theta}\sup_{\theta\in\Theta}\mathbb E_\theta L(\widehat\theta,\theta).$$

A lower bound constrains every estimator under the stated assumptions; an upper bound is established by constructing and analyzing a particular estimator.

## Research agenda

Study identifiability, stability, information-theoretic lower bounds, and the conditions under which matching upper bounds can be derived. Explore connections to inverse games.

No theorem of my own or manuscript status is asserted here. Specific claims and drafts will be added after review.
