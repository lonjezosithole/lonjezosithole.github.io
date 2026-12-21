---
title: Research
pager: false
---

### Job Market Paper

> #### [Multimargin Selection in Leniency Designs](/uploads/JMP.pdf) {#multi-margin-selection-in-leniency-designs}
>
> <details class="paper-abstract">
> <summary>Abstract</summary>
> <p>Leniency designs exploit quasi-random assignment of cases to decision makers with different propensities to assign treatment. When decision makers weight unobserved case characteristics differently, a higher overall treatment rate can mask a lower probability of treating certain case types, with consequences for the interpretation of the IV estimand. I develop a model with finitely many latent regimes, each representing a case type defined by unobserved characteristics that affect both treatment decisions and potential outcomes. Within each regime, I allow treatment propensities to vary across decision makers. When each decision maker&rsquo;s treatment assignment within each regime and covariate cell preserves the marginal distribution of each potential outcome, observed outcome distributions admit a finite mixture representation. I show that pairwise Wald estimands weight regime-specific average treatment effects by each regime&rsquo;s relative contribution to the first stage. Because these weights can be negative, the IV estimand can be negative even when every regime&rsquo;s average treatment effect is positive. When every regime&rsquo;s IV weight is nonnegative, IV using all decision makers is weakly causal with respect to regime-specific average treatment effects even when Imbens&ndash;Angrist monotonicity and average monotonicity fail. I provide conditions for identifying the number of regimes, regime-specific average treatment effects, and IV weights using either parametric restrictions on outcome distributions or auxiliary pretreatment measurements. I also characterize when the weights are nonnegative and when they are constant across decision-maker pairs, and develop pointwise asymptotically valid bootstrap tests of both restrictions for a fixed number of regimes. In an application to Miami-Dade County bail decisions, I find substantial variation across latent case types in the effects of pretrial release on sentence duration.</p>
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
