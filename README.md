# 🌿 LeafAI: Plant Disease Detection

Upload a leaf photo and get a diagnosis, a confidence score, the top three predictions and a treatment suggestion. Built with Python and Streamlit.

![Home page](docs/screenshots/home.jpg)

## Highlights

- **Trained model:** MobileNetV2 transfer learning on PlantVillage, **92.67% validation accuracy** across 15 pepper, potato and tomato classes.
- **Always runs:** with no model installed, the app falls back to a lightweight colour-feature classifier (demo mode), so it works with just three small dependencies.
- **Clear interface:** sticky navbar, three pages (Home, Detect, How It Works), five built-in demo leaves, mobile-friendly layout.
- **Honest output:** a warning appears when confidence is low.

![Example result](docs/screenshots/result.jpg)

## Quick start (demo mode)

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Use the trained model

```bash
pip install -r requirements-train.txt

# 1. Download PlantVillage: https://www.kaggle.com/datasets/emmarex/plantdisease
#    Extract so the class folders are in ./dataset/PlantVillage/PlantVillage/

# 2. Train
python train.py --fast     # quick preset: smaller images, fewer epochs, no fine-tuning
python train.py            # full run (about 2 minutes per epoch on a typical CPU)
#    Options: --data PATH  --img-size N  --epochs N  --finetune-epochs N  --max-per-class N

# 3. Run: the app picks up model/plant_disease_model.keras automatically
streamlit run app.py
```

`train.py` writes `model/plant_disease_model.keras` and `model/class_labels.json`. The Detect page shows a badge saying which engine is active. Delete the `model/` folder to go back to demo mode.

## How it works

The Detect page sends the image to `predict()` in `classifier.py`:

1. If `model/plant_disease_model.keras` exists, **MobileNetV2** predicts the class.
2. If it is missing or fails to load, the **colour-feature engine** takes over. It reduces the image to six values (mean hue, saturation, brightness, and brown, bright and dark pixel ratios) and scores the distance to seven hand-set disease profiles.
3. The class name is matched to a description, severity and treatment, and the top three results are shown.

![How it works](docs/screenshots/how-it-works.jpg)

### Trained model

| Item | Value |
| --- | --- |
| Base | MobileNetV2, ImageNet weights, frozen |
| Head | Global average pooling, batch norm, Dense 256 (ReLU), Dropout 0.4, Dense 15 (softmax) |
| Data | PlantVillage, up to 500 images per class: 5,620 train / 1,405 validation |
| Input | 224 × 224 RGB |
| Best validation accuracy | 92.67% (epoch 19 of 20) |

**Classes (15):** pepper bacterial spot and healthy; potato early blight, late blight and healthy; tomato bacterial spot, early blight, late blight, leaf mold, Septoria leaf spot, spider mites, target spot, yellow leaf curl virus, mosaic virus and healthy.

### Demo mode conditions (7)

Healthy leaf, early blight, late blight, powdery mildew, bacterial leaf spot, leaf rust and citrus greening (HLB).

## Project structure

```
├── app.py              Home page
├── pages/
│   ├── 1_Detect.py     Upload / demo leaf, diagnosis, top 3
│   └── 2_How_It_Works.py
├── ui.py               Shared theme, navbar, footer
├── classifier.py       Trained-model and colour-heuristic engines
├── train.py            MobileNetV2 training script
├── requirements.txt            Demo mode (Streamlit, Pillow, NumPy)
├── requirements-train.txt      Adds TensorFlow for training / the trained model
└── docs/               Screenshots and the project report (PDF)
```

## Limitations

- Recognises only the 15 trained classes; other plants will be mislabelled.
- PlantVillage photos have plain backgrounds, so accuracy on field photos will be lower than 92.67%.
- Visually similar diseases (for example early and late blight) can be confused.
- Demo mode is a colour heuristic and is unreliable on real photos.
- A first-pass suggestion, not a replacement for an expert diagnosis.

## Deploy

Streamlit Community Cloud: connect this repository, set the main file to `app.py` and Python to 3.12. For the trained model, commit `model/` and use `requirements-train.txt` as the requirements file (or add `tensorflow-cpu` to `requirements.txt`).

## Report

Full project report: [docs/LeafAI-Project-Report.pdf](docs/LeafAI-Project-Report.pdf)

## Author

Priyanshi Pankaj Patel
