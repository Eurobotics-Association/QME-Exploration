# Contributing to QME Exploration

Use a GitHub issue for a question, a measured result or a proposed replication. A pull request should address one question and describe how to verify the change.

- For a source correction, identify the [source](research/SOURCES.md), edition, page and equation. Give a publisher or persistent link if available. Keep translations tied to their original.
- For an experiment, include the apparatus, units, drive and phase conventions, calibration, uncertainty, control runs and unsuccessful releases. Label new data separately from published values.
- For a computation, record model, versions, initial conditions, commands, tolerances and convergence checks. Read the [design](research/DESIGN.md) before extending it. Future software should run without the website.
- Submit only material you can share under the [project terms](LICENSE.md). Link to third-party publications. Leave out scans, third-party illustrations, personal correspondence and identifying details.
- Keep claims proportional to evidence. Explain what result would change your conclusion.

## Preview the website

The static site in `docs/` uses HTML, CSS, JavaScript and SVG. [QME-Lab](docs/lab/README.md) runs its downloadable Python code in a worker. For a solver change, run the control tests, update the version and regenerate the saved example from the baseline. Verify a fresh browser run as well as native results. Run `python -m http.server 8000 --bind 127.0.0.1 --directory docs` and open <http://127.0.0.1:8000/>. Check the six selections against [checks.json](analysis/checks.json), keyboard navigation, narrow screens and the page with scripts disabled.

Edit the site on `main`. The publication branch `gh-pages` contains the contents of `docs/` at its root. Publish only reviewed site files, preserving the existing branch history. Verify the served page after deploying.
