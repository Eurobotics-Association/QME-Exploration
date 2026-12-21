# How the argumental pendulum exchanges energy

[QME Exploration](../README.md)  /  [Simulator design](DESIGN.md)  ·  [Source guide](SOURCES.md)  ·  [Theory review](THEORY.md)

**How can a 50 Hz field keep a pendulum swinging about once every two seconds, at several different amplitudes?** The magnet passes through the strongest part of the field only briefly. When it arrives and how long it stays determine the work done on each pass. A change in the swing changes the timing of the next pass. Under suitable conditions this feedback restores the motion after a disturbance. Different releases can settle at different amplitudes with the same power supply. [R09, pp. 1–2, 4][R09] · [R08, pp. 1–3][R08] · [R02, pp. 10–12][R02].

This project uses **QME** for research by **Danil (Daniil) Doubochinski and his brother Yakov** and their collaborators. In *argumental oscillations*, the receiver’s position enters the driving force. In this context *quantization* describes separated, sustained motions. Classical nonlinear dynamics can account for such motions. Whether any device saves energy and whether a universal quantum of action follows are separate, testable questions.

| Question | Best evidence and present conclusion |
|---|---|
| Can the amplitude stay practically constant while the drive changes? | **Yes, over a limited range.** Penner, both brothers and Kozakov report 24-hour operation and a separate voltage-variation test [R13, p. 2][R13]. Vainshtein and Yakov explain how a shift in phase can compensate for drive strength [R08, p. 2, Fig. 2][R08]. |
| Does this make a better converter? | **Open.** The brothers, Magarshak and Shabanskii compare two mechanical responses [R07, p. 4, eqs. (26), (36)][R07]. The practical test is total energy consumed for the same useful output. |
| Is the effect independently observable? | **Yes, in other apparatus.** A later experiment measured phase and amplitude at selected harmonics from 5 to 13 and found that the passive coil interaction mattered [Pedersen et al., abstract][S06]. The precise high-order values in [R02, p. 11, Table 2][R02] still need calibrated replication. |
| Does it explain atomic or planetary quantization? | **Unresolved.** The brothers’ wave model supplies a mechanism for selecting amplitudes [R06, pp. 1–2][R06]. Danil’s proposed action law [R15, pp. 3–6][R15] and the orbital mapping [R05, pp. 7–10][R05] [R14, pp. 4–8][R14] require additional physics and independent predictions. |

## How to use this synthesis

Statements labelled **reported** describe what a source says; **derived** identifies a calculation made here; **proposal** identifies a research idea or forecast, not an established result. A patent discloses an invention but does not validate its performance. A translation, an expanded exposition and its source article are not independent replications.

References **R01–R15** lead to public sources or [bibliographic entries](SOURCES.md). Page numbers following these identifiers mean **PDF pages**, starting at 1, unless journal pagination is explicitly given. Count from the first article page for R02. Its publisher PDF adds a page before the article. **S01–S06** identify supplemental primary literature. The source guide records missing material, publication dates and attribution differences that would otherwise be easy to overlook.

Search under Duboshinskii, Douboshinski, Duboshinsky, Doubochinski, Дубошинский, D. B. and Ya. B. The sources also use *Macroscopic Quantum Effect* (MQE) and *Doubochinski Macroscopic Quantum Effect* (DMQE). For attribution, use the byline of the paper cited. R01 and R02 are Jonathan Tennenbaum’s accounts. [S02][S02] gives Danil’s own coauthored interpretation.

For human and AI readers, preserve three distinctions when reusing this material: **observation versus explanation; response enhancement versus efficiency; demonstrated mechanism versus proposed application**. Cite the relevant original paper and page, and retain its assumptions. The calculations supplied here are limited checks, not a new experimental replication.

## The experiment and key concepts

### A pendulum that controls when it receives energy

In the familiar demonstration, a pendulum carries a permanent magnet and swings through a restricted region near an electromagnet supplied with alternating current. The pendulum moves slowly; the electromagnetic force alternates much faster. For much of each swing, the interaction is weak. As the magnet crosses the active region, it receives a short sequence of accelerating and decelerating actions. [R01, pp. 2–4][R01]; [R02, pp. 2–4][R02].

The force changes the pendulum’s velocity **during** the crossing. That changes when it leaves the region and the phase at which later crossings occur. Consequently, the energy gained and lost need not cancel. Some motions acquire just enough energy to compensate their losses. Small changes in amplitude and phase can then restore the operating regime after a disturbance. The early apparatus in R13 used the reciprocal arrangement: an AC-fed moving frame crossing a permanent magnetic field. [R13, pp. 1–2][R13]; [R09, pp. 1–2][R09].

Several such regimes may coexist. Releasing the pendulum from different initial positions can select different sustained amplitudes; reducing the drive can eventually destroy a regime and produce a transition or decay. A small motion confined to the interaction region may instead remain a weak response at the drive frequency. Capturing a large-amplitude regime and maintaining it are different tasks. [R08, pp. 1–3][R08]; [R02, pp. 3, 10–12][R02].

```mermaid
flowchart TD
    S["Alternating energy source"] --> C["Localized coupling"]
    C --> P["Pendulum motion"]
    P --> T["Transit time and entry phase"]
    T --> C
    P --> L["Friction and useful load"]
    P -. "Induction and source loading" .-> S
```

The return path to the source matters when calculating electrical consumption or coupling several receivers. An ideal prescribed-force model suppresses this back reaction; a real power-conversion device cannot. The French account discusses induction explicitly [R01, p. 14, note 11][R01]. The English edition illustrates the arrangement [R02, p. 14, Fig. 11][R02]. Danil and Tennenbaum describe the feedback path in [S02, pp. 4–5][S02].

