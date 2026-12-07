# Waveshare ST3025 | Single-joint MuJoCo replay

Compare two BAM actuator fits against a documented ST3025 bench holdout. Use the results to decide whether this model and test envelope are close enough to your position-control task to justify further evaluation.

## Run and inspect

1. Download the pinned public GitHub kit and enter its `example/` directory. In a Python 3.12 virtual environment run `python -m pip install -r requirements.txt`, then `python run.py` for the built-in reference. [Pinned GitHub kit](https://github.com/phynectra/st3025-physical-asset/tree/2781abc5504d8bdca11b25ed2226a13e4426b8bd)
2. Run `python run.py --fetch-holdout` to retrieve the original measurement archive directly from its publisher and reproduce the holdout report with MuJoCo 3.3.7. The runnable kit checks the publisher archive SHA-256.
3. Inspect the [per-trial report](https://raw.githubusercontent.com/phynectra/st3025-physical-asset/2781abc5504d8bdca11b25ed2226a13e4426b8bd/example/verification.json) for original filename, supply, load, input trajectory and angle MAE. Match the conditions before reusing a result. The sample report is accessible without authentication.

Mean per-trial angle MAE across 35 trials was **1.5302° for M1** and **1.137308° for M6**. M6 had lower MAE in **20 of 35** trials. These are Phynectra software predictions compared with third-party position records. The experiment used one joint, P = 8, a documented 11.8–12.2 V supply and the recorded fixture loads and lever arms. Hardware and firmware revisions remain unspecified. Use a new reference measurement for another SKU, controller, fixture or whole robot.

[Machine-readable record](entity.json) · [Sources and file-level rights](SOURCES.md) · [Phynectra entity and evidence](https://phynectra.com/en/parts/waveshare-st3025) · [Request a model or report a missing condition](https://phynectra.com/en/request?intent=buy-model&entry=simulation&utm_source=github&utm_campaign=entity_distribution_m01&utm_content=st3025-github) · [Contact Phynectra Robotics](mailto:contact@phynectra.com)

[File-level license](LICENSES.md)
