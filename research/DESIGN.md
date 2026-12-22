# Pendulum simulator design

[QME Exploration](../README.md)  /  [Research](SYNTHESIS.md)  ·  [Source guide](SOURCES.md)  ·  [Theory review](THEORY.md)

**[QME-Lab v0.1.0](../docs/lab/README.md)** implements the numerical core and replay interface. The full validation and perturbation programme below remains the research target. With the apparatus model and drive held fixed, which release phases lead to sustained motion, and how does the work per crossing settle? Start by replaying one saved experiment. Change one parameter and compare the two runs. Keep the physics separate from the interface and use a tested library integrator throughout.

### One model and one reference case

Start from [Vainshtein and Yakov Doubochinski, R08, p. 1, eqs. (1)–(3), p. 2, Fig. 2][R08]. Divide the rotational equation by $I$, set $v=\dot\theta$, take zero load and use the paper’s sine drive. A standard initial-value solver needs just these two first-order equations for the motion.

$$
\dot\theta=v,\qquad
\dot v=-\omega_0^2\sin\theta-\gamma v+F G(\theta)\sin(\Omega t+\phi).
$$

Here $\gamma=c/I$ and $F=\tau_0/I$. A sine drive corresponds to $\phi_d=\phi-\pi/2$ in the [mechanical model’s cosine convention](SYNTHESIS.md#a-minimal-mechanical-model). Here $G$ is dimensionless and $F$ is an angular acceleration. The R08 damping coefficient is $\gamma=\beta_{\rm R08}$, while [R07, p. 1, eq. (1)][R07] uses $\gamma=2\beta_{\rm R07}$. Confusing these conventions doubles the predicted loss.

| Input | First experiment | Provenance |
|---|---|---|
| Restoring and damping terms | $\omega_0^2=10$ s⁻² and $\gamma=0.01$ s⁻¹ | R08 Fig. 2 |
| Drive and gate | $\Omega=314$ rad/s. Unit torque profile for $-\theta_g<\theta<\theta_g$ and zero outside, with $\theta_g=0.012$ rad. | R08 eq. (3) and Fig. 2. The width is twice the quoted half-width. |
| Release | $\theta(0)=0.755$ rad, $v(0)=0$ rad/s, $\phi=2\pi j/8$ for $j=0,\ldots,7$ | Proposed starting grid near the plotted branch. Only phase varies. |
| Drive strength | $F=5$ rad/s² | Proposed point in the plotted range. No voltage calibration is implied. |
| Comparison | Search for returns near $2\pi(103)/314\approx2.061$ s as well as other outcomes. | R08 labels the branch $n=103$. Its label is a diagnostic, never an input to the force. |

Keep the inertia unspecified initially. Report mechanical energy and work divided by $I$ in s⁻² until the apparatus is calibrated. The R08 figure describes steady states. It supplies neither the initial conditions used here nor a guarantee that any of these eight releases will be captured.

### Components and reproducibility

| Component | Responsibility | Test or output |
|---|---|---|
| Experiment description | A versioned JSON file holds SI values, units, angle and phase conventions, source pages, assumptions, run duration and solver settings. Keep the baseline immutable. | Reject ambiguous Hz/rad/s inputs. Save each run’s resolved values and differences from the baseline. |
| Physics | A function of time, state and parameters returns derivatives and instantaneous power terms. Select off, uniform or localized coupling with the same mechanics. | Recover the free period, small-angle ring-down and uniform-drive linear response. |
| Integration | Use SciPy [solve_ivp][IVP] with DOP853 for the non-stiff model. Locate crossings as events. At a sharp edge integrate to the boundary, switch the active force, and restart with continuous position and velocity. | Log time, direction, phase, speed and signed work. Check event order, grazing contacts and missing crossings. |
| Analysis | Compare turning angles, same-direction crossing phases, cycle work, energy residuals and recovery after a small perturbation. | Report sustained lock, decay, switching, other motion or unresolved transients. Record failed trials too. |
| Presentation | The command line runs a saved case. A notebook or later interface reads the same outputs. | Share configuration, software versions, revision, event and time-series CSVs, summary JSON and plots. Plot sampling never controls integration. |

**Why the narrow gate matters.** For the proposed release the undamped free bottom speed is about $2.33$ rad/s, from $v_b^2=2\omega_0^2(1-\cos\theta(0))$. The transit estimate $2\theta_g/v_b$ is about 10 ms and the drive period is about 20 ms. A display refreshed at 60 Hz can miss an entire crossing. Even an adaptive solver can miss several events within one step [according to SciPy’s documentation][IVP].

**Proposed verification sequence**

1. Verify the unforced, damping-only and uniform-drive controls. For a sharp gate, bracket the next boundary using direction and the current region. A smooth profile is a separate model comparison. Test smaller maximum steps than both the drive period and the shortest transit, starting at one twentieth of the smaller scale. Recheck that bound against the fastest passages actually found.
2. Start with relative tolerance $10^{-9}$ and absolute tolerances $10^{-11}$ in the stated units of each state. Repeat with half the step cap and tenfold tighter tolerances. Integrate drive work and viscous loss alongside the motion. Compare their difference with the energy change independently computed from endpoint states. Normalize by initial energy plus absolute accumulated work and losses, flagging a zero denominator. As an initial acceptance test, require this normalized residual to stay below $10^{-6}$ and the inferred mode to persist under refinement. Flag failures for diagnosis.
3. The small-angle amplitude decay time is $2/\gamma=200$ s. Run for 1,000 s and again for 2,000 s. Compare the last two 100 s windows of each run. Estimate the frequency ratio from elapsed time between same-direction crossings. Check phase drift as well as amplitude. A strobe at the drive period can show 103 points for one period-103 orbit. Counting those points as 103 attractors would be an error.
4. Retain the eight individual outcomes. Their fraction describes that grid only. If refinement changes a classification, mark it unresolved and examine neighbouring phases. Test return after perturbation separately from initial capture. Show slow transients and branch jumps alongside successful runs.
5. Freeze a reproducible baseline before adding release angle, then drive strength, then measured coupling and load. Allow one-dimensional sweeps first. Add a second axis only for a named question such as how damping alters the capture interval. Any independent or legacy solver can later replay the same inputs and compare event times and work.

The reproducibility target is met when another researcher can reproduce the controls and the phase search with one documented command, including an outcome with no capture.

### A numerical contract for the first run

Use an unwrapped angle measured from the downward vertical and record positive-going centre crossings separately from negative-going ones. Log both gate edges as well. A capture candidate must have a bounded, repeatable turning angle and a bounded unwrapped phase difference relative to a candidate integer ratio. For successive positive centre crossings at $t_k$, inspect $\Omega(t_k-t_0)-2\pi n k$. Estimate $n$ from the data first. A phase slip matters even if the average period looks right. Predeclare tolerances and observation windows before classifying a sweep.

With energy normalized by inertia, monitor the following quantities at every crossing.

$$
e=\tfrac12 v^2+\omega_0^2(1-\cos\theta),\quad
p_d=F G(\theta) v\sin(\Omega t+\phi),\quad
p_l=\gamma v^2.
$$

The residual is $e(t)-e(0)-\int_0^t(p_d-p_l)\,dt$. Normalize its absolute value by $e(0)+\int_0^t (|p_d|+p_l)\,dt$. A zero denominator needs a separate rest check. A small residual tests bookkeeping. Only perturbation and convergence tests can support a stability claim.

| Proposed output | Minimum contents |
|---|---|
| `run.json` | Model and gate version, input source, SI parameters, initial state and phase, solver, tolerances, duration and software revision |
| `events.csv` | Run, time, event, direction, angle, velocity, drive phase, cumulative signed work and loss, energy residual |
| `summary.json` | Windows, inferred ratio, angle range, drift, slips, residual maximum, refinement comparison, outcome and reasons |

The [six timing estimates](SYNTHESIS.md#pendulum-timing-candidates-versus-the-published-table) refer to another example, R02. Never tune the R08 gate to those six points or use them as a menu of allowed solutions. After validation, add a measured torque profile, then a useful load and a circuit model. The [research programme](SYNTHESIS.md#research-programme) describes the comparisons this would enable.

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