| Concept | Meaning in this research | Important qualification |
|---|---|---|
| Argumental coupling | The interaction depends on the receiver’s position or on a phase containing that position, such as a spatial gate or a travelling-wave phase. | The coupling itself supplies nonlinearity even when the uncoupled restoring force is linear. |
| Self-regulation | The dynamics adjust entry phase and transit time, changing the average received power. | It is a feedback mechanism embodied in motion, not evidence of an additional intelligent agency. |
| Discrete amplitude regime | A sustained motion belongs to one of several separated branches. | Branch values depend on geometry, frequencies, damping and coupling; they are not universal energy levels. |
| Attractor and capture basin | Nearby motions converge to a regime; a basin is the set of initial conditions that reach it. | A stable-looking orbit does not establish a large capture basin or rapid recovery. |
| Subharmonic response | The receiver can oscillate at a fraction of the drive frequency. | Particular integer selection rules depend on symmetry and model assumptions. |
| Asynchronous energy exchange | Transit-time modulation can produce average energy transfer without assuming ordinary near-resonant forcing. | The early asynchronous argument and later phase-locked stationary solutions address different regimes. |
| Robustness | Amplitude changes little over a specified drive or load interval. | Thresholds, mode changes, drift and instability still need measurement. |

The technical basis for these distinctions is developed in [R13][R13], [R09][R09], [R08][R08] and [R07][R07]. French search terms include *oscillations argumentaires*, *amplitudes quantifiées* and *effets quantiques macroscopiques*; the Russian literature uses *аргументные колебания*.

## Mechanism and equations

### A minimal mechanical model

A useful starting point, expressed here in rotational coordinates, is

$$
I\ddot\theta+c\dot\theta+mg\ell\sin\theta+\tau_L(\theta,\dot\theta,t)
=\tau_0 G(\theta)\cos(\Omega t+\phi_d).
$$

Here $I$ is the moment of inertia about the pivot, $\ell$ the pivot-to-centre-of-mass distance, $c$ a viscous damping coefficient, $\tau_L$ a resisting load torque, $G$ a dimensionless spatial torque profile, and $\Omega$ the angular drive frequency. The small-amplitude natural angular frequency is $\omega_0=\sqrt{mg\ell/I}$. The right-hand side approximates a sinusoidal prescribed drive; actual magnetic torque and friction should be measured before using it quantitatively. This is a generalization of the models in [R08, p. 1][R08] and [R07, pp. 1–2][R07], not a fitted model of a particular apparatus.

For a narrow interaction region, the receiver samples only part of the alternating force. The exact mechanical work on one crossing is

$$
\Delta W=\int_{t_{\rm in}}^{t_{\rm out}}
\tau_0G(\theta(t))\cos(\Omega t+\phi_d)\dot\theta(t)\,dt.
$$

Both the trajectory and the exit time depend on the force. Treating transit velocity as fixed removes part of the mechanism. Likewise, the simple statement that an integer number of drive periods gives exact cancellation is only a heuristic under additional assumptions about velocity and field profile. The early experiments explicitly study changes in traversal time. [R09, pp. 1–2][R09]; [R13, pp. 1–2][R13].

### How widely separated frequencies interact

For an approximately sinusoidal slow motion, write $\theta\simeq A\sin\psi$, with $\psi=\omega t+\varphi$. The sampled coupling $G(A\sin\psi)$ has Fourier components at multiples of $\omega$. Multiplication by the drive creates components at $\Omega\pm k\omega$. A component near $\omega$ can transfer energy coherently to the slow oscillator. Its coefficient depends on $A$, so energy transfer changes when amplitude changes. This provides a route to several self-consistent operating amplitudes. [R08, pp. 1–2][R08]; [R03, pp. 4–14][R03].

For the ideal **even** spatial gate, $G(A\sin\psi)$ repeats after a half-cycle and contains even harmonics. Its mixing with the drive therefore gives the familiar **odd-integer** condition $\Omega/\omega\simeq 2k+1$ for these branches. This is a symmetry-dependent result, not a universal law for every argumental system. An asymmetric or differently oriented magnetic coupling changes the harmonic content. [R08, p. 1][R08]; [S04, pp. 2–4][S04].

Two amplitude-selection mechanisms should remain distinct:

1. **Pendulum nonisochronism:** the free period increases with amplitude, so different locking ratios select different approximate amplitudes.
2. **Spatial modulation:** the amplitude dependence of the coupling’s Fourier coefficients can supply several energy-balance and phase-balance solutions, including systems with a linear restoring force.

The first gives a simple geometric estimate; the second explains why the subject extends beyond a gravitational pendulum. [R08][R08]; [R07, pp. 1–4][R07]; [R03][R03].

### Existence, stability and the meaning of “hyper-stable”

Averaging leads to coupled slow equations of the form

$$
\dot A=F(A,\varphi),\qquad \dot\varphi=H(A,\varphi).
$$

Both right-hand sides must vanish for a stationary averaged regime. In a two-dimensional autonomous averaged model, a fixed point is locally asymptotically stable when its Jacobian has negative trace and positive determinant, away from marginal cases. The full periodically forced system can instead be assessed with a Poincaré map and Floquet multipliers. An energy-balance intersection alone is insufficient. Vainshtein and Yakov Doubochinski explicitly derive amplitude–phase equations and stability conditions. [R08, pp. 2–3][R08].

**What was reported.** The 1972 paper describes oscillations maintained for 24 hours without stabilizing the supply’s amplitude or frequency, and little change in oscillation amplitude over a voltage variation of a factor of ten or more. [R13, p. 2][R13]. The later English exposition reports a nearly twentyfold voltage variation with less than 1% amplitude change. [R02, p. 12][R02]. These are valuable historical observations, but the published account does not provide a modern uncertainty budget or the underlying time-series data for those claims.

