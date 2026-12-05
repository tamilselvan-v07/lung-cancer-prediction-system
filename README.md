# Lung Cancer Prediction System

An AI-based research prototype that combines **machine learning and deep learning** to explore lung cancer prediction using survey data and CT scan images.

## Project Overview

The Lung Cancer Prediction System is a college research project developed to demonstrate how Artificial Intelligence can be applied to healthcare-related data.

The system includes two prediction modules:

- **Survey-Based Prediction:** Uses machine learning to analyze survey features related to lung cancer.
- **CT Image-Based Prediction:** Uses a convolutional neural network (CNN) to classify CT scan images into Benign, Malignant, or Normal categories.

A web-based interface allows users to interact with both prediction modules through a single application.

> **Disclaimer:** This project is an educational research prototype. It is not a medical diagnostic tool and must not be used to make medical decisions. Its models have not been clinically validated.

## Features

- Survey-based lung cancer prediction
- CT scan image classification
- Machine learning model using scikit-learn
- CNN-based image classification using PyTorch
- Flask prediction API
- Spring Boot web application
- Separate prediction modules for survey data and CT images
- Trained model integration
- Simple web interface

## Technology Stack

| Component | Technology |
|---|---|
| Programming Languages | Python, Java |
| Machine Learning | scikit-learn |
| Deep Learning | PyTorch, Torchvision |
| Backend API | Flask |
| Web Application | Spring Boot |
| Frontend | HTML, CSS, JavaScript |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib, PyTorch |

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Spring Boot Application]
    C --> D[Flask Prediction API]

    D --> E[Survey Prediction]
    D --> F[CT Image Prediction]

    E --> G[Machine Learning Model]
    F --> H[CNN Model]

    G --> I[Prediction Result]
    H --> I
    I --> C
    C --> B
```

## Project Structure

```text
Lung-Cancer-Prediction/
│
├── app/
│
├── models/
│   ├── cnn_best.pth
│   └── tuned_logistic_regression.joblib
│
├── notebooks/
│
├── reports/
│
├── src/
│   ├── ml/
│   │   ├── prediction_api.py
│   │   └── predict_tabular.py
│   │
│   └── deep_learning/
│       └── predict_ct_image.py
│
├── lung-cancer-system/
│   ├── src/
│   ├── pom.xml
│   └── mvnw.cmd
│
├── .gitignore
└── README.md
```

*Note: Dataset files and virtual environments are excluded from the Git repository.*

## Datasets

### 1. Survey Dataset

The survey dataset contains features related to lifestyle and health factors associated with lung cancer.

Source: [Lung Cancer Dataset – Hugging Face](https://huggingface.co/datasets/nateraw/lung-cancer)

### 2. CT Scan Dataset

The CT image classification module uses the IQ-OTH/NCCD lung cancer CT scan dataset.

Source: [IQ-OTH/NCCD Lung Cancer Dataset – Mendeley Data](https://data.mendeley.com/datasets/bhmdr45bh2/4)

The dataset contains CT scan images categorized as:

- Benign
- Malignant
- Normal

Dataset files are not included in this repository. Please download them from their original sources and follow the applicable dataset licenses and attribution requirements.

## Model Information

### Survey-Based Model

A tuned Logistic Regression model is used for survey-based prediction.

The model was trained using processed survey data and saved in Joblib format.

### CT Image-Based Model

A Convolutional Neural Network (CNN) was developed using PyTorch for CT image classification.

The CNN predicts one of three image categories:

- Benign
- Malignant
- Normal

The trained model is saved as a PyTorch checkpoint.

## Installation and Setup

### Prerequisites

Install the following:

- Python 3.10 or compatible version
- Java JDK compatible with the Spring Boot project
- Git
- Windows PowerShell

### Step 1: Clone the Repository

```powershell
git clone https://github.com/tamilselvan-v07/lung-cancer-prediction-system.git
```

```powershell
cd lung-cancer-prediction-system
```

### Step 2: Set Up Python Environment

Install the required Python packages in an environment that supports PyTorch:

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```powershell
pip install flask pandas numpy scikit-learn joblib pillow torch torchvision
```

For GPU acceleration, install a PyTorch build compatible with your NVIDIA GPU and CUDA environment. CPU inference can also be used if GPU support is unavailable.

### Step 3: Start the Flask Prediction API

Open a terminal in the project root and run:

```powershell
python src\ml\prediction_api.py
```

The prediction API runs at:

```text
http://127.0.0.1:5000
```

### Step 4: Start the Spring Boot Application

Open a second terminal:

```powershell
cd lung-cancer-system
```

Run the application:

```powershell
.\mvnw.cmd spring-boot:run
```

The web application runs at:

```text
http://localhost:8080
```

Make sure the Flask API is running before using the prediction features in the web application.

## API Endpoints

| Endpoint | Purpose |
|---|---|
| `/api/predict` | Survey-based prediction |
| `/api/ct/predict` | CT image-based prediction |

The CT prediction endpoint accepts an uploaded image using the multipart form field `image`.

## Research Results

The models were evaluated using a dataset split for experimentation.

The CT model achieved approximately **75.76% accuracy** and a **0.6198 macro F1-score** on the project's image-level test split.

These results are preliminary and do not demonstrate clinical accuracy or suitability for real-world diagnosis.

The dataset does not provide reliable patient identifiers for the project's split, so images may not be fully independent at the patient level. This is an important limitation when interpreting the results.

## Limitations

- The system is intended for educational and research purposes only.
- Survey data may contain self-reported or unverified labels.
- CT image classification is based on a limited dataset.
- Image-level splitting may not prevent patient-level data leakage.
- The model may perform differently on images from other hospitals or scanners.
- Predictions should not be interpreted as medical advice.

## Future Enhancements

- Improve model performance and class-wise recall
- Use patient-level dataset splitting when patient identifiers are available
- Evaluate with independent external datasets
- Improve model explainability
- Add more robust image preprocessing
- Conduct further research before any clinical application

## Author

**Tamilselvan V**

B.Tech – Artificial Intelligence and Data Science  
Kongu Engineering College

GitHub: [tamilselvan-v07](https://github.com/tamilselvan-v07)

## License and Attribution

This repository contains original project code and references to external datasets.

Please review the original dataset licenses before downloading, using, or redistributing dataset files. Dataset ownership and licensing remain with their respective creators.
