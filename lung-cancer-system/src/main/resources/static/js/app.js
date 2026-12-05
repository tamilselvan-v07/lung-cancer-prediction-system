
const app = document.getElementById("app");

// =====================================================
// 1. CONFIGURATION
// =====================================================

const questions = [
    ["SMOKING", "Do you smoke?"],
    ["YELLOW_FINGERS", "Do you have yellow fingers?"],
    ["ANXIETY", "Do you experience anxiety?"],
    ["PEER_PRESSURE", "Are you influenced by peer pressure?"],
    ["CHRONIC DISEASE", "Do you have a chronic disease?"],
    ["FATIGUE", "Do you often experience fatigue?"],
    ["ALLERGY", "Do you have allergies?"],
    ["WHEEZING", "Do you experience wheezing?"],
    ["ALCOHOL CONSUMING", "Do you consume alcohol?"],
    ["COUGHING", "Do you experience coughing?"],
    ["SHORTNESS OF BREATH", "Do you experience shortness of breath?"],
    ["SWALLOWING DIFFICULTY", "Do you have difficulty swallowing?"],
    ["CHEST PAIN", "Do you experience chest pain?"]
];

const disclaimer =
    "Educational research output only. This system is not validated for medical diagnosis. Model scores are not medical probabilities or disease-risk estimates.";


// =====================================================
// 2. COMMON FUNCTIONS
// =====================================================

function showNavbar(sectionName = "Research Platform") {
    return `
        <header class="navbar">
            <h2>LungCare <span>AI</span></h2>
            <span>${sectionName}</span>
        </header>
    `;
}

function showDisclaimer() {
    return `
        <div class="disclaimer">
            ${disclaimer}
        </div>
    `;
}

function showError(container, message) {
    container.hidden = false;
    container.textContent = message;
    container.classList.add("error-message");
}

function formatScore(score) {
    const value = Number(score);

    if (!Number.isFinite(value)) {
        return "N/A";
    }

    return `${value.toFixed(2)}%`;
}

function createScoreBar(label, score, highlight = false) {
    const value = Number(score);
    const safeValue = Number.isFinite(value)
        ? Math.max(0, Math.min(100, value))
        : 0;

    return `
        <div class="score-item">
            <div class="score-header">
                <span class="${highlight ? "highlight-score" : ""}">
                    ${label}
                </span>
                <span>${formatScore(score)}</span>
            </div>

            <div class="score-bar">
                <div
                    class="score-fill ${highlight ? "active" : ""}"
                    style="width: ${safeValue}%">
                </div>
            </div>
        </div>
    `;
}


// =====================================================
// 3. HOME PAGE
// =====================================================


function showHome() {
    const app = document.getElementById("app");

    app.innerHTML = `
        <nav class="navbar">
            <div class="nav-brand">LungCare <span>AI</span></div>
            <div class="nav-links">
                <a href="#" id="homeLink">Home</a>
                <a href="#" id="dashboardLink">Dashboard</a>
            </div>
        </nav>

        <main class="home-container">

            <section class="home-heading">
                <p class="section-tag">AI-POWERED RESEARCH PROJECT</p>
                <h1>Lung Cancer <span>Research System</span></h1>
                <p>
                    Explore machine learning and deep learning approaches
                    for lung cancer survey analysis and CT image classification.
                </p>
            </section>

            <section class="module-grid">

                <div class="module-card">
                    <div class="module-icon">01</div>
                    <h2>Survey Analysis</h2>
                    <p>
                        Explore survey-based risk pattern classification
                        using machine learning algorithms.
                    </p>
                    <button id="surveyButton" class="primary-button">
                        Open Survey Analysis
                    </button>
                </div>

                <div class="module-card">
                    <div class="module-icon">02</div>
                    <h2>CT Image Analysis</h2>
                    <p>
                        Upload a CT image and explore CNN-based
                        image classification results.
                    </p>
                    <button id="ctButton" class="primary-button">
                        Open CT Analysis
                    </button>
                </div>

            </section>

            <section class="overview-card">
                <div>
                    <p class="section-tag">PROJECT OVERVIEW</p>
                    <h2>Two approaches. One research platform.</h2>
                    <p>
                        This educational project combines traditional
                        machine learning with convolutional neural networks
                        to explore lung cancer-related datasets.
                    </p>
                </div>

                <button id="overviewButton" class="secondary-button">
                    View Project Dashboard →
                </button>
            </section>

            <section class="home-footer">
                <p>
                    Educational research prototype · Not validated
                    for medical diagnosis
                </p>
            </section>

        </main>
    `;

    document.getElementById("surveyButton")
        .addEventListener("click", showSurvey);

    document.getElementById("ctButton")
        .addEventListener("click", showCTAnalysis);

    document.getElementById("overviewButton")
        .addEventListener("click", showProjectDashboard);

    document.getElementById("dashboardLink")
        .addEventListener("click", function(event) {
            event.preventDefault();
            showProjectDashboard();
        });

    document.getElementById("homeLink")
        .addEventListener("click", function(event) {
            event.preventDefault();
            showHome();
        });
}



