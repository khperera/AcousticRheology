"""Demonstrate a known-frequency channel transfer estimate without hardware."""
import argparse
import cmath
import csv
import json
import math
from pathlib import Path


def coefficient(values, cycles):
    count = len(values)
    return 2 * sum(value * cmath.exp(-2j * math.pi * cycles * k / count)
                   for k, value in enumerate(values)) / count


def demonstrate(samples=2048, cycles=8, gain=0.4, phase_deg=-30.0):
    if samples < 8 or not 0 < cycles < samples / 2:
        raise ValueError("Use at least 8 samples and a positive, sub-Nyquist integer cycle count.")
    if not math.isfinite(gain) or gain <= 0 or not math.isfinite(phase_deg):
        raise ValueError("Gain must be finite and positive; phase must be finite.")
    phase = math.radians(phase_deg)
    reference = [0.1 + math.sin(2 * math.pi * cycles * k / samples) for k in range(samples)]
    response = [-0.2 + gain * math.sin(2 * math.pi * cycles * k / samples + phase)
                for k in range(samples)]
    ratio = coefficient(response, cycles) / coefficient(reference, cycles)
    result = {
        "kind": "synthetic known-frequency demonstration",
        "samples": samples, "cycles": cycles,
        "expected_gain": gain, "estimated_gain": abs(ratio),
        "expected_phase_deg": math.degrees(cmath.phase(cmath.exp(1j * phase))),
        "estimated_phase_deg": math.degrees(cmath.phase(ratio)),
        "phase_convention": "response minus reference",
        "scope": "Channel transfer only; no physical calibration or material modulus.",
    }
    return result, reference, response


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=2048)
    parser.add_argument("--cycles", type=int, default=8)
    parser.add_argument("--gain", type=float, default=0.4)
    parser.add_argument("--phase-deg", type=float, default=-30)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result, reference, response = demonstrate(args.samples, args.cycles, args.gain, args.phase_deg)
    except ValueError as exc:
        parser.error(str(exc))
    text = json.dumps(result, indent=2, allow_nan=False) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text, encoding="utf-8")
        with args.output.with_suffix(".csv").open("w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(["sample", "reference_synthetic", "response_synthetic"])
            writer.writerows((i, a, b) for i, (a, b) in enumerate(zip(reference, response)))
    print(text, end="")


if __name__ == "__main__":
    main()
