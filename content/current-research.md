# Current research

**Weight-space reasoning · Active research · Protocol development**

My current focus is whether the response of a reasoning model to functionally equivalent neural-network parameters can inform the design of reliable aggregation methods.

## Scientific question

Can sensitivity to symmetry-related parameter representations predict when symmetry-aware aggregation improves probabilistic predictions relative to repeated inference with a matched budget?

## Why this matters

A network's represented function can be invariant to hidden-neuron permutations even when a model reading its parameters is not. This gap makes it important to distinguish mathematical invariance from the behavior of a reasoning system.

## Evidence and hypotheses

- **Established mathematical fact:** componentwise activations commute with neuron permutations, preserving the network function when adjacent weights are transformed consistently.
- **Research hypothesis:** variation across equivalent representations can be informative about the benefit of aggregation.
- **Not yet verified for this public site:** experimental effect sizes, generalization, confidence intervals and completed LLM evaluations.

## Evaluation principles

Use disjoint calibration and evaluation sets, compare matched inference budgets, specify a scoring rule in advance and report uncertainty. Record implementation and evaluation choices before drawing conclusions.

## Next milestone

Complete reproducible offline checks and review the execution configuration. Release code and results only after verification and author approval.

[Project details](weight-space.html) · [Research roadmap](roadmap.html) · [Research timeline](timeline.html)