// =====================================================
// 4. SURVEY ANALYSIS PAGE
// =====================================================

function showSurvey() {

    const questionFields = questions.map(([name, label]) => `
        <div class="form-group">

            <label for="${name}">
                ${label}
            </label>

            <select id="${name}" name="${name}" required>
                <option value="">Select an answer</option>
                <option value="1">No</option>
                <option value="2">Yes</option>
            </select>

        </div>
    `).join("");

    app.innerHTML = `
        ${showNavbar("Survey Analysis")}

        <main class="survey-container">

            <button type="button" class="back-button" id="backButton">
                ← Back to Home
            </button>

            <h1>Survey Analysis</h1>

            <p class="description">
                Enter the following information to explore
                the Machine Learning model output.
            </p>

            ${showDisclaimer()}

            <form id="surveyForm">

                <div class="form-group">
                    <label for="GENDER">Gender</label>

                    <select id="GENDER" name="GENDER" required>
                        <option value="">Select gender</option>
                        <option value="M">Male</option>
                        <option value="F">Female</option>
                    </select>
                </div>

                <div class="form-group">
                    <label for="AGE">Age</label>

                    <input
                        type="number"
                        id="AGE"
                        name="AGE"
                        min="1"
                        max="120"
                        placeholder="Enter age"
                        required
                    >
                </div>

                ${questionFields}

                <button type="submit" id="submitButton">
                    Submit Survey
                </button>

            </form>

            <div id="surveyResult" class="result-container" hidden></div>

        </main>
    `;

    document.getElementById("backButton")
        .addEventListener("click", showHome);

    document.getElementById("surveyForm")
        .addEventListener("submit", submitSurvey);
}


// =====================================================
// 5. SUBMIT SURVEY
// =====================================================

async function submitSurvey(event) {
    event.preventDefault();

    const form = event.target;
    const submitButton = document.getElementById("submitButton");
    const resultBox = document.getElementById("surveyResult");

    if (!form.reportValidity()) {
        return;
    }

    const formData = new FormData(form);
    const surveyData = {};

    for (const [key, value] of formData.entries()) {

        if (key === "GENDER") {
            surveyData[key] = value.trim();
        } else {
            surveyData[key] = Number(value);
        }
    }

    submitButton.disabled = true;
    submitButton.textContent = "Processing...";

    resultBox.hidden = false;
    resultBox.textContent = "Connecting to the prediction model...";

    try {
        const response = await fetch("/api/survey/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(surveyData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.message || "Survey prediction failed."
            );
        }

        displaySurveyResult(data);

    } catch (error) {
        console.error("Survey error:", error);

        showError(
            resultBox,
            "Unable to get model output: " + error.message
        );

    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Submit Survey";
    }
}


// =====================================================
// 6. DISPLAY SURVEY RESULT
// =====================================================

function displaySurveyResult(data) {

    const resultBox = document.getElementById("surveyResult");

    const prediction = data.predicted_survey_label || "Not provided";

    let scoresHTML = "";

    if (data.model_scores) {

        const scores = data.model_scores;

        const noScore = scores["NO"] ?? scores["0"];
        const yesScore = scores["YES"] ?? scores["1"];

        scoresHTML = `
            <h3>Class-wise Model Scores</h3>

            ${createScoreBar("NO", noScore)}

            ${createScoreBar("YES", yesScore, true)}
        `;
    }

    resultBox.innerHTML = `
        <div class="result-heading">
            <h2>Survey Analysis Results</h2>
            <span>Analysis Complete</span>
        </div>

        <div class="prediction-card">
            <p>PREDICTED SURVEY LABEL</p>
            <h2>${prediction}</h2>
        </div>

        ${scoresHTML}

        <div class="disclaimer">
            ${disclaimer}
        </div>

        <button id="resetSurveyButton">
            Reset Survey
        </button>
    `;

    resultBox.hidden = false;

    document.getElementById("resetSurveyButton")
        .addEventListener("click", showSurvey);

    resultBox.scrollIntoView({ behavior: "smooth" });
}