**What was calculated.** R08 gives an example in which a factor-of-15 change in force amplitude changes the computed oscillation amplitude by about 0.3% or less. That example is a theoretical result under specified parameters, not another experimental measurement. [R08, p. 2][R08].

Thus “hyper-stable” is best made operational: measure amplitude sensitivity, phase fluctuations, recovery time, capture probability and the limits of the stable branch. Phase compensation can make amplitude insensitive to drive strength over an interval; it does not make the device independent of all disturbances, loads or geometries.

### A wave-driven oscillator and Bessel functions

The brothers also consider a coupling with spatial phase, schematically

$$
m\ddot x+2m\beta\dot x+R(x)=qE_0\sin(\Omega t-kx).
$$

Here $R(x)$ denotes the restoring force and $kx$ is dimensionless. For $x\simeq A\sin\psi$, the exact Jacobi–Anger identity

$$
e^{iz\sin\psi}=\sum_{j=-\infty}^{\infty}J_j(z)e^{ij\psi}
$$

expresses the interaction as sidebands weighted by $J_j(kA)$. Near an integer frequency ratio, resonant terms enter the averaged amplitude and phase equations. The 1982 paper retains combinations of neighbouring Bessel functions and derives stationary amplitude relations. It asserts stability for many modes without displaying a full stability proof. [R06, pp. 1–2][R06].

This establishes a mathematical route to discrete regimes, subject to the model’s assumptions. **Zeros of a Bessel function, extrema of that function, and stable amplitudes of the complete driven system are different objects.** Magne’s approximate construction, the wave paper and the planetary manuscript use different conditions; their root sequences cannot be interchanged without a derivation. [R03, pp. 15–16][R03]; [R06, p. 2][R06]; [R05, pp. 8–10][R05].

A physical wave implementation also needs an actual field mode and dispersion relation. A longitudinal electric force along propagation cannot simply be assumed for a transverse plane electromagnetic wave in vacuum. Plasma or guided-wave realizations require their own coupling analysis; R07 discusses such settings. At a large harmonic order, an extremely small $kA$ gives a very weak relevant Bessel coefficient, so the spatial scale is a practical constraint. [R07, pp. 3–4][R07]; the scale observation follows from the expansion above.

## Energy conversion and energy management

### Where the energy comes from

For the mechanical model above, define

$$
E_m=\frac12 I\dot\theta^2+mg\ell(1-\cos\theta).
$$

Multiplying the equation of motion by $\dot\theta$ gives the exact balance, within that model,

$$
\frac{dE_m}{dt}=
\underbrace{\tau_0G(\theta)\cos(\Omega t+\phi_d)\dot\theta}_{P_{\rm drive\to mech}}
-c\dot\theta^2-\tau_L\dot\theta.
$$

In a bounded statistically stationary regime, average received mechanical power equals average mechanical losses plus useful load power. This is a **derived conservation check** on the argumental model. Self-regulation changes the timing and amount of energy transfer; it does not remove the need for a source.

For an electrically supplied motor or converter, the engineering efficiency is

$$
\eta=\frac{\langle P_{\rm useful}\rangle}{\langle P_{\rm total\ input}\rangle},
$$

using a declared system boundary and including all inputs. Coil resistance, magnetic losses, power electronics, auxiliaries and startup must be accounted for. A pendulum requiring little mechanical replenishment may still be maintained by an electrically wasteful coil. Tennenbaum acknowledges the simple pendulum’s limitations and proposes multiple receivers in [R01, pp. 13–14][R01].

The reverse energy-transfer regime is also possible in principle: mechanically driven motion can deliver energy to a field or circuit. The mechanical driver then supplies energy. The early papers discuss both receiving and generating regimes. [R13, pp. 1–2][R13]; [R09, pp. 2, 4][R09].

### What the large “gain” in the 1979 paper means

R07 compares the low-frequency argumental response at its threshold amplitude with a reference oscillator responding directly, far from resonance, to the same high-frequency force. In its notation, the damping term is $2\beta\dot x$; denote its slow frequency here by $\omega_s$. Under the paper’s stated approximations, its equation (26) gives

$$
\frac{E}{\epsilon}=\frac{W}{w}
=\frac{4}{\pi^2}\left(\frac{\omega_s}{\beta}\right)^2
=\frac{16}{\pi^2}Q^2,
\qquad Q=\frac{\omega_s}{2\beta}.
$$

$E/\epsilon$ compares the paper’s mechanical energy scales and $W/w$ compares powers absorbed in the two response regimes. **Neither ratio is useful output divided by supplied input.** For the illustrative value $Q=100$, the ratio is approximately 16,211; this large number is entirely compatible with energy conservation because the denominator is a weak off-resonant response. Equations (28)–(30) allow different damping at the two frequencies. [R07, pp. 4–5, especially eqs. (24)–(36)][R07]; [R11, pp. 11–15][R11]; [R12, pp. 11–14][R12].

**Changing the comparison changes the answer.** On the same page the authors also compare against a different oscillator tuned to the high drive frequency. With the same force per mass and damping, their eq. (36) gives $W/W_0=16/(\pi^2 n^2)$, where $n$ is the high-to-low frequency ratio. For $n=100$ the result is about **0.000162**. This and the earlier 16,211 are both response ratios with different denominators. Neither compares two machines delivering the same service. [R07, p. 4][R07] · [R11, p. 14][R11] · [R12, pp. 13–14][R12].

<details>
<summary>Dimensional check of the resonant reference in R07</summary>

