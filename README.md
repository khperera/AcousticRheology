# Acoustic rheometry: acquisition, calibration and signal analysis

Research notebooks for a PicoScope-based rheometry workflow: drive an oscillatory signal, acquire two channels, estimate amplitude/phase response, and apply sensor/system calibrations before interpreting the mechanical response.

The project sits at the boundary of instrument control, signal processing and experimental rheology.

<img src="docs/images/calibration.png" width="650" alt="Saved calibration plot showing gain against frequency for multiple voltage settings">

*Existing calibration output from Thign.ipynb, first code cell, third PNG output: gain versus frequency at several voltage settings. The image is copied unchanged from the notebook.*

## Try the signal-processing idea without hardware

Python 3.10+ is sufficient; this example uses only the standard library.

~~~sh
python examples/synthetic_transfer.py
python examples/synthetic_transfer.py --output demo-output/transfer.json
~~~

The example creates two synthetic, uniformly sampled channels and estimates their amplitude ratio and phase difference at a known frequency using a Fourier coefficient. With the defaults it recovers gain 0.4 and phase −30 degrees. It also writes the generated waveform CSV when an output path is supplied.

This small example illustrates a signal-processing step. It does not calibrate an instrument or estimate a material modulus.

## Notebook guide

| File | Start here for |
|---|---|
| [AcousticRheometer.ipynb](AcousticRheometer.ipynb) | PicoScope control, frequency sweeps, Fourier analysis and rheometer calculations. |
| [Thign.ipynb](Thign.ipynb) | Eddy-current/charge-amplifier calibration, spline fitting and response exploration. The historical filename is retained for existing references. |
| [docs/REPRODUCIBILITY.md](docs/REPRODUCIBILITY.md) | Hardware requirements, missing inputs and execution guidance. |

## Measurement workflow

~~~mermaid
flowchart TD
    A["Drive and acquire two channels"] --> B["Amplitude and phase extraction"]
    C["Sensor and amplifier calibration"] --> D["Correct measured response"]
    B --> D
    D --> E["Rheological interpretation"]
~~~

The notebooks include Python wrappers around the PicoSDK ps2000 interface, calibration splines and plotting routines. Hardware acquisition and offline calibration are interleaved in the historical notebook, so inspect the cell before executing it.

## Reproduction and status

Saved notebook plots can be inspected directly on GitHub. Full acquisition needs compatible PicoScope hardware/drivers, the experimental setup and calibration files that are not bundled here. Original local paths and exploratory cells remain in the research notebooks.

See the reproduction guide before connecting hardware. The new synthetic example is independent of those notebooks and is checked in CI.

The saved calibration plots document the original exploration; no instrument accuracy, calibrated operating range or material-model validation is claimed by this presentation pass.

## Attribution

The acquisition notebook contains a Pico Technology block-mode example with an existing copyright notice. Preserve that notice and consult the upstream SDK's terms when reusing it. No project-wide redistribution license is currently declared.
