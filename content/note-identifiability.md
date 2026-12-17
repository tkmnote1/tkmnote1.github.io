# Identifiability in inverse problems

**Study note · Inverse problems**

A statistical model is identifiable if $P_{\theta_1}=P_{\theta_2}$ implies $\theta_1=\theta_2$. Otherwise distinct parameters can generate the same observation law.

For example, if the only noiseless observation is $y=a+b$, then observing $y$ cannot uniquely determine $(a,b)$. However, the sum is identifiable.

Identifiability differs from stability. An injective forward map may still have an inverse that amplifies small errors. Statistical estimation must account for both properties and the available information.
