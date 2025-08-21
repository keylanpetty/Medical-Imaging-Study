# Medical Imaging Study Projects

This repo contains a 4-week study plan on medical imaging, with projects focused on DICOM processing, preprocessing, segmentation, and machine learning.

## Projects
1. **DICOM Explorer** – Load & inspect DICOMs, anonymize metadata, reconstruct 3D volumes.
2. **Preprocessing Pipeline** – Normalize, denoise, and resample CT/MRI scans.
3. **Organ Segmentation** – Classical image processing (Otsu threshold, morphology) for lung/brain tumor segmentation.
4. **End-to-End Demo** – Streamlit app for uploading DICOMs and running preprocessing + segmentation.

## Tech Stack
- Python, Jupyter
- pydicom, SimpleITK, scikit-image, OpenCV
- PyTorch & MONAI (deep learning)
- Streamlit (demo app)

## Data
All datasets are publicly available:
- TCIA (LIDC-IDRI), LUNA16, BraTS, NIH Chest X-ray.

## Getting Started
```bash
git clone https://github.com/<your-username>/medical-imaging-study.git
cd medical-imaging-study
pip install -r requirements.txt