For unit mass, resonant displacement amplitude $a_0=F_0/(2\beta\omega_d)$ and viscous drag $2\beta\dot x$, direct substitution gives $E_0=\omega_d^2a_0^2/2=F_0^2/(8\beta^2)$ and $W_0=2\beta E_0=F_0^2/(4\beta)$. Here $\omega_d$ denotes the high resonant angular frequency. The right sides printed in eqs. (33)–(34) contain extra frequency factors and fail the energy and power unit checks. The corrected quantities combined with eqs. (22)–(23) recover the ratio in eq. (36). In eq. (24), the far-off-resonance reference is a peak kinetic energy scale. It should not be read as the time average of total stored energy at arbitrary drive frequency.

</details>

### Testing energy management with two receivers

**Proposal based on Danil’s collective-feedback hypothesis.** [R01, pp. 13–14, Fig. 10 and note 11][R01], [S02, pp. 4–5][S02] and [R15, pp. 6–8, eqs. (5.2)–(5.6)][R15] suggest that a shared field can change which combinations of motions survive. First establish how much work one loaded receiver delivers. Then test whether adding a second receiver improves the use of the source or simply makes the two compete.

For a minimal reciprocal model assume constant inductance $L$, resistance $R$ and permanent-magnet flux linkage $\lambda_j(\theta_j)$ for each receiver. Neglect saturation, direct magnet-to-magnet forces and core losses initially. With voltage $U$, current $i$ and the passive sign convention, the same coupling must appear in both equations.

$$
U=Ri+L\dot i+\sum_j\lambda'_j(\theta_j)\dot\theta_j,\qquad
\tau_j=i\lambda'_j(\theta_j).
$$

Multiplying by $i$ gives an immediate check, $Ui=Ri^2+d(Li^2/2)/dt+\sum_j\tau_j\dot\theta_j$. This is a proposed circuit model, independent of the phase law in R15. A perfectly imposed current removes this route for mutual feedback even while the voltage required from the supply changes.

1. Measure each receiver alone, then run them together under matched current control and under a shared supply with measured finite impedance. Control for direct magnetic and mechanical coupling.
2. Compare **pairs** of operating modes. If one receiver has two modes and the other three, independent operation permits up to six labelled pairs. The sum of five individual modes is a different count. This distinction matters for the comparison in [R15, p. 7, §5.1][R15]. Missing pairs could also indicate rarely reached basins. Try deliberate preparation as well as release sweeps.
3. Step the load on one receiver. Record the other’s amplitude, phase, loss of lock and recovery alongside total input, useful work per receiver, heat, startup and standby losses. Compare with two independently controlled drives delivering the same output. Lower total input energy at matched service supports a conversion advantage. Better disturbance rejection at equal consumption supports a regulation advantage.

## Reproducible mathematical checks

### Pendulum timing candidates versus the published table

An ideal freely swinging simple pendulum of amplitude $A$ has

$$
T(A)=\frac{4}{\omega_0}K\!\left(\sin^2\frac A2\right),
\qquad
K(m)=\int_0^{\pi/2}\frac{du}{\sqrt{1-m\sin^2u}}.
$$

Here $K$ uses the **parameter** $m$, rather than the modulus convention. For drive frequency $f_d=50\,\mathrm{Hz}$ and small-amplitude pendulum frequency $f_0=0.5\,\mathrm{Hz}$, solve $f_dT(A)=n$ for the odd integers used in R02. No parameter is fitted. This checks the period-based estimate, not the full forced pendulum.

| Ratio $n$ | Observed amplitude reported in R02 | Calculated amplitude reported in R02 | Exact free-period candidate, calculated here | Reported observation minus candidate |
|---:|---:|---:|---:|---:|
| 101 | 30.0° | 22.8° | 22.81° | +7.19° |
| 103 | 43.2° | 39.1° | 39.16° | +4.04° |
| 105 | 53.2° | 50.0° | 50.10° | +3.10° |
| 107 | 59.9° | 58.6° | 58.76° | +1.14° |
| 109 | 68.0° | 65.9° | 66.05° | +1.95° |
| 111 | 74.2° | 72.1° | 72.40° | +1.80° |

The first three columns are from [R02, Table 2, p. 11][R02], also reproduced in [R01, p. 11][R01]. The final two columns are new calculations. The agreement with the source’s calculated column confirms the basic timing estimate. The differences from the reported observations, particularly the lowest mode, show why the estimate is not a quantitative validation of the complete apparatus. The source attributes discrepancies to losses and motion inside the coupling region; testing that explanation requires measured parameters and the forced equations. The table supplies no error bars from which to assess statistical agreement.

### A check on the direction of energy transfer

[Penner and colleagues, R13, p. 2][R13] and [R09, pp. 1, 4, eqs. (1)–(2)][R09] associate a nominal transit of three quarters of a drive period with energy gain and one quarter with loss. What follows if all entry phases are equally probable? **A single idealized crossing supports the first example, but the second depends on what is averaged.**

<details>
<summary>Derived here · A fixed entry speed, uniform entry phase and a finite region of uniform force</summary>

Take a particle of mass $m$ entering a region of width $d$ at speed $v_0>0$. During the crossing let its acceleration be $a_d\cos(\Omega t+\phi)$, with time measured from entry. Ignore restoring force, friction and circuit feedback just for this calculation. Write $u=\Omega d/v_0$, $\epsilon=a_d/(\Omega v_0)$ and $s=\Omega t_{\rm exit}$. Direct integration gives

$$
u=s+\epsilon B(s),\qquad B(s)=\cos\phi-\cos(\phi+s)-s\sin\phi,
$$

$$
\Delta v/v_0=\epsilon D(s),\qquad D(s)=\sin(\phi+s)-\sin\phi.
$$

At fixed $u$ and weak forcing there is no reversal. Substitute $s=u-\epsilon B(u)+O(\epsilon^2)$ into the velocity change. The mean of $D(u)$ over uniform $\phi$ vanishes. The mean of $-B(u)\cos(\phi+u)$ is $(1-\cos u-u\sin u)/2$. The kinetic-energy change also includes the term $(\Delta v)^2/2$ per unit mass, of the **same order** as the mean speed change times $v_0$. Thus

