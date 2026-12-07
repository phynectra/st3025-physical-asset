# Phynectra Robotics / ST3025 reproducible example

Phynectra Robotics is developing physical assets that robot teams can bring into simulation and hardware decisions. The proposed model package combines an executable model with traceable measurements, test conditions and replay evidence. The ST3025 reference is available to run today. Wider model and measurement coverage is open for early requests.

[Try the ST3025 example](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/parts/waveshare-st3025?utm_source=github&lp=simulation&v=outcome&utm_campaign=round1_us_sg&utm_content=st3025_readme#verified-st3025) · [Request a simulation model](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/request?intent=buy-model&entry=simulation&utm_source=github&lp=simulation&v=outcome&utm_campaign=round1_us_sg&utm_content=st3025_readme)

## Try it

Use **Code → Download ZIP** or clone this public repository. No Phynectra account is needed for this copy. Use Python 3.12 and activate a virtual environment before running the commands below.

```sh
cd example
python -m pip install -r requirements.txt
python run.py
python run.py --fetch-holdout
```

The first run produces model predictions for a synthetic command. The replay command fetches the bench archive from its original publisher, checks the archive digest and evaluates the fits against the author's 35 held-out P=8 runs. Mean per-trial joint-angle MAE was 1.5302° for M1 and 1.1373° for M6. M6 had lower MAE on 20 of 35 runs. [Per-trial replay report](example/verification.json) · [Measurement conditions and manifest](example/manifest.json).

## One measured trajectory and its replay

![ST3025 third-party encoder trace and Phynectra BAM M6 software replay for source trial 20260709_031039](./st3025-evidence-m02.png)

The chart uses source trial `waveshare_st3025_m0.528_L0.205_kp8_sin_sin_r1_20260709_031039.json` (0.528 kg load, 12.2 V, P = 8). The bench image is an illustration. The 1.53° (M1) and 1.14° (M6) figures summarize all 35 held-out trials from the documented single-joint setup. [Inspect the per-trial results](example/verification.json) or [request a model for a different part or condition](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/request?intent=buy-model&entry=assets&lp=simulation&v=outcome&utm_source=github&utm_campaign=round1_us_sg&utm_content=m02_final_p12_github).

## Sources and rights

- [BAM source and parameters at commit 279c4828](https://github.com/Rhoban/bam/tree/279c4828c466e7e19b631c45203b0e3582be9869) and [upstream Apache-2.0 license](https://github.com/Rhoban/bam/blob/279c4828c466e7e19b631c45203b0e3582be9869/LICENSE). Credit BAM contributors, including Theo Moore-Calters for ST3025 work. The bundled [BAM license](example/LICENSE-BAM.txt) and [NOTICE](example/NOTICE.txt) identify the upstream files and their provenance.
- [Original bench release](https://github.com/i1Cps/duck_mini_pro_headless/releases/tag/st3025-bam-data-v1), published by i1Cps. The original measurements remain at the upstream release. This repository includes derived predictions and software replay results.
- [Waveshare part documentation](https://www.waveshare.com/wiki/ST3025_Servo). This is the source for manufacturer specifications.
- Phynectra performed the software replay under its former project name, RobotAsset. The bench records describe the fixture and position-control settings, including a supply setting of 11.8–12.2 V. Hardware and firmware revisions are unspecified. The evidence covers single-joint angle response under the documented conditions. Whole-robot behavior, power and thermal performance require separate validation.

## Request physical assets for your robot

- Start with a model number or part type. [Request a missing part](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/request?intent=new&utm_source=github&lp=research&v=outcome&utm_campaign=round1_us_sg&utm_content=st3025_readme)
- Request a measurable property or a test condition for a part. [Request measurement data](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/request?intent=buy-data&entry=assets&utm_source=github&lp=assets&v=outcome&utm_campaign=round1_us_sg&utm_content=st3025_readme)
- Explore early access to a shared library of physical assets and models. [Request library access](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/request?intent=asset-library&entry=assets&utm_source=github&lp=assets&v=outcome&utm_campaign=round1_us_sg&utm_content=st3025_readme)
- You can also email us with the asset or licensing option your team needs. [Contact Phynectra Robotics](mailto:contact@phynectra.com)

If you run the ST3025 kit, you can log the result separately. [Report a run or integration](https://robotasset.qinhuanfireflyhk.chatgpt.site/en/request?intent=golden-trial&entry=part&part=waveshare-st3025&category=actuators&utm_source=github&lp=simulation&v=outcome&utm_campaign=round1_us_sg&utm_content=st3025_readme)

## Contact

[Phynectra Robotics website](https://robotasset.qinhuanfireflyhk.chatgpt.site/en) · [contact@phynectra.com](mailto:contact@phynectra.com)

## Entity knowledge

[Waveshare ST3025 entity record](entities/actuators/waveshare-st3025/README.md). Start with the pinned model, 35-trial holdout and the applicability limits.
