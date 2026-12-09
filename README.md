# Phynectra Robotics — Waveshare ST3025 Reproducible Simulation & Replay Kit

Reproducible MuJoCo 3.3.7 simulation example, pinned BAM actuator parameters (`M1` / `M6`), and 35-trial single-axis holdout software replay for the **Waveshare ST3025** serial-bus servo (SKU `24702`).

- **Phynectra V2 Canonical Page**: https://phynectra.com/en/entities/waveshare-st3025?version=1
- **Phynectra Entity ID**: `phynectra:entity:waveshare:24702` (`version: 1`)
- **BAM M6 Asset ID**: `phynectra:robotics:waveshare-st3025-m6` (`version: M05-A01-RC2`)
- **Machine Discovery**: https://phynectra.com/.well-known/phynectra.json · [OpenAPI](https://phynectra.com/openapi.json) · [Machine Access](https://phynectra.com/machine)

## Try It Locally

Clone this public repository (no Phynectra account required). Use Python 3.12 in a virtual environment:

```sh
cd example
python -m pip install -r requirements.txt
python run.py
python run.py --fetch-holdout
```

The first command runs a synthetic trajectory prediction. `--fetch-holdout` downloads the bench recording archive directly from the original publisher (`i1Cps`), verifies its SHA-256 digest (`ae103fe4f05d825005944a860c5de0a0505cd629698b3b54f1f8ff0404120017`), and replays the 35 held-out `P=8` pendulum runs in MuJoCo 3.3.7:
- **BAM M1**: mean per-trial joint-angle MAE **1.5302°**
- **BAM M6**: mean per-trial joint-angle MAE **1.1373°** (lower MAE than M1 on **20 of 35** runs)

[Per-trial replay report](example/verification.json) · [Measurement conditions & manifest](example/manifest.json)

## Programmatic Access via Phynectra V2 API

```bash
curl -sS "https://phynectra.com/api/v1/catalog/entities/waveshare-st3025?version=1"
curl -sS "https://phynectra.com/api/v1/catalog/knowledge/st3025-bam-m6?version=M05-A01-RC2"
```

## One Measured Trajectory and Its Software Replay

![ST3025 third-party encoder trace and Phynectra BAM M6 software replay for source trial 20260709_031039](./st3025-evidence-m02.png)

Chart shows source trial `waveshare_st3025_m0.528_L0.205_kp8_sin_sin_r1_20260709_031039.json` (`0.528 kg` payload, `12.2 V`, `P=8`, single-axis pendulum).

## Evidence Role, Sources & Rights

- **BAM parameters & upstream code (`Apache-2.0`)**: [Rhoban/bam @ `279c4828`](https://github.com/Rhoban/bam/tree/279c4828c466e7e19b631c45203b0e3582be9869), credit BAM contributors including Theo Moore-Calters. See [example/LICENSE-BAM.txt](example/LICENSE-BAM.txt) and [example/NOTICE.txt](example/NOTICE.txt).
- **Original bench recordings (external link only — NOT redistributed here)**: [i1Cps release `st3025-bam-data-v1`](https://github.com/i1Cps/duck_mini_pro_headless/releases/tag/st3025-bam-data-v1). Raw measurements remain at the upstream release because redistribution rights are unverified.
- **Manufacturer specifications**: [Waveshare ST3025 Wiki](https://www.waveshare.com/wiki/ST3025_Servo).
- **Phynectra software replay & metadata (`CC-BY-4.0`)**: Derived software comparison against published bench curves in MuJoCo 3.3.7 (not new physical testing). Hardware revision, firmware revision, OEM manufacturing entity, thermal derating, and whole-robot closed-loop validation remain unverified. See [LICENSES.md](LICENSES.md) for per-file terms.

## Entity Knowledge

- [Waveshare ST3025 Entity Record](entities/actuators/waveshare-st3025/README.md) · [Open Asset Manifest (`asset.json`)](entities/actuators/waveshare-st3025/asset.json)
- [Phynectra Physical Knowledge Index](https://github.com/phynectra/physical-knowledge) · [contact@phynectra.com](mailto:contact@phynectra.com)