$$
\frac{\langle\Delta K\rangle}{mv_0^2}
=\epsilon^2\left(1-\cos u-\frac{u}{2}\sin u\right)+O(\epsilon^3).
$$

For a nominal transit of $T_d/4$, $u=\pi/2$. Mean speed decreases at second order, yet mean kinetic energy **increases** with coefficient $1-\pi/4$. For $3T_d/4$ the energy coefficient is $1+3\pi/4$. For $5T_d/4$ it is $1-5\pi/4$, so negative transfer is possible even in this idealization. Here $T_d=2\pi/\Omega$.

</details>

This calculation compares independent passages at fixed entry speed. A returning pendulum develops correlations between speed, direction and phase. A generator also needs a circuit that accepts returned power. To test the historical rule, measure the joint distribution of entry speed and phase, compare mean speed change with mean work, then measure signed electrical energy at the terminals. The photodiodes and phase-controlled release in [R09, p. 2, Fig. 2][R09] suggest how to separate those effects.

### Can the wave model support stable amplitudes?

**Derived here.** There is a constructive way to revisit the saddle found in the [audit of the printed R14 equations](THEORY.md). A sign changes when the averaged equations are derived directly from the stated travelling force. It matters because it changes the stability conclusion.

<details>
<summary>Phase convention, projection and local stability test for the oscillator</summary>

Take [R14, p. 4, eqs. (2)–(3)][R14] with acceleration $f=C\sin(N\omega t-kx)$, $C$ in metres per second squared, $k>0$, harmonic restoring force per mass $-\omega_0^2x$ and damping $-2\beta\dot x$. Write $x=a\sin\psi$, $\dot x=a\omega\cos\psi$, $\psi=\omega t+\alpha$ and $z=ka$. For weak drive, damping and detuning, hold $a,\alpha$ fixed during a first-order average over $\psi$. Since the wave phase is $N\psi-N\alpha-z\sin\psi$, the two surviving sidebands give

$$
\langle f\cos\psi\rangle=-C\frac{N}{z}J_N(z)\sin(N\alpha),
\qquad
\langle f\sin\psi\rangle=CJ'_N(z)\cos(N\alpha).
$$

The first projection contributes to amplitude with factor $1/\omega$. The second contributes to phase with factor $-1/(a\omega)$. This yields

$$
\dot a=-\beta a-\frac{CN}{ka\omega}J_N(ka)\sin(N\alpha),
\qquad
\dot\alpha=\frac{\omega_0^2-\omega^2}{2\omega}
-\frac{C}{a\omega}J'_N(ka)\cos(N\alpha).
$$

The amplitude forcing has the opposite sign to [R14, eq. (4)][R14] in its stated convention. There is an earlier warning in the brothers’ [R06, p. 2, eqs. (10), (13)][R06]. The sine term changes sign there despite $J_{s-1}(z)+J_{s+1}(z)=2sJ_s(z)/z$. Equation (10) at zero detuning gives the negative sine contribution above. R06 also has a nonlinear restoring term, so its detuning requires separate treatment.

At $\omega=\omega_0$ take $J'_N(z)=0$ with $z>N$. The amplitude equation still requires a feasible phase, specifically $\sin(N\alpha)=-\beta ka^2\omega/(CNJ_N(z))$. At a fixed point with $\cos(N\alpha)\ne0$, differentiating gives

$$
\operatorname{tr}M=-2\beta,\qquad
\det M=-\frac{C^2N^2}{a^2\omega^2}J_N(z)J''_N(z)\cos^2(N\alpha)>0,
$$

because Bessel’s equation gives $J''_N(z)=(N^2/z^2-1)J_N(z)$ at the extremum. For positive damping the fixed point is locally attracting in this averaged model. At the phase limit the determinant vanishes and this test is inconclusive.

</details>

A stable branch is mathematically possible in the rederived approximation. Its persistence in the full equations, capture from a given release, and applicability to a gravitational orbit are three further questions. The earlier audit and its numerical counterexample still apply to the equations **as printed**.

### What these checks do and do not establish

- The energy-balance derivation identifies the source and losses without invoking new physics.
- The response-ratio algebra confirms the $Q^2$ enhancement under the original comparison, while identifying why it is not efficiency.
- The exact period calculation reproduces the scale and ordering of the published timing estimates, with visible residuals against reported observations.
- The crossing and wave calculations above are analytical checks. Neither establishes capture, stability under load, industrial efficiency or the planetary and microscopic extensions.

For the free-period table and eq. (26) only, run the standard-library-only script [analysis/reproduce_checks.py](../analysis/reproduce_checks.py) to regenerate [analysis/checks.json](../analysis/checks.json):

```bash
python analysis/reproduce_checks.py > analysis/checks.json
```

The JSON records assumptions, source values and numerical residuals. It contains no newly measured experimental data.

## What the evidence establishes

