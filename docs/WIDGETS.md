# Interactive exercises

Run `python3 tests/preview/widget_preview.py` from the project root and open [the preview](http://127.0.0.1:8765/). The standalone page uses synthetic examples and stores no learner records. Faculty verification is pending. Do not use the demonstrations for clinical decisions.

## Physiology (MBBS-036)

Import `mountPhysiologyChart` from the compiled `charts.bundle.js` alongside `widgets.css`. Pass a container and an optional configuration with `mode` and a formative `question` for that mode. A question contains a prompt and options with a label, correct flag and feedback. Call `destroy()` before replacing the widget.

The seven modes are `sigmoid`, `spirometry`, `waveform`, `pv`, `wiggers`, `action` and `ecg`. Native range inputs work with the arrow keys. Compare the current solid trace with the dashed default, or expand an individual data table for all samples. Each baseline includes its own horizontal coordinates so a changing loop width or spike duration remains readable.

The diagrams use original simplified shapes and illustrative units. The [ventricular loop](https://cvphysiology.com/cardiac-function/cf024) and time panels share one cardiac cycle. The Wiggers view shows selected signals only. The [neuronal spike](https://www.ncbi.nlm.nih.gov/books/NBK538143/) uses piecewise linear segments. The [ECG layout](https://www.ncbi.nlm.nih.gov/books/NBK594493/) uses synthetic lead projections with arbitrary gain and no diagnostic calibration. No patient traces or reference ranges are included.
