# Reproduction and hardware notes

## Offline entry point

python examples/synthetic_transfer.py generates a known two-channel sinusoid and estimates its transfer ratio at one Fourier bin. There are an integer number of cycles, uniform samples and no spectral leakage in this example.

Real signals can require detrending, windowing, leakage checks and uncertainty estimates. The idealized example is not a replacement for the notebook's experiment-specific calibration.

The phase convention is response minus reference: a negative value means the response lags the reference. The example's gain is a channel-amplitude ratio, not displacement, force or modulus.

## Historical acquisition notebook

AcousticRheometer.ipynb defines MicroController and Rheometer classes and uses picosdk.ps2000. Hardware work requires the correct PicoSDK driver/runtime, a compatible device and the original signal/sensor connections.

Several cells call the signal generator or acquire from hardware. Review the requested voltage, offset, frequency and measurement setup before execution. The notebook is not an unattended hardware-control application.

MicroController.setSignalGenFreq currently skips reconfiguration when only frequency matches; voltage/offset-only changes can therefore be missed. That legacy behavior should be corrected and tested against the real device before using it in a new measurement campaign.

## Calibration inputs

The acquisition cells refer to CalibrationFiles paths for charge-amplifier, eddy-current, settings and total-phase calibration. These files are not in the repository. Thign.ipynb also contains machine-specific CSV/XLSX locations. Repoint them only to calibration records appropriate to the actual setup.

Notebook imports include NumPy, pandas, SciPy, Matplotlib, seaborn and PicoSDK. Original versions were not recorded. The notebooks preserve saved outputs and some experimental state, so a fresh kernel and explicit input inventory are important.

## Figure provenance

docs/images/calibration.png is the third PNG in the first code cell of Thign.ipynb, extracted from the committed notebook without rerunning or modifying the plot. The trace is a historical calibration example, not an independent validation dataset.
