
# LungCare AI – Lung Cancer Prediction System

An AI-based research prototype that combines **Machine Learning and Deep Learning** to explore lung cancer prediction using survey data and CT scan images.

The system integrates Python-based AI models with a Java Spring Boot web application and is publicly deployed on Render Cloud.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Java](https://img.shields.io/badge/Java-25-orange)
![Spring Boot](https://img.shields.io/badge/Spring%20Boot-4.1.2-green)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red)
![Flask](https://img.shields.io/badge/Flask-REST%20API-black)
![Docker](https://img.shields.io/badge/Docker-Containerization-blue)
![Render](https://img.shields.io/badge/Render-Deployed-success)
![Status](https://img.shields.io/badge/Status-Research%20Prototype-yellow)

## 🌐 Live Demo & Repository

| Resource | Link |
|---|---|
| Live Website | [LungCare AI](https://lung-cancer-prediction-system-gdiq.onrender.com) |
| GitHub Repository | [Source Code](https://github.com/tamilselvan-v07/lung-cancer-prediction-system) |
| Python Prediction API | [API Health Check](https://lung-cancer-prediction-api-161k.onrender.com/api/health) |
| Developer Profile | [Tamilselvan V](https://github.com/tamilselvan-v07) |

> Hosted on Render Cloud. Free instances may take some time to wake up after inactivity.

## 📖 Project Overview

LungCare AI is a college research project developed to demonstrate how Artificial Intelligence can be applied to healthcare-related data.

The system includes two independent prediction modules:

- **Survey-Based Prediction:** Uses machine learning to analyze survey features associated with lung cancer.
- **CT Image-Based Prediction:** Uses a Convolutional Neural Network (CNN) to classify CT scan images into Benign, Malignant, or Normal categories.

A unified web interface allows users to explore both prediction modules through a single application.

The application demonstrates the complete AI development lifecycle, including data preprocessing, model training, evaluation, backend integration, frontend development, containerization and cloud deployment.

> **Disclaimer:** This project is an educational research prototype. It is not a medical diagnostic tool and must not be used to make medical decisions. Its models have not been clinically validated.

## ✨ Features

- Survey-based machine learning prediction
- CT scan image classification
- Tuned Logistic Regression model
- CNN-based image classification using PyTorch
- Class-wise model score visualization
- CT image upload and preview
- Flask REST API integration
- Java Spring Boot web application
- Unified project dashboard
- HTML, CSS and JavaScript frontend
- GPU-supported local model training
- CPU-based cloud inference
- Docker-based Java deployment
- Public cloud hosting
- GitHub-based automatic deployment
- Educational research disclaimers

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Languages | Python, Java |
| Machine Learning | scikit-learn |
| Deep Learning | PyTorch, Torchvision |
| Survey Model | Logistic Regression |
| Image Classification | Convolutional Neural Network |
| AI Backend | Flask |
| Production Python Server | Gunicorn |
| Web Backend | Spring Boot |
| Frontend | HTML, CSS, JavaScript |
| Data Processing | Pandas, NumPy |
| Image Processing | Pillow, Torchvision |
| Model Storage | Joblib, PyTorch |
| Build Tool | Maven |
| Containerization | Docker |
| API Communication | REST API, HTTPS |
| Version Control | Git, GitHub |
| Cloud Hosting | Render |
| Development Environment | Visual Studio Code |
| Operating System | Windows 11 |

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Java Spring Boot Application]
    C --> D[Python Flask REST API]

    D --> E[Survey Prediction Module]
    D --> F[CT Image Prediction Module]

    E --> G[Logistic Regression Model]
    F --> H[CNN Model]

    G --> I[Prediction Results]
    H --> I

    I --> C
    C --> B
```

### Application Workflow

1. The user opens the web application.
2. The user selects Survey Analysis or CT Image Analysis.
3. The frontend collects survey inputs or an uploaded CT image.
4. Spring Boot receives the request.
5. Spring Boot forwards the request to the Flask prediction API.
6. The corresponding trained AI model processes the input.
7. The Flask API returns the model output.
8. Spring Boot forwards the result to the frontend.
9. The web interface displays the predicted class and class-wise model scores.

## 📁 Project Structure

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
│       ├── cnn_model.py
│       └── predict_ct_image.py
│
├── lung-cancer-system/
│   ├── .mvn/
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/
│   │   │   └── resources/
│   │   │       ├── static/
│   │   │       └── application.properties
│   │   └── test/
│   ├── Dockerfile
│   ├── .dockerignore
│   ├── pom.xml
│   ├── mvnw
│   └── mvnw.cmd
│
├── requirements.txt
├── .gitignore
└── README.md
```

> This is a simplified representation of the project structure. Dataset files, virtual environments and generated build files are excluded from the Git repository.

## 📊 Datasets

### 1. Survey Dataset

The survey dataset contains lifestyle and health-related features associated with lung cancer.

**Dataset Source:**

[Lung Cancer Dataset – Hugging Face](https://huggingface.co/datasets/nateraw/lung-cancer)

### Survey Features

- Gender
- Age
- Smoking
- Yellow fingers
- Anxiety
- Peer pressure
- Chronic disease
- Fatigue
- Allergy
- Wheezing
- Alcohol consumption
- Coughing
- Shortness of breath
- Swallowing difficulty
- Chest pain

### Data Preprocessing

| Parameter | Value |
|---|---:|
| Duplicate Records Removed | 33 |
| Records After Preprocessing | 276 |
| Input Features | 15 |
| Training Samples | 220 |
| Testing Samples | 56 |

### 2. CT Scan Dataset

The CT image classification module uses the IQ-OTH/NCCD lung cancer CT scan dataset.

**Dataset Source:**

[IQ-OTH/NCCD Lung Cancer Dataset – Mendeley Data](https://data.mendeley.com/datasets/bhmdr45bh2/4)

### Dataset Distribution

| Category | Images |
|---|---:|
| Benign | 120 |
| Malignant | 561 |
| Normal | 416 |
| Total | 1097 |

### Dataset Split

| Dataset | Images |
|---|---:|
| Training | 767 |
| Validation | 165 |
| Testing | 165 |
| Total | 1097 |

Dataset files are not included in this repository. Download them from their original sources and follow the applicable dataset licenses and attribution requirements.

## 🧠 Machine Learning Module

The survey prediction module uses machine learning algorithms to explore classification patterns in survey data.

### Algorithms Evaluated

- Logistic Regression
- Decision Tree
- Support Vector Machine (SVM)
- Random Forest

### Selected Model

**Tuned Logistic Regression**

The selected model was trained using processed survey data and saved in Joblib format.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | Logistic Regression |
| Tuned C Value | 0.01 |
| Input Features | 15 |
| Output Classes | YES, NO |
| Model Format | Joblib |

### Saved Model

```text
models/tuned_logistic_regression.joblib
```

## 🔬 Deep Learning Module

A Convolutional Neural Network (CNN) was developed using PyTorch to classify lung CT scan images.

### Image Categories

- Benign
- Malignant
- Normal

### CNN Configuration

| Parameter | Value |
|---|---|
| Framework | PyTorch |
| Model Type | CNN |
| Input Image Size | 224 × 224 |
| Input Channels | 3 |
| Batch Size | 16 |
| Output Classes | 3 |
| Trainable Parameters | 93,635 |
| Local Training Device | NVIDIA GeForce RTX 4050 |
| Cloud Inference Device | CPU |

### Saved Model

```text
models/cnn_best.pth
```

The trained model is loaded by the Flask prediction API for image classification.

## 📈 Research Results

### Machine Learning Model Comparison

The following results were obtained using the project's survey test split.

| Model | Accuracy | Balanced Accuracy |
|---|---:|---:|
| Logistic Regression | 87.50% | 92.71% |
| Decision Tree | 89.29% | 78.12% |
| Support Vector Machine | 91.07% | 89.58% |
| Random Forest | 92.86% | 90.62% |
| Tuned Logistic Regression | 91.07% | 94.79% |
| Tuned Random Forest | 92.86% | 90.62% |

The tuned Logistic Regression model was selected based on its balanced accuracy and performance across both survey classes.

### Selected Survey Model

| Metric | Result |
|---|---:|
| Test Accuracy | 91.07% |
| Balanced Accuracy | 94.79% |
| Test Samples | 56 |

### Survey Confusion Matrix

| Actual / Predicted | NO | YES |
|---|---:|---:|
| NO | 8 | 0 |
| YES | 5 | 43 |

### CNN Model Results

| Metric | Result |
|---|---:|
| Test Accuracy | 75.76% |
| Macro F1-Score | 0.6198 |
| Test Images | 165 |

### CNN Confusion Matrix

| Actual / Predicted | Benign | Malignant | Normal |
|---|---:|---:|---:|
| Benign | 4 | 7 | 7 |
| Malignant | 1 | 79 | 5 |
| Normal | 5 | 15 | 42 |

### Research Interpretation

These results are preliminary experimental results obtained from the project's dataset splits.

The survey test set contains only 56 records, including eight NO-class records. The reported metrics should therefore be interpreted cautiously.

The CT dataset was split at the image level rather than the patient level. Reliable patient identifiers were unavailable for the project's split, so patient-level data leakage cannot be ruled out.

The CNN also demonstrates limited performance in the Benign category.

These results do not establish clinical accuracy, medical reliability or suitability for real-world diagnosis.

## 💻 Installation and Setup

### Prerequisites

Install the following:

- Python 3.14.8 (cloud deployment version)
- Java JDK 25 or compatible newer version
- Git
- Windows PowerShell
- Docker (optional for local container testing)

### Step 1: Clone the Repository

```powershell
git clone https://github.com/tamilselvan-v07/lung-cancer-prediction-system.git

cd lung-cancer-prediction-system
```

### Step 2: Create Python Virtual Environment

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install --upgrade pip

pip install -r requirements.txt
```

The requirements file contains the pinned dependencies used for CPU-based cloud deployment.

For GPU acceleration, install a compatible CUDA-enabled PyTorch build in a separate environment.

### Step 4: Start the Flask Prediction API

Open a terminal in the project root:

```powershell
python src\ml\prediction_api.py
```

The prediction API runs at:

```text
http://127.0.0.1:5000
```

Verify the API:

```text
http://127.0.0.1:5000/api/health
```

### Step 5: Start the Spring Boot Application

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

Make sure the Flask API is running before using the prediction features.

### Step 6: Open the Application

Open the following URL in a web browser:

[http://localhost:8080](http://localhost:8080)

## ⚙️ Environment Configuration

The Spring Boot application supports both local and cloud environments using environment variables.

### application.properties

```properties
spring.application.name=lung-cancer-system

server.port=${PORT:8080}

python.api.url=${PYTHON_API_URL:http://127.0.0.1:5000}
```

### Environment Variables

| Variable | Purpose | Local Default |
|---|---|---|
| PORT | Application server port | 8080 for Java |
| PYTHON_API_URL | Python prediction API URL | http://127.0.0.1:5000 |

For cloud deployment:

```text
PYTHON_API_URL=https://lung-cancer-prediction-api-161k.onrender.com
```

## 🔌 API Endpoints

### Python Flask API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /api/health | API health check |
| POST | /api/predict | Survey-based prediction |
| POST | /api/ct/predict | CT image classification |

### Java Spring Boot API

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Web application homepage |
| POST | /api/survey/predict | Survey prediction proxy |
| POST | /api/ct/predict | CT prediction proxy |

The CT prediction endpoint accepts an uploaded image using the multipart form field `image`.

### Example API Health Check

```json
{
  "device": "cpu",
  "message": "Lung Cancer Prediction API is running",
  "status": "success"
}
```

### Example Survey Response

```json
{
  "message": "Educational research output only. Not a medical diagnosis.",
  "model_scores": {
    "0": 50.32,
    "1": 49.68
  },
  "predicted_survey_label": "NO",
  "status": "success"
}
```

### Example CT Classification Response

```json
{
  "device": "cpu",
  "message": "Educational research output only. This model is not validated for medical diagnosis.",
  "model_scores": {
    "Benign": 46.52,
    "Malignant": 3.93,
    "Normal": 49.55
  },
  "predicted_class": "Normal",
  "status": "success"
}
```

These example responses represent experimental model outputs, not medical probabilities or disease-risk estimates.

## 🐳 Docker Configuration

The Java Spring Boot application uses a multi-stage Docker build for cloud deployment.

### Dockerfile

```dockerfile
# Stage 1: Build Spring Boot application
FROM eclipse-temurin:25-jdk AS build

WORKDIR /app

COPY . .

RUN chmod +x mvnw
RUN ./mvnw -B clean package -DskipTests

# Stage 2: Run Spring Boot application
FROM eclipse-temurin:25-jre

WORKDIR /app

COPY --from=build /app/target/lung-cancer-system-0.0.1-SNAPSHOT.jar app.jar

EXPOSE 10000

ENTRYPOINT ["java", "-Xms64m", "-Xmx256m", "-XX:+UseSerialGC", "-jar", "app.jar"]
```

The multi-stage build separates the application build environment from the runtime environment.

The JVM heap is limited to 256 MB to help the application operate within the free cloud instance's memory constraints.

## ☁️ Cloud Deployment

LungCare AI was successfully deployed on **Render Cloud on 26 December 2026**.

The application uses two independent cloud services communicating through HTTPS REST APIs.

### Cloud Services

| Service | Technology | Status |
|---|---|---|
| Web Application | Java Spring Boot, Docker | Deployed |
| Prediction API | Python Flask, Gunicorn | Deployed |
| Survey Model | Tuned Logistic Regression | Operational |
| CT Classification | PyTorch CNN | Operational |

### Cloud Architecture

```mermaid
flowchart TD
    A[Public User - Browser]

    A <-->|HTTPS| B[Render Service 2 - Java Spring Boot]

    B <-->|REST API| C[Render Service 1 - Python Flask]

    C --> D[Survey ML Model]
    C --> E[CT CNN Model]

    D --> F[Model Results]
    E --> F

    F --> C
```

### Deployment Configuration

| Parameter | Configuration |
|---|---|
| Cloud Provider | Render |
| Region | Singapore |
| Number of Services | 2 |
| Instance Type | Free |
| RAM | 512 MB per service |
| CPU | 0.1 CPU per service |
| Selected Compute Cost | $0/month |
| Python Runtime | Python 3.14.8 |
| Java Runtime | Java 25 |
| Java Deployment | Docker |
| Python Production Server | Gunicorn |
| Inference Device | CPU |
| Deployment Source | GitHub |
| Deployment Branch | main |
| Java Auto-Deployment | On Commit |

### Python Cloud Service

**Service URL:**

https://lung-cancer-prediction-api-161k.onrender.com

**Build Command:**

```bash
pip install -r requirements.txt
```

**Start Command:**

```bash
gunicorn --workers 1 --bind 0.0.0.0:$PORT src.ml.prediction_api:app
```

### Java Cloud Service

**Public Website:**

https://lung-cancer-prediction-system-gdiq.onrender.com

**Root Directory:**

```text
lung-cancer-system
```

**Runtime:**

```text
Docker
```

### Deployment Verification

- [x] GitHub repository integration
- [x] Python dependency installation
- [x] Python Flask API deployment
- [x] API health check
- [x] Cloud survey prediction
- [x] Cloud CT image classification
- [x] Java Docker build
- [x] Spring Boot cloud deployment
- [x] Java and Python API integration
- [x] Public homepage accessibility
- [x] End-to-end survey prediction
- [x] End-to-end CT image classification

### Hosting Limitations

- Free instances may sleep during inactivity.
- Initial requests may experience cold-start delays.
- Hosting is subject to Render's free usage limits.
- Concurrent-user performance has not been evaluated.
- Sustained memory consumption has not been fully tested.
- The cloud application does not require the developer's laptop to remain running.

## 🖥️ Development Environment

The project was developed and trained using the following local environment.

| Component | Specification |
|---|---|
| Laptop | HP Victus 15 |
| Processor | Intel Core i5-13420H |
| GPU | NVIDIA GeForce RTX 4050 Laptop GPU |
| RAM | 16 GB DDR4 |
| Operating System | Windows 11 |
| Code Editor | Visual Studio Code |
| GPU Framework | NVIDIA CUDA, PyTorch |

GPU acceleration was used for local deep learning experimentation, while the deployed cloud application uses CPU-based inference.

## ⚠️ Limitations

- The system is intended for educational and research purposes only.
- The models have not been clinically validated.
- Survey data may contain self-reported or unverified labels.
- The survey dataset is relatively small and imbalanced.
- CT image classification is based on a limited dataset.
- Image-level splitting may not prevent patient-level data leakage.
- The CNN has limited performance in the Benign category.
- The models may perform differently on data from other hospitals or scanners.
- Model scores are not clinical probabilities.
- Predictions should not be interpreted as medical advice.
- Public cloud hosting has limited computing resources.
- Do not upload private patient information or identifiable medical images.

## 🚀 Future Enhancements

- Improve model performance and class-wise recall
- Collect larger and more diverse datasets
- Implement patient-level dataset splitting
- Evaluate models using independent external datasets
- Explore transfer learning architectures
- Improve model explainability
- Explore Grad-CAM visualization
- Improve image preprocessing
- Add stronger input validation
- Improve API security and rate limiting
- Conduct load and performance testing
- Improve mobile responsiveness
- Add automated testing and CI/CD workflows
- Conduct further research before considering any clinical application

## 📚 Learning Outcomes

This project provided practical experience in:

- Dataset collection and preprocessing
- Exploratory data analysis
- Machine learning model development
- Hyperparameter tuning
- Model evaluation
- Deep learning and CNN development
- GPU-accelerated model training
- Model serialization
- REST API development
- Java and Python integration
- Spring Boot application development
- Frontend web development
- Git and GitHub version control
- Docker containerization
- Cloud deployment
- End-to-end application testing

## 👨‍💻 Author

**Tamilselvan V**

B.Tech – Artificial Intelligence and Data Science  
Kongu Engineering College, Erode, Tamil Nadu, India

### Developer Interests

- Artificial Intelligence
- Machine Learning
- Deep Learning
- Data Science
- Java
- Software Development
- Problem-Solving
- Emerging Technologies

**GitHub:** [tamilselvan-v07](https://github.com/tamilselvan-v07)

**Project Repository:** [Lung Cancer Prediction System](https://github.com/tamilselvan-v07/lung-cancer-prediction-system)

**Live Project:** [LungCare AI](https://lung-cancer-prediction-system-gdiq.onrender.com)

## 📄 License and Attribution

This repository contains original project code and references to external datasets.

Please review the original dataset licenses before downloading, using or redistributing dataset files.

Dataset ownership and licensing remain with their respective creators.

### Acknowledgements

- Hugging Face
- Mendeley Data
- IQ-OTH/NCCD Dataset Contributors
- PyTorch
- scikit-learn
- Flask
- Spring Boot
- Render
- GitHub

## 🩺 Medical Disclaimer

LungCare AI is an educational and experimental research project.

It is not a certified medical device, clinical decision-support system or medical diagnostic tool.

The models have not undergone clinical validation. Their predictions and model scores must not be used for medical diagnosis, treatment decisions or disease-risk estimation.

Always consult qualified healthcare professionals for medical concerns.

Do not upload private or identifiable patient information.

---

**Developed by Tamilselvan V**

**AI & Data Science | Machine Learning | Deep Learning | Full-Stack Development**

**Project Status:** Developed, Cloud Deployed and Functionally Tested.
