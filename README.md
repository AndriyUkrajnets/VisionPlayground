# VisionPlayground

A collection of small, independent Python examples for exploring OpenCV image and video processing, with a few computer-vision experiments. There is no single application entry point; run the example you want from the project root.

## Requirements

- Python 3.11
- The packages pinned in [`requirements.txt`](requirements.txt)

On Windows, create and set up a virtual environment from PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Run an example from the project root with:

```powershell
.\.venv\Scripts\python.exe basic.py
```

Most examples open an OpenCV window and wait for a key press. `rescale.py` displays a video and uses `d` to exit. Several scripts read files using paths relative to the current working directory, so run them from the project root.

## Examples

| Script | Description |
| --- | --- |
| `basic.py` | Image pixels, borders, and basic image operations |
| `read.py` | Read and display an image; includes commented-out video capture example |
| `draw.py` | Draw shapes on a blank image |
| `rescale.py` | Resize and display a video |
| `transformations.py` | Translate an image with an affine transform |
| `contours.py` | Threshold an image and find/draw contours |
| `bitwise.py` | Bitwise operations on simple shapes |
| `masking.py` | Create and apply a circular image mask |
| `smoothing.py` | Compare image smoothing filters |
| `thresh.py` | Simple and adaptive thresholding |
| `gradients.py` | Laplacian and Sobel image gradients |
| `histogram.py` | Calculate and plot a grayscale histogram |
| `spaces.py` | Convert images to grayscale and HSV color spaces |
| `splitimage.py` | Split and merge color channels |
| `fourier-transform.py` | Explore a discrete Fourier transform |
| `LocalBinaryPattern.py` | Minimal image-loading example |
| `Harris_Corner_Detection.py` | Detect and refine Harris corners |
| `Scale-Invariant_Feature_Transform.py` | Detect SIFT keypoints |
| `face_detect.py` | Detect faces using the included Haar cascade |
| `faces_train.py` | Train an LBPH face recognizer |
| `face_recognition.py` | Load the trained model and predict a face label |

## Face recognition

The face-recognition examples use the `Bruce_Li` label and expect local images in:

```text
Photos/
├── Bruce_Li/          # Training images
└── val/
    └── Bruce_Li/       # Validation images; the script currently reads 1.jpg
```

The cascade classifier file, `haar_face.xml`, is included in the repository. From the project root, train the model first:

```powershell
.\.venv\Scripts\python.exe faces_train.py
```

This creates `face_trained.yml`, `features.npy`, and `labels.npy`. Then run recognition:

```powershell
.\.venv\Scripts\python.exe face_recognition.py
```

The scripts expect the corresponding image folders to be present locally. The `Photos/` and `Videos/` folders are git-ignored and are not included when cloning the repository; supply your own images and videos as needed. Generated models, arrays, and image outputs are also ignored.
