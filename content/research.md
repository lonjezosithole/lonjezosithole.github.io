---
title: Research
pager: false
---

### Job Market Paper

> #### [Multimargin Selection in Leniency Designs](/uploads/JMP.pdf) {#multi-margin-selection-in-leniency-designs}
>
> <details class="paper-abstract">
> <summary>Abstract</summary>
> <p>Leniency designs exploit quasi-random assignment of cases to decisionmakers with different propensities to assign treatment. Under a standard monotonicity assumption, all cases treated by the stricter decisionmaker are also treated by the more lenient decisionmaker. If cases vary along unobserved dimensions and decisionmakers weight these dimensions differently, the uniform ranking of decisionmakers by leniency across cases implied by this condition may no longer be possible. This paper develops a model for leniency designs that explicitly accounts for this unobserved case heterogeneity and formalizes its consequences for the interpretation of the IV estimand. I model the unobserved case characteristics that simultaneously affect treatment assignment and potential outcomes as finitely many latent regimes or case types, leaving residual unobserved heterogeneity in treatment decisions within type unrestricted. Under the assumption that treatment assignment within type preserves the marginal distribution of each potential outcome, the IV estimand decomposes as a weighted sum of average treatment effects across the latent regimes, where the weights are each regime&rsquo;s relative contribution to the aggregate first stage. If any weight is negative, the IV estimand loses its weakly causal interpretation. When the weights are nonnegative, the IV estimand retains its causal interpretation even when Imbens&ndash;Angrist monotonicity and average monotonicity fail. I provide conditions for identifying the number of regimes, regime-specific average treatment effects and IV weights. In an application to Miami-Dade County bail decisions, I find substantial variation across latent case types in the effects of pretrial release on sentence duration.</p>
> </details>

### Other Working Papers {#working-papers}

> #### [A Locally Robust Semiparametric Approach to Examiner IV Designs](/uploads/Examiner_IV.pdf) {#a-locally-robust-semiparametric-approach-to-examiner-iv-designs}
>
> **Status:** Reject and Resubmit, Journal of Econometrics
>
> **Award:** 2024 Outstanding Third Year Paper Prize
>
> [arXiv version](https://arxiv.org/abs/2404.19144)
>
> <details class="paper-abstract">
> <summary>Abstract</summary>
> <p>Examiner IV designs exploit quasi-random assignment of cases to decision makers who differ in their propensity to treat. When assignment is random only after conditioning on many or continuous covariates, it is often impractical to saturate the first stage. Omitting interactions between examiners and covariates from a linear first stage, on the other hand, can change the IV estimand. While one can instead estimate treatment propensities flexibly, plugging these estimates directly into the IV moment can introduce first-order bias. I propose a locally robust semiparametric estimator for the oracle examiner IV ratio, where the instrument is the difference between treatment regressions with and without examiner identity. Under the usual IV conditions and average monotonicity, this ratio is a nonnegatively weighted average of treatment effects. The estimator comes from a Neyman orthogonal score whose Riesz representers depend on four conditional expectations of treatment and outcome. Because these representers are affine in the target parameter, the estimating equation has a closed-form solution as a ratio. Double cross-fitting breaks correlation between estimation errors in the instrument and its representers. For i.i.d. observations from a fixed distribution, I give conditions under which the estimator is asymptotically normal and semiparametrically efficient. With series least squares, I show that double cross-fitting relaxes the sufficient condition on the number of regressors, including examiner indicators, from <em>o</em>(&radic;<em>n</em>) with ordinary cross-fitting to <em>o</em>(<em>n</em>) under suitable design and approximation conditions. I study the estimator&rsquo;s finite-sample behavior in Monte Carlo simulations and apply it to US patent examiners.</p>
> </details>

> #### [Nonparametric Testability of Slutsky Symmetry](https://arxiv.org/abs/2505.05603) {#nonparametric-testability-of-slutsky-symmetry}
>
> **Status:** Submitted
>
> **Coauthor:** Florian Gunsilius
>
> <details class="paper-abstract">
> <summary>Abstract</summary>
> <p>Economic theory implies strong limitations on what types of consumption behavior are considered rational. Rationality implies that the Slutsky matrix, which captures the substitution effects of compensated price changes on demand for different goods, is symmetric and negative semi-definite. While empirically informed versions of negative semi-definiteness have been shown to be nonparametrically testable, the analogous question for Slutsky symmetry has remained open. Recently, it has even been shown that the symmetry condition is not testable via the average Slutsky matrix, prompting conjectures about its non-testability. We settle this question by deriving nonparametric conditional quantile restrictions on observable data that permit construction of a fully nonparametric test for Slutsky symmetry in an empirical setting with individual heterogeneity and endogeneity. The theoretical contribution is a multivariate generalization of identification results for partial effects in nonseparable models without monotonicity, which is of independent interest. This result has implications for different areas in econometric theory, including nonparametric welfare analysis with individual heterogeneity for which, in the case of more than two goods, the symmetry condition introduces a nonlinear correction factor.</p>
> </details>

> #### Anatomy of the First Stage with Ordered Treatments
>
> **Status:** Draft Coming Soon
>
> <details class="paper-abstract">
> <summary>Abstract</summary>
> <p>A binary instrument can move different people across different thresholds of an ordered treatment. Under instrument independence and monotonicity, the treatment distributions observed under the two instrument values identify the proportion crossing each threshold, the first stage at that threshold. If, conditional on baseline covariates, every treatment level occurs under both instrument values and every first stage is positive, I show that any identified linear function of treatment changes is a linear combination of these first stages. Thus, with at least three treatment levels, neither the overlap between crossing populations nor the proportion whose treatment changes is identified. Observing only broad ordered categories limits identification: in general, only first stages at thresholds separating the categories remain identified. The unobserved first stages cannot vary independently, because a person moving between two treatment levels crosses every threshold in between. I use this restriction to derive closed-form sharp bounds on every linear combination of the unobserved first stages, thereby characterizing their joint identified set. If the instrument affects outcomes only through the ordered treatment, this set bounds the weights on causal responses at each treatment increment in the Wald estimand based on the original treatment levels. For finitely many prespecified bounds on linear combinations of first stages, I construct simultaneous confidence intervals valid even at category probabilities where the bounds are nondifferentiable. In an application to Project STAR, the estimated upper bound on the fourth-year weight is 0.27 using only an indicator for any small-class participation, compared with 0.53 from separate first-stage bounds.</p>
> </details>

### Work in Progress

> #### Semisupervised Causal Inference with Unstructured Data
>
> **Status:** Work in Progress
