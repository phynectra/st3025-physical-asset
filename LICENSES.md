# Per-File Licenses

This repository combines upstream Apache-2.0 actuator model files with Phynectra-authored documentation, structured metadata, and derived software replay reports. Apply licenses per file:

| Scope | License | Notes |
|---|---|---|
| `example/models/m1.json`, `example/models/m6.json`, `example/LICENSE-BAM.txt`, `example/NOTICE.txt` | `Apache-2.0` | Upstream Rhoban/BAM commit `279c4828c466e7e19b631c45203b0e3582be9869` (credit BAM contributors including Theo Moore-Calters). |
| `example/run.py`, `example/pendulum-*.xml` | `Apache-2.0` | Reproducible MuJoCo simulation harness. |
| `README.md`, `LICENSES.md`, `example/verification.json`, `example/manifest.json`, `example/simulation.json`, `entities/actuators/waveshare-st3025/*` | `CC-BY-4.0` | Phynectra Robotics documentation, structured metadata, and derived MuJoCo 3.3.7 software replay outputs. Attribute Phynectra Robotics and indicate changes. |
| Raw bench recordings (`waveshare_st3025_raw.zip`) | **Not redistributed** | Excluded because upstream redistribution rights are unverified. Fetch directly from `https://github.com/i1Cps/duck_mini_pro_headless/releases/tag/st3025-bam-data-v1`. |
