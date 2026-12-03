"""Run the BAM ST3025 in MuJoCo, optionally replay the published holdout."""

import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import mujoco
import numpy as np
from bam.model import load_model
from bam.mujoco import Simulator
from bam.testbench_mujoco import Pendulum

ROOT = Path(__file__).resolve().parent
DATA_URL = ("https://github.com/i1Cps/duck_mini_pro_headless/releases/download/"
            "st3025-bam-data-v1/waveshare_st3025_raw.zip")
DATA_HASH = "ae103fe4f05d825005944a860c5de0a0505cd629698b3b54f1f8ff0404120017"
DT = 0.005
MOTOR = "waveshare_st3025"
MODELS = ("m1", "m6")


def predict(log, model_name):
    params = ROOT / "models" / f"{model_name}.json"
    model = load_model(str(params))
    simulation = Simulator(model)
    positions, _, _ = simulation.rollout_log(log)
    degrees = np.rad2deg(np.asarray(positions).reshape(-1))
    if len(degrees) != len(log["entries"]) or not np.isfinite(degrees).all():
        raise ValueError(f"Invalid {model_name} trajectory")
    return degrees


def demo(output):
    duration = 5.0
    time = np.arange(0, duration, DT)
    targets = 0.62 * np.sin(np.pi * time) + 0.16 * np.sin(3 * np.pi * time)
    profiles = []
    for mass in (0.004, 0.528):
        log = dict(motor=MOTOR, mass=mass, arm_mass=0.055, length=0.205, kp=8, vin=12.0, dt=DT,
                   entries=[dict(position=0.0, speed=0.0, goal_position=float(q), torque_enable=True)
                            for q in targets])
        guesses = {}
        for name in MODELS:
            guesses[name] = predict(log, name)
        spec = Pendulum(log).build_spec()
        spec.body("pendulum").explicitinertial = True
        spec.option.timestep = DT
        xml = spec.to_xml()
        assert mujoco.MjModel.from_xml_string(xml).nu == 1
        (output / f"pendulum-{mass:g}kg.xml").write_text(xml, encoding="utf-8")
        profiles.append(dict(mass_kg=mass, columns=["time_s", "target_deg", "m1_deg", "m6_deg"],
                             points=np.round(np.column_stack((time, np.rad2deg(targets), *guesses.values()))[::10], 4).tolist()))
        with (output / f"simulated-{mass:g}kg.csv").open("w", newline="", encoding="utf-8") as stream:
            csv.writer(stream).writerows([profiles[-1]["columns"],
                                          *np.column_stack((time, np.rad2deg(targets), *guesses.values())).tolist()])
    return dict(evidence="simulation", motor=MOTOR, voltage_v=12.0, arm_length_m=0.205, gain_p=8,
                mujoco=mujoco.__version__, profiles=profiles)


def replay(archive):
    if sha256(archive.read_bytes()).hexdigest() != DATA_HASH:
        raise ValueError("Source ZIP SHA-256 differs from the published release digest.")
    results = []
    with ZipFile(archive) as records:
        for path in sorted(records.namelist()):
            if not path.endswith(".json"):
                continue
            raw = json.loads(records.read(path))
            if raw["kp"] != 8:
                continue
            if raw["motor"] != MOTOR:
                raise ValueError(f"Incorrect source motor in {path}.")
            samples = raw["entries"]
            times = np.asarray([sample["timestamp"] for sample in samples])
            if not np.isfinite(times).all() or np.any(np.diff(times) <= 0):
                raise ValueError(f"Invalid timeline in {path}.")
            t = np.arange(times[0], times[-1], DT)
            interpolated = {key: np.interp(t, times, [row[key] for row in samples])
                            for key in ("position", "speed", "goal_position", "torque_enable")}
            entries = [dict(position=q, speed=v, goal_position=target, torque_enable=enabled > .5)
                       for q, v, target, enabled in zip(*interpolated.values(), strict=True)]
            log = {**raw, "dt": DT, "entries": entries}
            reference = np.rad2deg(interpolated["position"])
            mae = {name: round(float(np.mean(np.abs(predict(log, name) - reference))), 5)
                   for name in MODELS}
            results.append(dict(file=Path(path).name, samples=len(t),
                                mass_kg=raw["mass"], arm_mass_kg=raw["arm_mass"],
                                length_m=raw["length"], supply_v=raw["vin"], trajectory=raw["trajectory"], mae_deg=mae))
    if not results:
        raise ValueError("No held-out trials found.")
    return dict(evidence="robotasset_software_replay", source=DATA_URL, sha256=DATA_HASH,
                engine=f"MuJoCo {mujoco.__version__}", holdout_kp=8, step_s=DT, trials=results,
                mean_trial_mae_deg={name: round(float(np.mean([row["mae_deg"][name] for row in results])), 4)
                                    for name in MODELS},
                lower_mae_m6=sum(row["mae_deg"]["m6"] < row["mae_deg"]["m1"] for row in results))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=Path("out"))
    parser.add_argument("--archive", type=Path, help="path to the original data ZIP")
    parser.add_argument("--fetch-holdout", action="store_true", help="fetch the original ZIP and run its holdout")
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    archive = args.archive
    if args.fetch_holdout and archive is None:
        archive = args.out / "waveshare_st3025_raw.zip"
        if not archive.is_file():
            with urlopen(DATA_URL, timeout=45) as response:
                data = response.read(5_000_000)
            if sha256(data).hexdigest() != DATA_HASH:
                raise ValueError("Downloaded ZIP failed the published SHA-256 check.")
            archive.write_bytes(data)
    (args.out / "simulation.json").write_text(json.dumps(demo(args.out), indent=2) + "\n", encoding="utf-8")
    if archive:
        report = replay(archive)
        (args.out / "holdout.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(f"{len(report['trials'])} holdout trials; mean trial MAE {report['mean_trial_mae_deg']} deg")
    print(f"ST3025 MuJoCo results written to {args.out}")