| Claim | Assessment | Evidence and limit |
|---|---|---|
| A slow pendulum can be maintained by a much faster alternating source. | Supported for suitable coupling and operating conditions. | Early experiments [R13][R13], [R09][R09]; analytical treatment [R08][R08], [R07][R07]; later experimental literature [S03][S03], [S05][S05], [S06][S06]. |
| Several discrete sustained amplitudes can coexist. | Supported in particular argumental systems. | Branch existence and stability depend on phase, field profile, damping and initial conditions. [R08][R08]; [R07][R07]. |
| Amplitude can be unusually insensitive to supply changes. | Supported as a bounded property, with historical quantitative reports. | The 24-hour and voltage-variation reports are not complete modern metrology datasets. Theory includes finite existence thresholds. [R13, p. 2][R13]; [R08, p. 2][R08]. |
| Every sufficiently inhomogeneous coupling produces the same discrete spectrum. | Too broad. | R07 compares profiles and identifies cases with different or absent families; Magne also shows sensitivity to interaction width. [R07, pp. 2–4][R07]; [R03, p. 14][R03]. |
| Classical equations or numerical integration cannot describe the effect. | Not supported as a general claim. | R08 explicitly reports agreement with numerical solutions of the full equation. Later work calculates coexisting orbits and transitions. [R08, p. 3][R08]; [S04][S04]. |
| Removing dissipation preserves attracting steady states. | Requires correction. | R07 discusses oscillations around stationary states in the zero-friction case. Stable conservative motions need not attract neighbouring trajectories. [R07, p. 2][R07]. |
| The theory establishes exceptional overall conversion efficiency. | Not established by the reviewed evidence. | The principal quantitative “gain” is a response comparison. Supply-to-load efficiency and industrial benchmark data are missing. [R07, pp. 4–5][R07]. |
| The pendulum proves a replacement for quantum mechanics or an orbital law. | Not established. | Those extensions require additional physical assumptions and predictions; see the separate assessments below. [R05][R05]; [R06][R06]; [S02][S02]. |

### Classical modelling and the historical interpretations

The popular accounts sometimes suggest that the effect escapes ordinary mechanics or cannot emerge from solving the differential equations. The primary technical record supports a narrower and stronger position: simple linear forced-oscillator intuition is inadequate, while nonlinear equations with the correct coupling can describe discrete regimes. R08 reports numerical agreement, including discussion of startup; R07 develops explicit averaged equations. [R01, pp. 4–6][R01]; [R02, pp. 4–6][R02]; [R08, p. 3][R08]; [R07][R07].

Danil Doubochinski and Jonathan Tennenbaum’s 2007 paper places the proposed bridge to quantum physics in their own words, while acknowledging that it does not supply a replacement theory. Its language about the limitations of mechanics should therefore be treated as an interpretation to examine, rather than as an experimental finding. [S02, pp. 2, 6–9][S02].

There are practical reasons a naive simulation can miss modes: inadequate resolution of the fast drive or narrow interaction region, short integration compared with the damping time, an inaccurate force profile, and initial conditions outside the relevant basin. A discontinuous map from initial conditions to final branch labels can arise even when finite-time trajectories depend continuously on initial conditions. This is why a standard integrator can work while a coarse search misses whole branches. A convincing calculation should publish these choices and check convergence. This is a methodological inference from the multiscale equations, not a claim to have reproduced the laboratory apparatus in this repository.

The dissipation distinction can also be checked directly. For the minimal prescribed-force model with no damping or load, the phase-space flow in $(\theta,p=I\dot\theta)$ has zero divergence, even though the force depends on time. Its stroboscopic map preserves area. Isolated stable periodic orbits and surrounding islands are possible; convergence of an open set of trajectories onto an attractor is not. This **derived** distinction reconciles discussion of discrete conservative states with the need for dissipation in ordinary attracting operation. Additional degrees of freedom or energy escape require an expanded model.

### What QME could contribute to physics

**A well-grounded contribution** is the study of discrete collective states produced by coupling: how geometry, phase relationships and energy exchange jointly select motions. The original papers offer a useful family of systems for investigating multistability, self-regulation, capture and transitions across separated timescales. [R08][R08]; [R07][R07]; [R06][R06].

**A proposed research direction** is to study networks of receivers sharing a dynamical source: whether their interactions yield reproducible collective states, how robust these are to disorder, and how the effective behaviour changes when fast variables are eliminated. This extends the multiple-oscillator discussion in the introductory papers and the coupled-system viewpoint of the 1989 review. It may produce useful effective theories without requiring changes to fundamental mechanics. [R01, pp. 13–14][R01]; [R02, pp. 13–14][R02]; [R04][R04]; [S01][S01].

**The microscopic bridge remains a hypothesis.** A discrete classical amplitude spectrum is not a derivation of $E=h\nu$, the value and universality of $h$, quantum probabilities or atomic spectra. A credible extension must specify the microscopic interaction, derive quantitative results with independently fixed parameters, recover established observations and identify a discriminating new prediction. The wave model is an interesting starting analogy; those further steps do not follow from its Bessel functions. [R06][R06]; [R02, pp. 12–14][R02].

**Update from R15.** its explicit action-quantization argument contains substantive inconsistencies. The quantity defined as action in equations (2.1)–(2.2) has incompatible dimensions; the phase-space area relation in equation (3.5) misses a factor of $2\pi$; and $A_n=nA_1$ implies quadratic, not linear, harmonic energy scaling. The displayed hydrogen inputs also do not reproduce the printed product and percentage error. The current manuscript therefore does not establish its proposed derivation of Planck’s constant. See [the page-specific review and corrected calculations](THEORY.md). These are findings about the printed argument, not a rejection of the pendulum observations. [R15, pp. 3–6][R15].

### The planetary manuscript: a distinct, unverified extension

R05 proposes relating planetary and satellite distances to discrete modes of a wave-coupled oscillator. Its opening note attributes the underlying macroscopic effect to both brothers, while identifying the astronomical application with Danil. It discusses the Titius–Bode relation and a construction using extrema of Bessel functions. [R05, pp. 1–3, 8–10][R05].

In the readable construction, Earth fixes a normalization associated with order $N=8$ and the fifth extremum. Schematically, the distance ratios are assigned as

$$
\frac{a_i}{a_\oplus}=\frac{z_{N,i}}{z_{N,5}},
\qquad J_N'(z_{N,i})=0,
$$

