# Minimax risk and lower bounds

**Study note · Statistical inference**

For a family of distributions $\{P_\theta:\theta\in\Theta\}$ and loss $L$, define

$$R_n^*=\inf_{\widehat\theta}\sup_{\theta\in\Theta}\mathbb E_\theta L(\widehat\theta,\theta).$$

An upper bound demonstrates that some estimator achieves a stated worst-case risk. A lower bound shows that no estimator can guarantee a smaller worst-case risk under the same model and loss.

A standard two-point argument chooses separated parameters whose observation distributions are difficult to distinguish. Any sufficiently accurate estimator would yield a test distinguishing them, so a testing lower bound implies an estimation lower bound.

Matching upper and lower bounds, up to constants, can establish a minimax rate. A lower bound alone does not prove that a proposed estimator is optimal.
