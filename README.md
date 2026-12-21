# QME Exploration

**How can a 50 Hz magnetic drive sustain a pendulum that takes about two seconds to swing back and forth?**

[Explore the six angles](https://eurobotics-association.github.io/QME-Exploration/) · [Read the synthesis](research/SYNTHESIS.md) · [Find a paper](research/SOURCES.md) · [Review the simulator design](research/DESIGN.md)

![Six reported amplitudes in the 50 Hz example compared with ideal free-pendulum timing estimates. Numerical values and assumptions follow in the synthesis.](docs/angles.svg)

The magnet passes through a narrow region where the coil can do appreciable work. Its arrival phase and speed govern the energy exchanged. A slightly larger swing changes the timing of the next passage. When that change compensates for losses, the pendulum can settle into a sustained rhythm. Several rhythms can coexist at one drive setting.

Eurobotics Association studies **Quantum Macroscopic Effects (QME)** through the work of **Danil (Daniil) and Yakov Doubochinski** and their collaborators. Here *quantization* describes distinct macroscopic motions. Classical nonlinear dynamics can explain amplitude selection. Separate evidence is needed for claims about microscopic action, planetary orbits or energy savings.

## What we can check today

| Question | Finding and source |
|---|---|
| Can the swing regulate itself? | [Penner, both brothers and Kozakov (1972)](research/SOURCES.md#r13) report sustained motion over 24 hours and a separate supply variation test. [Vainshtein and Yakov (1978)](research/SOURCES.md#r08) analyse compensation through phase changes. We want to measure recovery time, drift and the limits of this behaviour. |
| How close is a simple timing model? | In [Tennenbaum’s Table 2](https://21sci-tech.com/2006_articles/Amplitude.W05.pdf#page=12), all six reported angles exceed our [free-period estimates](research/SYNTHESIS.md#pendulum-timing-candidates-versus-the-published-table) by 1.14° to 7.19°. The table gives no error bars. This comparison alone cannot establish capture or stability. |
| Is the large gain a conversion efficiency? | The [1979 paper](research/SOURCES.md#r07) compares mechanical responses. For a useful device we must measure electrical input, useful output and losses at matched duty. See the [energy balance](research/SYNTHESIS.md#energy-conversion-and-energy-management). |
| Which ideas merit further tests? | [Regulated actuators, shared supplies, sensing and process engineering](research/SYNTHESIS.md#applications-and-social-value) have different success criteria. The [wave, orbital and action hypotheses](research/THEORY.md) have their own mathematical checks and unresolved problems. |

## Next experiment · the argumental pendulum

This release contains research, calculations and a [simulator specification](research/DESIGN.md). The first implementation will test **one geometry, one drive and eight release phases** using a standard numerical integrator. Capture, decay and switching are all informative. Test convergence and energy balance before adding controls to an interface. Then compare a calibrated apparatus under load, followed by two receivers sharing a source.

## Reproduce the calculations

Run from the root with Python 3.12. The timing and mechanical response checks use only the standard library. The separate theory checks use NumPy and SciPy.

~~~sh
python analysis/reproduce_checks.py > timing-local.json
python -m venv .venv
.venv/bin/python -m pip install -r analysis/requirements-review.txt
.venv/bin/python analysis/review_14_15.py --output theory-local.json
~~~

Compare the results with [checks.json](analysis/checks.json) and [review_14_15.json](analysis/review_14_15.json). Allow for platform rounding and software versions. These are mathematical checks. No forced trajectory solver or new laboratory measurements are included.

## Read, replicate or contribute

The [source guide](research/SOURCES.md) covers R01–R15 and S01–S06, including translations and incomplete records. Use these identifiers with the original author, page, figure or equation. Distinguish reported observations, new calculations and proposals when quoting this work. Consult the [contribution guide](CONTRIBUTING.md) to submit a correction, propose an experiment or preview the site.

Original writing and graphics use CC BY 4.0. Original code uses MIT. Third-party works and media remain with their respective rights holders. See [rights and reuse](LICENSE.md).
