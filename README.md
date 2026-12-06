# HeOCR for Android

An in-development, offline Hebrew OCR app for Android. The app is not yet available.

The first version is planned to read photos, scans and PDFs on the device and export text and HeOCR records. It will use Kotlin, Compose, Tesseract and ONNX Runtime; no network permission or runtime model downloads are planned.

## Model integrity

`models/manifest.json` records the model pins from [HeOCR's registry](https://github.com/HeOCR/heocr/blob/afb590900d02671573282bc7266862e72f322700/src/heocr/models.py) and [order network](https://github.com/HeOCR/heocr/blob/afb590900d02671573282bc7266862e72f322700/src/heocr/ocr/ordernet.py). Supply the five files locally using the names in the manifest and run `python3 tools/verify_models.py DIRECTORY`. The verifier reads local files only; it does not fetch weights. These pins are not a completed license or provenance audit and are not yet integrated into an Android build.

Run the verifier tests with `python3 -m unittest discover -s tests`.
