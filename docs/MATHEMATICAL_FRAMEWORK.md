# Mathematical framework (provisional)

## 1. Objects and contexts

For a cellular context (c), represent a regulatory system as a directed, possibly signed and weighted graph:

\[
\mathcal G_c=(V,E_c,W_c).
\]

Nodes may represent candidate cis-regulatory elements, promoters, genes, transcripts, or regulatory factors. Edges represent hypothesized regulatory dependencies. Edge existence and weight are uncertain and may vary by context.

The graph is a model object, not a claim that every inferred edge is a direct molecular interaction.

## 2. Latent regulatory state

Let (z_i(t,c)) denote a latent regulatory state for element or node (i), scaled to a constrained interval where appropriate. It is not identical to chromatin accessibility, RNA abundance, or any single assay.

A candidate continuous-time stochastic state-space model is:

\[
d\mathbf z_c(t)=
\left[-\mathbf\Lambda_c\mathbf z_c(t)
+\mathbf W_c\phi(\mathbf z_c(t))
+\mathbf B_c\mathbf u_c(t)\right]dt
+\mathbf\Sigma_c d\mathbf B_t.
\]

Here:

- \(\mathbf\Lambda_c\): decay or persistence parameters;
- \(\mathbf W_c\): context-dependent interaction matrix;
- \(\phi\): specified nonlinear response function, potentially applied elementwise;
- \(\mathbf u_c(t)\): measured or modeled external inputs;
- \(\mathbf B_c\): input coupling;
- \(\mathbf\Sigma_c\): process-noise scale;
- \(\mathbf B_t\): Brownian motion.

This is a candidate model family. Discrete-time formulations may be preferable for sparse, irregularly sampled assays. The chosen formulation must match the temporal resolution and data-generating assumptions.

## 3. Context hierarchy

To avoid fitting unrelated networks independently, a hierarchical decomposition may be used:

\[
\mathbf W_c=\mathbf W_0+\mathbf\Delta_c,
\]

where \(\mathbf W_0\) is a shared component and \(\mathbf\Delta_c\) captures context-specific deviations. Regularization or structured priors should constrain the deviations and prevent overfitting when context sample sizes are small.

## 4. Assay-specific observation model

For assay (a), node (i), and context (c):

\[
y_{i,a,c}\sim p_a\left(y\mid h_a(z_i,c),\theta_a\right).
\]

The likelihood (p_a), link function (h_a), and parameters \(\theta_a\) are assay-specific. Count assays may require count likelihoods and library-size offsets; continuous measurements may require suitable continuous distributions; binary calls may require a detection model. Missing measurements are not zero observations.

Batch, depth, mappability, genomic covariates, and biosample metadata should be represented where justified.

## 5. Conditional information

A candidate measure of incremental predictive information is:

\[
I_i(c)=I(Z_i;Y_{\mathrm{downstream}}\mid\mathbf Z_{-i},C=c).
\]

This quantifies conditional statistical information under the fitted joint distribution. It does **not** establish causality. It may be biased by latent confounding, finite samples, model misspecification, and correlated predictors. Estimation should include uncertainty and suitable null/permutation controls.

For a set of elements (S), compare joint information with marginal contributions. A claim of synergy requires a carefully defined interaction-information or predictive comparison; the inequality

\[
I(Z_S;Y)>\sum_{i\in S}I(Z_i;Y)
\]

is not a universal identity and must not be assumed. Redundancy, synergy, and unique information should be distinguished where estimable.

## 6. Local network influence

At a stable operating point \(\mathbf z_c^\ast\), define the Jacobian:

\[
\mathbf J_c=-\mathbf\Lambda_c+
\mathbf W_c\operatorname{diag}(\phi'(\mathbf z_c^\ast)).
\]

For a small perturbation \(\delta_i\) at node (i), a local steady-state approximation is:

\[
\Delta\mathbf z_c\approx-\mathbf J_c^{-1}\mathbf e_i\delta_i.
\]

This requires a locally stable, invertible Jacobian and a sufficiently small perturbation. Where these conditions fail, use finite perturbation simulations and report the regime. Predicted propagation is not causal evidence until tested against interventions.

## 7. Evolutionary evidence

Let \(E_i\) summarize evolutionary evidence, including conservation, substitution patterns, alignment quality, and conservation of regulatory architecture. It may inform a prior:

\[
p(\text{regulatory parameters}_i\mid E_i),
\]

but must not determine function by itself. Rapidly evolving regulatory elements can be functional; conserved sequence can have functions other than the modeled regulatory role. Alignment uncertainty and phylogenetic dependence must be accounted for.

## 8. Multi-dimensional region profile

For region (i) and context (c), report:

\[
\mathcal R_i(c)=
\left[P_i(c),I_i(c),N_i(c),E_i,U_i(c)\right],
\]

where:

- (P_i(c)): inferred activity/state evidence;
- (I_i(c)): conditional information contribution;
- (N_i(c)): modeled network influence;
- (E_i): evolutionary evidence;
- (U_i(c)): uncertainty and evidence adequacy.

Do not collapse these into one opaque score in the initial paper. Any composite score must have a prespecified purpose, normalization, calibration, and sensitivity analysis.

## 9. Identifiability and estimation

Latent states and network parameters are not uniquely identifiable without constraints. Candidate constraints include sparse or structured connectivity, scale conventions, hierarchical shrinkage, assay calibration, and explicit priors. The implementation must test parameter recovery under synthetic ground-truth systems and report which parameters are not recoverable.

Posterior or sampling-based uncertainty is preferred where computationally feasible. Regularized approximations may be used if calibration is demonstrated. Point estimates alone are insufficient for discovery claims.

## 10. Required null models

At minimum evaluate: shuffled labels, degree-preserving network rewiring, matched genomic controls, context permutation, assay-missingness controls, and sequence/feature controls that preserve relevant nuisance properties. Control for GC content, repeats, mappability, region length, and distance to transcription start sites where relevant.