// =====================================================
// 7. CT IMAGE ANALYSIS PAGE
// =====================================================

function showCTAnalysis() {

    app.innerHTML = `
        ${showNavbar("CT Image Analysis")}

        <main class="ct-container">

            <button type="button" class="back-button" id="backButton">
                ← Back to Home
            </button>

            <h1>CT Image Analysis</h1>

            <p class="description">
                Upload a lung CT image to explore the
                experimental CNN classification model.
            </p>

            ${showDisclaimer()}

            <form id="ctForm">

                <div class="form-group">

                    <label for="ctImage">
                        Select CT Image
                    </label>

                    <input
                        type="file"
                        id="ctImage"
                        name="image"
                        accept="image/*"
                        required
                    >

                </div>

                <div id="imagePreviewContainer" hidden>

                    <h3>Image Preview</h3>

                    <img
                        id="imagePreview"
                        alt="Selected CT image preview"
                    >

                </div>

                <button type="submit" id="analyzeButton">
                    Analyze CT Image
                </button>

            </form>

            <div id="ctResult" class="result-container" hidden></div>

        </main>
    `;

    const imageInput = document.getElementById("ctImage");

    document.getElementById("backButton")
        .addEventListener("click", showHome);

    imageInput.addEventListener("change", previewCTImage);

    document.getElementById("ctForm")
        .addEventListener("submit", submitCTImage);
}


// =====================================================
// 8. CT IMAGE PREVIEW
// =====================================================

function previewCTImage(event) {

    const file = event.target.files[0];

    const previewContainer =
        document.getElementById("imagePreviewContainer");

    const previewImage =
        document.getElementById("imagePreview");

    const resultBox =
        document.getElementById("ctResult");

    resultBox.hidden = true;

    if (!file) {
        previewContainer.hidden = true;
        return;
    }

    if (!file.type.startsWith("image/")) {
        alert("Please select a valid image file.");
        event.target.value = "";
        previewContainer.hidden = true;
        return;
    }

    const imageURL = URL.createObjectURL(file);

    previewImage.onload = () => {
        URL.revokeObjectURL(imageURL);
    };

    previewImage.src = imageURL;

    previewContainer.hidden = false;
}


// =====================================================
// 9. SUBMIT CT IMAGE
// =====================================================

async function submitCTImage(event) {
    event.preventDefault();

    const form = event.target;

    const imageInput = document.getElementById("ctImage");
    const analyzeButton = document.getElementById("analyzeButton");
    const resultBox = document.getElementById("ctResult");

    const file = imageInput.files[0];

    if (!file) {
        alert("Please select a CT image first.");
        return;
    }

    const formData = new FormData();

    // The backend expects the multipart field name "image".
    formData.append("image", file);

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";

    resultBox.hidden = false;
    resultBox.textContent = "Processing CT image using the CNN model...";

    try {
        const response = await fetch("/api/ct/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.message || "CT image analysis failed."
            );
        }

        displayCTResult(data);

    } catch (error) {
        console.error("CT prediction error:", error);

        showError(
            resultBox,
            "Unable to analyze CT image: " + error.message
        );

    } finally {
        analyzeButton.disabled = false;
        analyzeButton.textContent = "Analyze CT Image";
    }
}


// =====================================================
// 10. DISPLAY CT RESULT
// =====================================================

function displayCTResult(data) {

    const resultBox = document.getElementById("ctResult");

    const predictedClass = data.predicted_class || "Not provided";

    const scores = data.model_scores || {};

    const scoreNames = ["Benign", "Malignant", "Normal"];

    let scoresHTML = `
        <h3>Class-wise Model Scores</h3>
    `;

    scoreNames.forEach(name => {

        const score = scores[name];

        scoresHTML += createScoreBar(
            name,
            score,
            name === predictedClass
        );
    });

    resultBox.innerHTML = `
        <div class="result-heading">
            <h2>CT Analysis Results</h2>
            <span>Analysis Complete</span>
        </div>

        <div class="prediction-card">
            <p>PREDICTED CLASS</p>
            <h2>${predictedClass}</h2>
        </div>

        ${scoresHTML}

        <p class="device-info">
            Processing Device:
            ${(data.device || "Not provided").toUpperCase()}
        </p>

        <div class="disclaimer">
            ${data.message || disclaimer}
            Model scores are not medical probabilities or disease-risk estimates.
        </div>

        <button id="anotherImageButton">
            Analyze Another Image
        </button>

        <button id="clearCTButton" class="secondary-button">
            Clear Result
        </button>
    `;

    resultBox.hidden = false;

    document.getElementById("anotherImageButton")
        .addEventListener("click", showCTAnalysis);

    document.getElementById("clearCTButton")
        .addEventListener("click", () => {
            resultBox.hidden = true;
            resultBox.innerHTML = "";
        });

    resultBox.scrollIntoView({ behavior: "smooth" });
}