with the planetary sequence taking different extrema at fixed order; the satellite discussion instead changes the order while using a first extremum. This is a description of the manuscript’s indexing choices, not an endorsed orbital law. [R05, pp. 8–10][R05].

**The R05 scan remains insufficient for a full numerical audit.** Several equation locations are blank, and the referenced Tables 1–6 and Figure 1 are not present. Their values must not be reconstructed by guessing. The manuscript is also undated in the supplied file. [R05][R05].

**R14 provides a related published construction.** Damgov and Danil’s 1992 paper includes the averaged equations and two distance tables. Recomputing its equation (11) reproduces the inner entries to rounding, but not every later printed value. For example, its Neptune index gives approximately 30.05694 AU rather than the table’s 30.035 AU. The indexing freedom and dense outer sequence require a chance-match comparison before treating distance agreement as prediction. Direct differentiation also reveals a stability inconsistency in the averaged equations as printed. The [new sign check](#can-the-wave-model-support-stable-amplitudes) explains how attraction can arise in a consistent oscillator approximation. The [targeted R14/R15 review](THEORY.md) gives the equations, table and reproducible counterexample. R14 supplies material for an audit; it does not automatically resolve R05’s missing content or validate an orbital law. [R14, pp. 4–8][R14].

For an astronomical extension, the following tests are still necessary:

1. Specify a physically measurable source, field, dispersion relation and orbital coupling, including energy and angular-momentum exchange.
2. Determine the spatial scale and allowed mode indices independently; document how many indexing and normalization choices were tried.
3. Compare against uncertainty-aware baselines and chance matches, then predict data excluded from calibration.
4. Demonstrate orbital stability and evolution with the proposed force included, rather than infer a force from a list of distances.

The appendix’s discussion of dissipative replenishment also needs care. An ideal conservative orbit does not require a continuous power supply merely to persist. Planetary thermal radiation is not automatically extracted from orbital mechanical energy; a coupling such as tides must be specified and quantified. This is a **physical consistency check** on the proposed interpretation, not a dismissal of the pendulum experiments. [R05, pp. 13–15][R05].

## Applications and social value

The table below translates source ideas into testable engineering questions. The ranking is a research judgement based on the reviewed material, not a market forecast or a claim of technological readiness. Each row gives its historical origin; **new proposals** are identified explicitly.

| Direction and source lineage | Present evidence status | Possible benefit to society | Decisive next comparison |
|---|---|---|---|
| **Teaching and reproducible nonlinear-dynamics instruments.** Pendulum and frame experiments: [R13][R13], [R09][R09], [R02][R02]. | Demonstrated physical principle; highest-confidence starting point. | Accessible teaching of feedback, phase, multistability and careful energy measurement; shared research infrastructure. | Reproduce modes across laboratories with open apparatus specifications, calibration and raw data. Measure capture and disturbance recovery. |
| **Stable actuators and discrete-speed drives.** Generator/motor proposals in [R13][R13]; a five-speed motor is reported in [R09, p. 4][R09]. | Historical device report; modern comparative performance is absent. | Mechanisms that maintain motion under supply variation; potentially simpler control in pumps or small machines. | Loaded torque–speed curves, startup reliability, noise, wear and total efficiency versus a conventional controlled drive at the same duty point. |
| **Several receivers supplied by one oscillating source.** Common-source pendula in [R01, pp. 13–14][R01], [R02, pp. 13–14][R02] and Danil’s account [S02, p. 5][S02]. | Historical concept; scalable autonomous load sharing is a new research proposal. | Distributed actuation or energy allocation with receivers regulating their own intake. | Include the source circuit and back reaction. Add and remove loads; measure cross-coupling, branch loss, stability and total input power. |
| **Vibration harvesting and frequency conversion.** Separated-frequency energy exchange in [R07][R07] and [R04][R04]. | Mechanism supported; a competitive harvester is a new proposal. | Recover usable power from an available mechanical source, potentially supporting sensors or reducing maintenance. | Net harvested energy under measured source spectra versus a matched resonant or actively controlled harvester, including startup and control costs. An electrically driven demonstration is not itself a net harvester. |
| **Mixing, atomization and process intensification.** See [R01, p. 2][R01], [R02, p. 2][R02] and Danil’s [emulsion patent][EMULSION] cited in [R15, p. 10, item 26][R15]. | Proposals and patent disclosure; QME-specific process advantage is unverified. | Lower energy per unit processed material, better uniformity, or compact equipment. | Match throughput and product quality. Measure specific energy, particle-size distribution, fouling, erosion and maintenance against established equipment. |
| **Cooling and thermal management.** Conditioning and refrigeration patent [R10][R10]; [full patent disclosure][PATENT]. | A disclosed concept; no validated coefficient of performance in the sources reviewedd cover. | More efficient cooling, cold storage or heat management if a comparative advantage is demonstrated. | Close the heat and mass balances at specified temperatures. Measure $\mathrm{COP}=\dot Q_{\rm cooling}/P_{\rm total\ input}$ against a matched baseline. COP can exceed one because heat is moved; it is a different metric from mechanical conversion efficiency. |
| **Water treatment and decontamination.** Desalination in [R01, p. 2][R01], drinking water in [R02, p. 2][R02], [fluid separation][SEPARATION] in [R15, p. 10, item 29][R15] and treatment in [R10][R10]. | Proposed applications; application-specific effectiveness remains to be established. | Affordable clean-water processes or reduced treatment energy if performance survives independent testing. | Measure contaminant removal or pathogen inactivation, by-products, energy per treated volume and throughput. Fine atomization or a patent claim does not establish safe treated water. |
| **Wave-to-particle and plasma energy transfer.** [R06][R06]; plasma and guided-wave discussion [R07, pp. 3–4][R07]. | Analytical mechanisms and proposed realizations. | Potentially useful coupling or heating methods in scientific and industrial plasmas. | Use a measured dispersion relation and damping model; compare absorbed power and distribution functions with existing heating methods. No fusion-energy performance follows from the pendulum. |
| **Oscillator networks, mechanical memory and small resonators.** Linear-restoring-force and spatial-coupling models [R03][R03], [R07][R07], [R04][R04]. | New proposals motivated by the source mechanisms. | Robust physical states for sensing, switching or distributed coordination, where electronic control is costly or impractical. | Measure retention, switching and holding energy, sensitivity, error rate and fabrication tolerances against a conventional bistable resonator. Investigate scaling before claiming miniaturization. |

**Research priority.** Start with regulation under load, then test [two receivers on one source](#testing-energy-management-with-two-receivers). These tests can reveal useful behaviour before committing to a process plant. Any sustainability claim should survive measurements of total consumption, durability, materials and maintenance. Conversely, a modest efficiency result could still be valuable if a device has superior reliability or simpler control in its intended setting. These are evaluation criteria proposed here.

## Research programme

Begin with [one pendulum simulation](DESIGN.md). Check the numerical controls and energy balance, then test capture and stability. Calibrate the electrical source before attempting any device comparisons. The longer funding scenarios below describe possible later expansion.

### 1. Establish a reference experiment and dataset

The first hardware priority is an instrumented reproduction tied to the original papers. Use an isolated, current-limited supply and document geometry, mass properties, magnetic torque profile, actual drive current and voltage, and free-decay losses. Record angle, velocity and drive phase with enough temporal resolution to resolve both the drive cycle and the interaction crossing. The historical magazine construction details should not substitute for a current laboratory electrical design. Source lineage: [R13][R13], [R09][R09], [R08][R08].

**Keep three apparatus descriptions separate.** In [R13, pp. 1–2][R13] a powered frame moves through a permanent field. In [R09, pp. 2, 4][R09] a 730 mm pendulum carries a 9 × 9 × 20 mm magnet, with 0.55 Hz natural frequency and 50 Hz drive. The 46 mm dimension describes the measuring frame. It cannot be taken as the magnetic gate width without calibration. [R02, pp. 9–11][R02] gives a construction example and a separate 0.5 Hz timing example. Combining their numbers would create a fictitious instrument.

**Measure passive coupling first.** Compare free decay and period versus amplitude with the coil absent, installed open-circuit and connected to a known passive termination. The experiment in [S06][S06] identifies passive interaction as a contributor to loss and period shift. Use this control to test how much of the Table 2 discrepancy is already present before energizing the coil. Reserve separate trials for the driven comparison.

Map initial conditions, drive amplitude, frequency and load. Publish mode amplitudes, frequency ratios, capture fractions, transition thresholds and hysteresis. Distinguish slow phase fluctuations from measurement noise. For robustness, report a defined sensitivity such as $S_A=\partial\ln A/\partial\ln I_{\rm drive}$ over a stated interval, together with drift, recovery time and maximum sustainable load. Record both successful and unsuccessful captures.

The reference dataset should include an unpowered decay control, operation confined to the coupling zone, and deliberate changes to the spatial profile. These separate ordinary forced motion, the localized-coupling mechanism and geometry-dependent effects. Supply calibration, uncertainty estimates, machine-readable data, apparatus drawings and the complete analysis code.

### 2. Test the model before claiming a device advantage

Use independently measured parameters to compare the full equations with an averaged amplitude–phase model. Resolve the fast drive and gate boundaries, vary numerical tolerances, run long enough to distinguish transients from sustained motion, and sample several initial phases. Validate predicted thresholds and responses to perturbations, not just one visually similar orbit. R08’s full-equation comparison is an appropriate historical starting point. [R08, p. 3][R08].

Then attach a calibrated useful load. Measure supply power and output power simultaneously, including transients and source back reaction. Compare an argumental operating regime with an appropriately optimized conventional method under the same geometry, output requirement and thermal limits. This addresses the open engineering question left by R07’s response-enhancement calculation. [R07, pp. 4–5][R07].

### 3. Extend only after the preceding result is reproducible

| Conditional stage | Proposed deliverable | Criterion for continuing |
|---|---|---|
| First 6–12 months of a funded effort | An independently repeatable pendulum dataset; calibrated mechanical and electrical models. | Another laboratory reproduces defined branches and their parameter ranges. |
| Following 1–3 years, if the first stage succeeds | A loaded receiver and a two- or three-receiver common-source experiment. | Measured advantage in efficiency, regulation, simplicity or robustness against a stated baseline. |
| Subsequent application research | One selected process demonstrator, such as atomization or cooling, with complete balances. | Reproducible improvement in the actual process outcome, with all auxiliary inputs counted. |
| Parallel fundamental research | Complete reconstruction and critique of the wave and orbital hypotheses. | Independently specified parameters and a prediction that can fail; no inference from a fitted discrete sequence alone. |

These horizons are planning scenarios, not promised completion dates. The best next investment is the shared experimental and modelling foundation; industrial and foundational claims should advance on their own evidence.

### Open questions worth preserving

- Which measured coupling profiles provide both strong amplitude regulation and efficient useful power delivery?
- How does a useful load change phase compensation, capture and the set of available modes?
- Can a common source support independently useful receivers without destructive competition or excessive standby losses?
- When does the averaged description cease to predict the full system, especially near thresholds or under noise?
- Can any proposed microscopic or astronomical extension make a quantitative prediction that its adjustable indexing did not help select?

The first four questions extend [R08][R08], [R07][R07], [R04][R04] and the common-source proposals in [R01][R01] and [R02][R02]. The last addresses the additional claims in [R05][R05] and [R06][R06].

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
