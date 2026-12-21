# Review of references R14 and R15

[QME Exploration](../README.md)  /  [Research](SYNTHESIS.md)  ·  [Simulator design](DESIGN.md)  ·  [Source guide](SOURCES.md)

See also the [independent derivation of the wave coupling sign](SYNTHESIS.md#can-the-wave-model-support-stable-amplitudes). The stability result below applies to the printed equations.

All 10 pages of R14 and all 11 pages of R15 were read. The equations discussed below, R14's tables and R15's numerical estimate were also checked against rendered PDF pages.

**Finding.** both additions are useful to the research record. R14 makes the astronomical construction auditable, while R15 states a proposed action-quantization argument explicitly. Neither currently supplies a sound foundation for claiming an orbital law or a derivation of Planck's constant. The reasons below are specific mathematical and modelling issues, separate from the experimental evidence for the argumental pendulum.

Page numbers mean PDF pages. Calculations labelled **derived here** are our checks, not results attributed to the authors. This is a targeted audit, not a review of every work in either bibliography.

## R14: identification and contribution

[V. N. Damgov and D. B. Douboshinsky, *The wave nature and dynamical quantization of the solar system*][R14], **Earth, Moon, and Planets** 56(3), 233–242, March 1992. Received 27 September 1991. The [publisher record](https://link.springer.com/article/10.1007/BF00116289) confirms DOI **10.1007/BF00116289**.

The authors call this a heuristic model. A wave-driven, damped harmonic oscillator leads to averaged amplitude–phase equations, then to candidate amplitudes at extrema of a Bessel function. Earth is assigned the fifth extremum of order eight; other solar-system distances are assigned different extrema at that same order. Satellite and ring sequences use the first extremum of different orders and a selected normalization. See pp. 3–8, equations (1)–(11), Tables I and II.

This is a complete published paper with two tables. It is related to [the Russian manuscript R05][R05], but its title, coauthor and contents differ. It does not restore R05's missing Tables 1–6, figure, bibliography or blank equations.

### Reproducing Table I

**Derived here:** compute the positive roots z_(8,i) of J'_8(z)=0 in ascending order and evaluate z_(8,i)/z_(8,5), exactly as equation (11) specifies. The fifth root is approximately 24.5871974863.

| Body, using the paper's historical list | Extremum index | Distance reported as observed, AU | Paper's computed distance, AU | Recomputed from eq. (11), AU |
|---|---:|---:|---:|---:|
| Mercury | 1 | 0.39 | 0.392 | 0.392376 |
| Venus | 3 | 0.72 | 0.723 | 0.722897 |
| Earth | 5 | 1.00 | 1.000 | 1.000000 |
| Mars | 9 | 1.52 | 1.530 | 1.530068 |
| Asteroids | 19 | 2.78 | 2.824 | 2.823972 |
| Jupiter | 37 | 5.20 | 5.132 | 5.132446 |
| Saturn | 71 | 9.55 | 9.474 | 9.481535 |
| “Chiton (Collwell's object),” as printed | 104 | 13.71 | 13.689 | 13.699800 |
| Uranus | 147 | 19.18 | 19.180 | 19.195181 |
| Neptune | 232 | 30.03 | 30.035 | 30.056938 |
| Pluto | 307 | 39.67 | 39.598 | 39.640382 |

The first six calculated rows agree to the printed rounding. Several later rows do not. The paper does not specify a numerical approximation that explains those differences. Record them rather than silently replacing either the formula or the original table.

The comparison uses the paper's historical measurements, not a current ephemeris. It is neither a modern fit nor an assessment of observational uncertainty. Table II also contains at least one internal normalization discrepancy: its Oberon and Umbriel distances give 3.919/1.786 = 2.194289, whereas the normalized observed entry is 2.104. A complete modern satellite/ring-data audit remains future work.

Good distance agreement is not by itself predictive evidence. The indices include 147, 232 and 307, without an independently derived occupancy rule explaining the skipped extrema. At large index the spacing approaches

$$
\Delta a \simeq \frac{\pi}{z_{8,5}}\mathrm{AU}
\simeq 0.127774\mathrm{AU}.
$$

Thus a sufficiently distant arbitrary distance can have a close relative match to this dense sequence. A meaningful test must fix the index-selection rule in advance, account for normalization and unused modes, and compare against chance matches and data not used to construct the rule. No statistical significance is established here.

### A stability inconsistency in the printed equations

R14 p. 4 gives, using C for its drive coefficient eE_x and taking C in acceleration units,

$$
f(a,\alpha)=-\beta a+\frac{CN}{ka\omega}J_N(ka)\sin(N\alpha),
$$

$$
g(a,\alpha)=\frac{\omega_0^2-\omega^2}{2\omega}
-\frac{C}{a\omega}J'_N(ka)\cos(N\alpha).
$$

At exact resonance, g=0 requires the **product** J'_N(ka) cos(Nα) to vanish. The page states both factors as zero, although either factor suffices for the phase equation; the amplitude equation must still be satisfied.

More seriously, **direct differentiation of the equations as printed** gives, at a fixed point with J'_N(ka)=0,

$$
\operatorname{tr}M=-2\beta,\qquad
\det M=\frac{C^2N^2}{a^2\omega^2}
J_N(ka)J''_N(ka)\cos^2(N\alpha).
$$

At the positive extrema used here, z=ka>N. Bessel's equation gives

$$
J''_N(z)=\left(\frac{N^2}{z^2}-1\right)J_N(z),
$$

so this determinant is negative when cos(Nα) is nonzero. Such a fixed point is a saddle in the printed averaged system, rather than an attracting state. If cos(Nα)=0 too, the linear determinant vanishes and the stated strict negative-real-part criterion is not satisfied; a separate nonlinear analysis would be needed.

For a numerical example, set N=8, k=ω=ω₀=C=1, a=z_(8,1)≈9.647422, α=π/48, and choose β≈0.01394095 from f=0. The eigenvalues computed directly from equation (4) are approximately **−0.144881 and +0.116999**. Finite differences independently confirm the analytic Jacobian. Also, the printed f_α g_a term in equation (8) contains cos³(Nα); differentiating equation (4) gives cos²(Nα).

These are inconsistencies within the printed mathematical argument. They may involve sign or typesetting errors. They do **not** establish that every correctly derived wave-coupled model is unstable. The repair is to derive the averaged equations afresh from the original force, with explicit phase conventions, and compare with the full dynamics and the earlier brothers' wave paper [R06][R06]. Do not silently change a sign and present the repaired equation as the source's result.

### The physical mapping still needs a model

R14 starts from a harmonic restoring force and an electromagnetic wave acting on a charge. Equations (1)–(2) omit an explicit mass normalization although e is described as charge. A dimensional implementation must specify charge-to-mass ratio. A wave along X also needs a physically permitted X-directed electric component; a vacuum transverse plane wave cannot supply it as assumed without further geometry or a different field mode.

A gravitational planetary orbit is not automatically the same system as a linearly restored charge. A physical extension needs a gravitational equation, a measurable perturbing field, its dispersion, the coupling strength and the exchange of energy and angular momentum.

On p. 7 the paper assigns N=ν/ω_i=8 to all planets. If ν means one common drive frequency, this implies identical orbital frequencies. If different local frequencies are intended, their spatial dependence and relation to the wave number used in equation (11) must be specified. The printed distance rule alone does not resolve this issue.

## R15: identification and useful questions

[Danil Doubochinski, *Law of the Emergence of Action Quanta: The Quantum of Argumental Interaction*][R15]. **11-page manuscript**, attributed to an independent researcher, with DOI **10.5281/zenodo.22216178** printed on p. 1. A precise deposit date and peer-review status were not independently established in this review.

It develops wave modulation, a proposed connection to Planck's constant, energy exchange per cycle and collective pendulum feedback. The Jacobi–Anger identity on p. 3 is a valid starting point for a wave model. The proposed ensemble questions on pp. 6–8 are relevant to future common-source experiments. These useful directions do not establish the manuscript's stronger theorem claims.

### Dimensions and the definition of action

On p. 3, equations (2.1)–(2.2) define D=ml, with m described as mass and l as trajectory length, and then W=D²/(2m).

**Derived here:** ml has units kg·m, whereas action has units kg·m²/s. The second expression has units kg·m², not energy. If D were momentum, W=D²/(2m) would have energy units, but momentum is not action and D=ml would still not supply it.

A physically defined action integral, such as

$$
\mathcal A=\oint p\,dq,
$$

must replace the ambiguous quantity before an action-quantization claim can be tested.

### Phase-space area and amplitude scaling

Equations (3.1)–(3.4), p. 4, correctly give an ellipse with area

$$
s_n=\pi mA_n^2\omega.
$$

For the harmonic oscillator specified there, however,

$$
E_n=\frac12m\omega^2A_n^2
=\frac{\omega s_n}{2\pi}.
$$

Equation (3.5), E_n=ωs_n, is missing the factor 1/(2π). The reduced action is I_n=s_n/(2π), for which E_n=ωI_n.

The same page assumes A_n=nA_1 and then claims E_n=nωs_1. **The stated amplitude scaling actually gives s_n=n²s_1 and E_n=n²E_1.** Equally spaced energy increments would require A_n² proportional to n, after declaring an energy origin. A discrete family of amplitudes alone implies neither equally spaced amplitudes nor equally spaced action.

Consequently, the comparison leading to ℏ=s_1 in equation (3.9) does not follow. Even a corrected proportionality would still need to derive its scale and universality independently. Comparing an expression with the quantum formula is not itself a derivation of the quantum formula; a full oscillator comparison must also address the zero-point term or explicitly subtract it.

### The hydrogen estimate

On p. 5 the manuscript supplies an energy magnitude 2.18×10⁻¹⁸ J and a period 1.5×10⁻¹⁶ s, then prints 2WT≈6.4935×10⁻³⁴ J·s and describes a 1.35% difference from h≈6.626×10⁻³⁴ J·s.

**Derived here:**

- Multiplying the two displayed inputs gives **6.54×10⁻³⁴ J·s**, about **1.30%** below the displayed value of h.
- The separately printed result **6.4935×10⁻³⁴ J·s** is about **2.00%** below that value, not 1.35%.

Unreported higher-precision inputs might change the product, but they are needed to reproduce it. More fundamentally, the manuscript does not derive the chosen orbital period independently from its argumental equations. If it comes from the usual quantized circular orbit, 2|E|T=2πL already reproduces h through L=ℏ. That would reuse the quantum scale. If it comes from independent data, those data and their uncertainties must be identified.

A numerical proximity to h after selecting an atomic energy and orbital period is therefore not an independent derivation of h as presently documented. The abstract's claim of experimental agreement with Planck's quantum is not supported by a new measurement dataset in these 11 pages.

### Work per cycle must retain phase

R15 p. 6 uses x=a sin(ω₀t+φ) and a selected resonant force F_res=C sin(ω₀t+nφ), where C includes its amplitude and Bessel coefficient. Direct integration over T₀=2π/ω₀ gives

$$
W_{\rm in}=\frac12Ca\omega_0T_0\sin[(n-1)\varphi],
$$

$$
W_{\rm diss}=\beta a^2\omega_0^2T_0.
$$

These expressions use the unit-mass convention of the printed oscillator equation; physical energies require the mass factor. They follow from the particular resonant term printed in equation (4.3), not from a new derivation of all gated-wave sidebands.

Equations (4.4) and (4.6) omit the cycle-average factors of 1/2, and the former also omits the relative phase. At the phase of maximum energy transfer those two factors cancel in the balance equation, explaining why equation (4.8) can match a special-case amplitude balance. The absolute work per cycle remains a factor of two too large as printed, and the general phase dependence matters for both capture and self-regulation.

The spectral identity itself also needs the gate: multiplying by ε(x(t)) convolves its Fourier coefficients with the Bessel sidebands. One cannot generally use a single bare Bessel coefficient for the whole localized-force problem.

### Collective feedback is a testable proposal

Pages 7–8 propose a phase-modulated common field with δ(t)=Σα_jV_j(x_j(t)). This is a phenomenological feedback law. The paper does not derive it from the electrical source, inductance, losses and motional EMF of a measured apparatus.

Mutual coupling can support synchronization and collective states, but it does not guarantee stability for all coupling strengths, delays, detunings or damping values. Theorem 3 needs explicit hypotheses and a stability proof. Similarly, per-receiver mean energy balance is necessary for a stationary regime but not sufficient for a stable ensemble. The analogy with Hartree–Fock or exclusion does not establish the quantum properties of those theories.

The practical experiment is nevertheless interesting: compare one receiver with several sharing a dynamical source, measure source loading, and identify which combinations are stable. This follows the earlier proposals in R01/R02 and S02 as well as R15.

### Bibliographic leads, not recovered documents

R15 bibliography item **28**, p. 10, cites:

**D. B. Doubochinski, “Linear electric motor for satellite acceleration during launch.” Presentation at CNES, Paris, France, 7 November 2001.**

The manuscript does not contain the presentation, its apparatus drawings or its measurements. The citation is useful for a retrieval request. Item 22 repeats the EDF 1991 article with issue 1; the conflict with issue 3 cited elsewhere remains unresolved. Items 24 and 54 overlap on the 1992 astronomy article, with inconsistent page ranges. Bibliography entries should be checked against their originals rather than imported uncritically.

## Reproduction and consequences for R&D

Run from the repository root:

~~~bash
python -m pip install -r analysis/requirements-review.txt
python analysis/review_14_15.py --output analysis/review_14_15.json
~~~

The script recalculates R14 Table I, checks its root residuals and a finite-difference Jacobian, and independently integrates the R15 harmonic action and cycle-work expressions. It also records the hydrogen arithmetic. The [JSON output](../analysis/review_14_15.json) contains the inputs and results. The [SciPy documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.special.jnp_zeros.html) specifies that its derivative roots exclude the origin.

These checks are intentionally bounded. They do not implement a complete astronomical model, validate atomic physics, or simulate the full experimental pendulum.

For the workbench, retain the sound ingredients: position-dependent coupling, resolved transit dynamics, phase-sensitive energy exchange, and full stability analysis. Derive each model consistently and compare it against measurements. Investigate action and orbital hypotheses in a separate track after their equations and parameter choices have been repaired and made predictive.

[R01]: SOURCES.md#r01
[R02]: https://21sci-tech.com/2006_articles/Amplitude.W05.pdf
[R03]: SOURCES.md#r03
[R04]: https://ufn.ru/en/articles/1989/8/f/
[R05]: SOURCES.md#r05
[R06]: https://www.mathnet.ru/php/archive.phtml?jrnid=dan&option_lang=rus&paperid=45468&wshow=paper
[R07]: SOURCES.md#r07
[R08]: SOURCES.md#r08
[R09]: https://www.ufn.ru/en/articles/1973/1/m/
[R10]: https://patents.google.com/patent/WO2001041817A2/en
[R11]: SOURCES.md#r11
[R12]: SOURCES.md#r12
[R13]: https://www.mathnet.ru/php/archive.phtml?jrnid=dan&option_lang=rus&paperid=36950&wshow=paper
[R14]: https://doi.org/10.1007/BF00116289
[R15]: SOURCES.md#r15
[S01]: https://doi.org/10.1070/PU1989v032n08ABEH002750
[S02]: https://arxiv.org/abs/0711.4892
[S03]: https://doi.org/10.1177/1077546315623888
[S04]: https://arxiv.org/abs/1904.02908
[S05]: https://doi.org/10.1119/10.0000038
[PATENT]: https://patents.google.com/patent/WO2001041817A2/en
[S06]: https://doi.org/10.1088/1361-6404/abcee4
[RU06]: https://www.mathnet.ru/php/archive.phtml?jrnid=dan&option_lang=rus&paperid=45468&wshow=paper
[RU13]: https://www.mathnet.ru/php/archive.phtml?jrnid=dan&option_lang=rus&paperid=36950&wshow=paper
[PUB04]: https://ufn.ru/en/articles/1989/8/f/
[PUB09]: https://www.ufn.ru/en/articles/1973/1/m/
[EMULSION]: https://patents.google.com/patent/WO1999008783A1/en
[SEPARATION]: https://patents.google.com/patent/WO2004078308A1/en
[IVP]: https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html