// =====================================================
// 11. PROJECT DASHBOARD
// =====================================================

function showProjectDashboard() {

    app.innerHTML = `
        ${showNavbar("Project Dashboard")}

        <main class="dashboard-container">

            <button type="button" class="back-button" id="backButton">
                ← Back to Home
            </button>

            <h1>Project Dashboard</h1>

            <p class="description">
                Overview of our Machine Learning and Deep Learning
                research project.
            </p>

            ${showDisclaimer()}

            <h2>Project Overview</h2>

            <section class="cards">

                <div class="card">
                    <h2>01</h2>
                    <h3>Machine Learning</h3>
                    <p>
                        Survey-based classification using
                        tuned Logistic Regression.
                    </p>
                </div>

                <div class="card">
                    <h2>02</h2>
                    <h3>Deep Learning</h3>
                    <p>
                        CT image classification using a
                        Convolutional Neural Network.
                    </p>
                </div>

            </section>

            <h2>Dataset Overview</h2>

            <section class="cards">

                <div class="card">
                    <h2>276</h2>
                    <h3>Survey Records</h3>
                    <p>Records retained after duplicate removal.</p>
                </div>

                <div class="card">
                    <h2>1,097</h2>
                    <h3>CT Images</h3>
                    <p>Benign, Malignant and Normal categories.</p>
                </div>

            </section>

            <h2>CT Dataset Distribution</h2>

            <section class="cards">

                <div class="card">
                    <h2>767</h2>
                    <h3>Training</h3>
                    <p>70% of the dataset.</p>
                </div>

                <div class="card">
                    <h2>165</h2>
                    <h3>Validation</h3>
                    <p>15% of the dataset.</p>
                </div>

                <div class="card">
                    <h2>165</h2>
                    <h3>Testing</h3>
                    <p>15% of the dataset.</p>
                </div>

            </section>

            <h2>Machine Learning Model</h2>

            <div class="card dashboard-info">
                <h3>Tuned Logistic Regression</h3>
                <p>Input features: 15</p>
                <p>Output classes: YES / NO</p>
                <p>Model type: Supervised Machine Learning</p>
                <p>Saved model: tuned_logistic_regression.joblib</p>
            </div>

            <h2>Deep Learning Model</h2>

            <div class="card dashboard-info">
                <h3>Convolutional Neural Network (CNN)</h3>
                <p>Input image size: 224 × 224</p>
                <p>Output classes: Benign / Malignant / Normal</p>
                <p>Framework: PyTorch</p>
                <p>Processing: NVIDIA CUDA GPU when available</p>
                <p>Saved model: cnn_best.pth</p>
            </div>

            <h2>Technology Stack</h2>

            <section class="cards">

                <div class="card">
                    <h3>Frontend</h3>
                    <p>HTML</p>
                    <p>CSS</p>
                    <p>JavaScript</p>
                </div>

                <div class="card">
                    <h3>Backend</h3>
                    <p>Java</p>
                    <p>Spring Boot</p>
                    <p>Python Flask API</p>
                </div>

                <div class="card">
                    <h3>AI & ML</h3>
                    <p>Scikit-learn</p>
                    <p>PyTorch</p>
                    <p>NumPy & Pandas</p>
                </div>

            </section>

            <h2>Research Limitations</h2>

            <div class="card dashboard-info">
                <p>
                    This project is an educational research prototype
                    and is not validated for medical diagnosis.
                </p>

                <p>
                    The CT dataset does not provide reliable patient-level
                    identifiers. The image split is therefore image-level,
                    not patient-level.
                </p>

                <p>
                    Model scores represent outputs of the trained models,
                    not clinical probabilities or disease-risk estimates.
                </p>
            </div>

        </main>
    `;

    document.getElementById("backButton")
        .addEventListener("click", showHome);
}


// =====================================================
// 12. INITIALIZE APPLICATION
// =====================================================

showHome();
