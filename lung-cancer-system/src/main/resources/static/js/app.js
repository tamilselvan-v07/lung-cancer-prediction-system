const app = document.getElementById("app");

// =====================================================
// 1. CONFIGURATION & ICONS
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

const icons = {
    arrowRight: `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M5 12h14M13 6l6 6-6 6" />
        </svg>
    `,
    arrowLeft: `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M19 12H5M11 18l-6-6 6-6" />
        </svg>
    `,
    upload: `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4" />
            <polyline points="17 8 12 3 7 8" />
            <line x1="12" y1="3" x2="12" y2="15" />
        </svg>
    `,
    info: `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="12" r="10" />
            <line x1="12" y1="16" x2="12" y2="12" />
            <line x1="12" y1="8" x2="12.01" y2="8" />
        </svg>
    `,
    alert: `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M10.29 3.86 1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z" />
            <line x1="12" y1="9" x2="12" y2="13" />
            <line x1="12" y1="17" x2="12.01" y2="17" />
        </svg>
    `,
    check: `
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <polyline points="20 6 9 17 4 12" />
        </svg>
    `
};

// =====================================================
// 2. HASH ROUTING & COMMON HELPERS
// =====================================================

let isHandlingRoute = false;

function getCurrentRoute() {
    const raw = window.location.hash.replace(/^#/, "").trim();
    if (!raw || raw === "/") return "home";
    const clean = raw.replace(/^\/+|\/+$/g, "").toLowerCase();
    if (clean === "survey" || clean === "ct" || clean === "dashboard") {
        return clean;
    }
    return "home";
}

function getHashForRoute(route) {
    return route === "home" ? "#/" : `#/${route}`;
}

function navigateTo(route, { replace = false } = {}) {
    const targetHash = getHashForRoute(route);
    if (window.location.hash !== targetHash) {
        if (replace) {
            history.replaceState({ route }, "", targetHash);
        } else {
            history.pushState({ route }, "", targetHash);
        }
    }
    renderRoute(route);
}

function renderRoute(route) {
    isHandlingRoute = true;
    try {
        if (route === "survey") showSurvey();
        else if (route === "ct") showCTAnalysis();
        else if (route === "dashboard") showProjectDashboard();
        else showHome();
    } finally {
        isHandlingRoute = false;
    }
}

function renderNoticeRibbon() {
    return `
        <div class="notice-ribbon">
            Educational research prototype &middot; Not validated for medical diagnosis
        </div>
    `;
}

function renderHeader(activeRoute = "home") {
    return `
        <header class="site-header">
            <div class="header-inner">
                <a href="#/" class="brand-link" data-nav="home">
                    <span class="brand-badge">LC</span>
                    LungCare <span class="accent">AI</span>
                </a>
                <nav class="nav-links" aria-label="Primary navigation">
                    <a href="#/" class="nav-link ${activeRoute === "home" ? "active" : ""}" data-nav="home">Home</a>
                    <a href="#/survey" class="nav-link ${activeRoute === "survey" ? "active" : ""}" data-nav="survey">Survey</a>
                    <a href="#/ct" class="nav-link ${activeRoute === "ct" ? "active" : ""}" data-nav="ct">CT Analysis</a>
                    <a href="#/dashboard" class="nav-link ${activeRoute === "dashboard" ? "active" : ""}" data-nav="dashboard">Dashboard</a>
                </nav>
            </div>
        </header>
    `;
}

function bindNavbarEvents() {
    document.querySelectorAll("[data-nav]").forEach((el) => {
        el.addEventListener("click", (event) => {
            event.preventDefault();
            navigateTo(el.getAttribute("data-nav"));
        });
    });
}

function renderDisclaimer(text = disclaimer) {
    return `
        <div class="disclaimer" role="note">
            ${icons.info}
            <span>${text}</span>
        </div>
    `;
}

function renderFooter() {
    return `
        <footer class="site-footer">
            <div class="footer-inner">
                <span><strong>LUNGCARE AI</strong> &middot; Machine Learning &amp; Deep Learning Research</span>
                <span>Educational prototype &middot; Not validated for medical diagnosis</span>
            </div>
        </footer>
    `;
}

function escapeHtml(str) {
    const div = document.createElement("div");
    div.textContent = String(str ?? "");
    return div.innerHTML;
}

function extractErrorMessage(raw, fallback) {
    if (!raw) return fallback;
    const text = String(raw).trim();
    if (text.startsWith("{")) {
        try {
            const parsed = JSON.parse(text);
            if (parsed.message) return parsed.message;
        } catch (_) {
            // Fall through
        }
    }
    return text;
}

function showLoading(container, title, subtitle) {
    container.hidden = false;
    container.innerHTML = `
        <div class="loading-state">
            <div class="spinner" aria-hidden="true"></div>
            <div>
                <h3>${title}</h3>
                <p>${subtitle}</p>
            </div>
        </div>
    `;
}

function showError(container, message) {
    container.hidden = false;
    container.innerHTML = `
        <div class="error-message" role="alert">
            ${icons.alert}
            <span>${escapeHtml(message)}</span>
        </div>
    `;
}

function formatScore(score) {
    const value = Number(score);
    if (!Number.isFinite(value)) return "N/A";
    return `${value.toFixed(2)}%`;
}

function formatFileSize(bytes) {
    if (!Number.isFinite(bytes)) return "";
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}

function createScoreBar(label, score, highlight = false) {
    const value = Number(score);
    const safeValue = Number.isFinite(value)
        ? Math.max(0, Math.min(100, value))
        : 0;

    return `
        <div class="score-item ${highlight ? "is-top" : ""}">
            <div class="score-header">
                <span>${escapeHtml(label)}</span>
                <span class="score-value">${formatScore(score)}</span>
            </div>
            <div class="score-bar" role="progressbar" aria-valuenow="${safeValue.toFixed(1)}" aria-valuemin="0" aria-valuemax="100">
                <div class="score-fill ${highlight ? "active" : ""}" data-width="${safeValue}" style="width: 0%"></div>
            </div>
        </div>
    `;
}

function animateScoreBars(container) {
    requestAnimationFrame(() => {
        container.querySelectorAll(".score-fill[data-width]").forEach((bar) => {
            bar.style.width = `${bar.getAttribute("data-width")}%`;
        });
    });
}

function scrollToTop() {
    window.scrollTo({ top: 0, behavior: "smooth" });
}

// =====================================================
// 3. HOME PAGE
// =====================================================

function showHome() {
    app.innerHTML = `
        ${renderNoticeRibbon()}
        ${renderHeader("home")}

        <main class="page-shell view-enter">
            <section class="hero-split">
                <div class="hero-left">
                    <div>
                        <span class="status-pill-top">
                            <span class="dot-blue"></span>
                            Research Platform
                        </span>
                        <h1 class="hero-title">
                            Lung Cancer<br>
                            <span>Analysis</span> System
                        </h1>
                        <p class="hero-copy">
                            A clean, clinical-grade interface combining supervised machine learning
                            for survey pattern analysis with a PyTorch CNN for CT scan classification.
                        </p>
                    </div>

                    <div class="hero-actions">
                        <button id="heroSurveyBtn" class="btn primary-button">
                            Open Survey Analysis
                            ${icons.arrowRight}
                        </button>
                        <button id="heroCtBtn" class="btn secondary-button">
                            Upload CT Scan
                        </button>
                    </div>
                </div>

                <aside class="hero-right" aria-label="Platform summary">
                    <div class="hero-right-head">
                        <span>Platform Summary</span>
                        <span>v2.0</span>
                    </div>

                    <div class="hero-kpi-grid">
                        <div class="hero-kpi">
                            <div class="hero-kpi-val">276</div>
                            <div class="hero-kpi-label">Survey Records</div>
                        </div>
                        <div class="hero-kpi">
                            <div class="hero-kpi-val sky">1,097</div>
                            <div class="hero-kpi-label">CT Scan Images</div>
                        </div>
                        <div class="hero-kpi">
                            <div class="hero-kpi-val">15</div>
                            <div class="hero-kpi-label">ML Features</div>
                        </div>
                        <div class="hero-kpi">
                            <div class="hero-kpi-val sky">3</div>
                            <div class="hero-kpi-label">CNN Classes</div>
                        </div>
                    </div>

                    <div class="hero-right-foot">
                        <span>Spring Boot + Flask API</span>
                        <span class="hero-ready">
                            <span class="dot-sky"></span>
                            Ready
                        </span>
                    </div>
                </aside>
            </section>

            <section class="module-grid">
                <article class="module-card">
                    <div>
                        <div class="module-top">
                            <span class="module-num">Module 01</span>
                            <span class="module-badge">Scikit-learn</span>
                        </div>
                        <h2>Survey Analysis</h2>
                        <p>
                            Interactive 15-field assessment powered by tuned Logistic Regression.
                            Inspect predicted survey labels and class-wise model scores.
                        </p>
                    </div>
                    <button id="surveyButton" class="module-link">
                        Launch Module &rarr;
                    </button>
                </article>

                <article class="module-card">
                    <div>
                        <div class="module-top">
                            <span class="module-num">Module 02</span>
                            <span class="module-badge">PyTorch CNN</span>
                        </div>
                        <h2>CT Image Analysis</h2>
                        <p>
                            Upload a lung CT scan to run convolutional neural network inference
                            across Benign, Malignant, and Normal classes with clear score bars.
                        </p>
                    </div>
                    <button id="ctButton" class="module-link">
                        Launch Module &rarr;
                    </button>
                </article>
            </section>
        </main>

        ${renderFooter()}
    `;

    bindNavbarEvents();
    document.getElementById("heroSurveyBtn").addEventListener("click", () => navigateTo("survey"));
    document.getElementById("heroCtBtn").addEventListener("click", () => navigateTo("ct"));
    document.getElementById("surveyButton").addEventListener("click", () => navigateTo("survey"));
    document.getElementById("ctButton").addEventListener("click", () => navigateTo("ct"));
    scrollToTop();
}

// =====================================================
// 4. SURVEY ANALYSIS PAGE
// =====================================================

function showSurvey() {
    const questionFields = questions.map(([name, label], index) => {
        const safeId = `q_${index}`;
        return `
            <div class="indicator-card" data-indicator="${name}">
                <label>${escapeHtml(label)}</label>
                <div class="toggle-group" role="radiogroup" aria-label="${escapeHtml(label)}">
                    <label class="toggle-option" for="${safeId}_no">
                        <input type="radio" id="${safeId}_no" name="${name}" value="1" required>
                        <span>No</span>
                    </label>
                    <label class="toggle-option" for="${safeId}_yes">
                        <input type="radio" id="${safeId}_yes" name="${name}" value="2" required>
                        <span>Yes</span>
                    </label>
                </div>
            </div>
        `;
    }).join("");

    app.innerHTML = `
        ${renderNoticeRibbon()}
        ${renderHeader("survey")}

        <main class="page-shell page-shell--narrow view-enter">
            <button type="button" class="back-button" id="backButton">
                ${icons.arrowLeft}
                Back to Home
            </button>

            <header class="page-header">
                <span class="section-kicker">Module 01 &middot; Machine Learning</span>
                <h1>Survey Analysis</h1>
                <p>Complete all 15 indicators below to inspect tuned Logistic Regression outputs and class-wise model scores.</p>
            </header>

            ${renderDisclaimer()}

            <div class="progress-card">
                <div class="progress-header">
                    <span>Form Completion</span>
                    <span id="surveyProgressText">0 / 15 answered</span>
                </div>
                <div class="progress-track">
                    <div class="progress-fill" id="surveyProgressFill"></div>
                </div>
            </div>

            <form id="surveyForm" class="form-shell">
                <section class="form-section">
                    <h2 class="form-section-title">Demographics</h2>
                    <p class="form-section-sub">Basic participant attributes for the tabular model.</p>

                    <div class="form-grid">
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
                                placeholder="Enter age (1–120)"
                                required
                            >
                        </div>
                    </div>
                </section>

                <section class="form-section">
                    <h2 class="form-section-title">Clinical &amp; Lifestyle Indicators</h2>
                    <p class="form-section-sub">Select Yes or No for each survey indicator.</p>

                    <div class="form-grid">
                        ${questionFields}
                    </div>
                </section>

                <div class="form-actions">
                    <button type="submit" id="submitButton" class="btn primary-button">
                        Submit Survey
                        ${icons.arrowRight}
                    </button>
                    <button type="button" id="clearFormButton" class="btn secondary-button">
                        Clear All
                    </button>
                </div>
            </form>

            <div id="surveyResult" class="result-container" hidden></div>
        </main>

        ${renderFooter()}
    `;

    bindNavbarEvents();
    document.getElementById("backButton").addEventListener("click", () => navigateTo("home"));

    const form = document.getElementById("surveyForm");
    const updateProgress = () => {
        let answered = 0;
        if (document.getElementById("GENDER").value.trim() !== "") answered++;
        const ageVal = document.getElementById("AGE").value.trim();
        if (ageVal !== "" && Number(ageVal) >= 1 && Number(ageVal) <= 120) answered++;

        questions.forEach(([name]) => {
            const card = form.querySelector(`[data-indicator="${name}"]`);
            const checked = form.querySelector(`input[name="${CSS.escape(name)}"]:checked`);
            if (checked) {
                answered++;
                card?.classList.add("answered");
            } else {
                card?.classList.remove("answered");
            }
        });

        const pct = Math.round((answered / 15) * 100);
        document.getElementById("surveyProgressText").textContent = `${answered} / 15 answered`;
        document.getElementById("surveyProgressFill").style.width = `${pct}%`;
    };

    form.addEventListener("change", updateProgress);
    form.addEventListener("input", updateProgress);
    form.addEventListener("submit", submitSurvey);

    document.getElementById("clearFormButton").addEventListener("click", () => {
        form.reset();
        updateProgress();
        const resultBox = document.getElementById("surveyResult");
        resultBox.hidden = true;
        resultBox.innerHTML = "";
    });

    scrollToTop();
}

// =====================================================
// 5. SUBMIT SURVEY
// =====================================================

async function submitSurvey(event) {
    event.preventDefault();

    const form = event.target;
    const submitButton = document.getElementById("submitButton");
    const resultBox = document.getElementById("surveyResult");

    if (!form.reportValidity()) return;

    const formData = new FormData(form);
    const surveyData = {};

    for (const [key, value] of formData.entries()) {
        surveyData[key] = key === "GENDER" ? value.trim() : Number(value);
    }

    submitButton.disabled = true;
    submitButton.textContent = "Processing...";

    showLoading(
        resultBox,
        "Running Survey Model",
        "Connecting to the tuned Logistic Regression prediction API..."
    );
    resultBox.scrollIntoView({ behavior: "smooth", block: "nearest" });

    try {
        const response = await fetch("/api/survey/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(surveyData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(extractErrorMessage(data.message, "Survey prediction failed."));
        }

        displaySurveyResult(data);
    } catch (error) {
        console.error("Survey error:", error);
        showError(resultBox, "Unable to get model output: " + error.message);
    } finally {
        submitButton.disabled = false;
        submitButton.innerHTML = `Submit Survey ${icons.arrowRight}`;
    }
}

// =====================================================
// 6. DISPLAY SURVEY RESULT
// =====================================================

function displaySurveyResult(data) {
    const resultBox = document.getElementById("surveyResult");
    const prediction = data.predicted_survey_label || "Not provided";
    const isYes = String(prediction).toUpperCase() === "YES";

    let scoresHTML = "";
    if (data.model_scores) {
        const scores = data.model_scores;
        const noScore = scores["NO"] ?? scores["0"];
        const yesScore = scores["YES"] ?? scores["1"];

        scoresHTML = `
            <div class="scores-section">
                <h3>Class-wise Model Scores</h3>
                ${createScoreBar("NO", noScore, !isYes && String(prediction).toUpperCase() === "NO")}
                ${createScoreBar("YES", yesScore, isYes)}
            </div>
        `;
    }

    resultBox.innerHTML = `
        <div class="result-heading">
            <h2>Survey Analysis Results</h2>
            <span class="status-pill">${icons.check} Analysis Complete</span>
        </div>

        <div class="prediction-card ${isYes ? "tone-warning" : ""}">
            <div>
                <p>PREDICTED SURVEY LABEL</p>
                <h3>${escapeHtml(prediction)}</h3>
            </div>
            <span class="device-badge">Logistic Regression</span>
        </div>

        ${scoresHTML}
        ${renderDisclaimer()}

        <div class="result-actions">
            <button id="resetSurveyButton" class="btn primary-button">Reset Survey</button>
            <button id="goCtFromSurvey" class="btn secondary-button">
                Try CT Analysis
                ${icons.arrowRight}
            </button>
        </div>
    `;

    resultBox.hidden = false;
    animateScoreBars(resultBox);

    document.getElementById("resetSurveyButton").addEventListener("click", showSurvey);
    document.getElementById("goCtFromSurvey").addEventListener("click", () => navigateTo("ct"));
    resultBox.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

// =====================================================
// 7. CT IMAGE ANALYSIS PAGE
// =====================================================

function showCTAnalysis() {
    app.innerHTML = `
        ${renderNoticeRibbon()}
        ${renderHeader("ct")}

        <main class="page-shell page-shell--narrow view-enter">
            <button type="button" class="back-button" id="backButton">
                ${icons.arrowLeft}
                Back to Home
            </button>

            <header class="page-header">
                <span class="section-kicker">Module 02 &middot; Deep Learning</span>
                <h1>CT Image Analysis</h1>
                <p>Upload a lung CT scan to run convolutional neural network inference across Benign, Malignant, and Normal classes.</p>
            </header>

            ${renderDisclaimer()}

            <div class="ct-layout" id="ctLayout">
                <form id="ctForm" class="ct-upload-card">
                    <div class="dropzone" id="ctDropzone">
                        <input
                            type="file"
                            id="ctImage"
                            name="image"
                            accept="image/*"
                            required
                        >
                        <div class="dropzone-icon">${icons.upload}</div>
                        <h3>Drop your CT scan here</h3>
                        <p>or <strong>click to browse</strong> &middot; PNG, JPG, JPEG, WebP</p>
                    </div>

                    <div id="fileMeta" class="file-meta" hidden>
                        <div class="file-meta-info">
                            <div class="file-meta-name" id="fileName"></div>
                            <div class="file-meta-size" id="fileSize"></div>
                        </div>
                        <button type="button" id="removeFileBtn" class="btn secondary-button" style="padding: 7px 12px; font-size: 11px;">
                            Change
                        </button>
                    </div>

                    <div class="ct-actions">
                        <button type="submit" id="analyzeButton" class="btn primary-button">
                            Analyze CT Image
                            ${icons.arrowRight}
                        </button>
                    </div>
                </form>

                <div class="preview-card" id="imagePreviewContainer" hidden>
                    <div class="preview-card-header">
                        <h3>Scan Preview</h3>
                        <span class="tag-chip">224 &times; 224 CNN Input</span>
                    </div>
                    <div class="preview-stage" id="previewStage">
                        <img id="imagePreview" alt="Selected CT image preview">
                        <div class="scan-overlay" aria-hidden="true">
                            <div class="scan-beam"></div>
                        </div>
                    </div>
                </div>
            </div>

            <div id="ctResult" class="result-container" hidden></div>
        </main>

        ${renderFooter()}
    `;

    bindNavbarEvents();
    document.getElementById("backButton").addEventListener("click", () => navigateTo("home"));

    const imageInput = document.getElementById("ctImage");
    const dropzone = document.getElementById("ctDropzone");

    imageInput.addEventListener("change", (event) => handleCTFile(event.target.files[0]));
    document.getElementById("removeFileBtn").addEventListener("click", () => imageInput.click());

    ["dragenter", "dragover"].forEach((evtName) => {
        dropzone.addEventListener(evtName, (e) => {
            e.preventDefault();
            dropzone.classList.add("dragover");
        });
    });

    ["dragleave", "drop"].forEach((evtName) => {
        dropzone.addEventListener(evtName, (e) => {
            e.preventDefault();
            dropzone.classList.remove("dragover");
        });
    });

    dropzone.addEventListener("drop", (e) => {
        const droppedFile = e.dataTransfer?.files?.[0];
        if (droppedFile) {
            const dt = new DataTransfer();
            dt.items.add(droppedFile);
            imageInput.files = dt.files;
            handleCTFile(droppedFile);
        }
    });

    document.getElementById("ctForm").addEventListener("submit", submitCTImage);
    scrollToTop();
}

// =====================================================
// 8. CT IMAGE PREVIEW
// =====================================================

function handleCTFile(file) {
    const previewContainer = document.getElementById("imagePreviewContainer");
    const previewImage = document.getElementById("imagePreview");
    const ctLayout = document.getElementById("ctLayout");
    const fileMeta = document.getElementById("fileMeta");
    const resultBox = document.getElementById("ctResult");
    const imageInput = document.getElementById("ctImage");

    resultBox.hidden = true;

    if (!file) {
        previewContainer.hidden = true;
        fileMeta.hidden = true;
        ctLayout.classList.remove("has-preview");
        return;
    }

    if (!file.type.startsWith("image/")) {
        showError(resultBox, "Please select a valid image file (PNG, JPG, JPEG, or WebP).");
        imageInput.value = "";
        previewContainer.hidden = true;
        fileMeta.hidden = true;
        ctLayout.classList.remove("has-preview");
        return;
    }

    const imageURL = URL.createObjectURL(file);
    previewImage.onload = () => URL.revokeObjectURL(imageURL);
    previewImage.src = imageURL;

    document.getElementById("fileName").textContent = file.name;
    document.getElementById("fileSize").textContent = `${formatFileSize(file.size)} · ${file.type}`;

    fileMeta.hidden = false;
    previewContainer.hidden = false;
    ctLayout.classList.add("has-preview");
}

// =====================================================
// 9. SUBMIT CT IMAGE
// =====================================================

async function submitCTImage(event) {
    event.preventDefault();

    const imageInput = document.getElementById("ctImage");
    const analyzeButton = document.getElementById("analyzeButton");
    const resultBox = document.getElementById("ctResult");
    const previewStage = document.getElementById("previewStage");

    const file = imageInput.files[0];
    if (!file) {
        showError(resultBox, "Please select a CT image before running analysis.");
        return;
    }

    const formData = new FormData();
    formData.append("image", file);

    analyzeButton.disabled = true;
    analyzeButton.textContent = "Analyzing...";
    previewStage?.classList.add("scanning");

    showLoading(
        resultBox,
        "Analyzing CT Image",
        "Running convolutional neural network inference on the uploaded scan..."
    );

    try {
        const response = await fetch("/api/ct/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(extractErrorMessage(data.message, "CT image analysis failed."));
        }

        displayCTResult(data);
    } catch (error) {
        console.error("CT prediction error:", error);
        showError(resultBox, "Unable to analyze CT image: " + error.message);
    } finally {
        analyzeButton.disabled = false;
        analyzeButton.innerHTML = `Analyze CT Image ${icons.arrowRight}`;
        previewStage?.classList.remove("scanning");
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

    let toneClass = "";
    if (predictedClass === "Malignant") toneClass = "tone-danger";
    else if (predictedClass === "Benign") toneClass = "tone-warning";

    let scoresHTML = `<div class="scores-section"><h3>Class-wise Model Scores</h3>`;
    scoreNames.forEach((name) => {
        scoresHTML += createScoreBar(name, scores[name], name === predictedClass);
    });
    scoresHTML += `</div>`;

    const deviceText = (data.device || "Not provided").toUpperCase();
    const noteText = `${data.message || disclaimer} Model scores are not medical probabilities or disease-risk estimates.`;

    resultBox.innerHTML = `
        <div class="result-heading">
            <h2>CT Analysis Results</h2>
            <span class="status-pill">${icons.check} Analysis Complete</span>
        </div>

        <div class="prediction-card ${toneClass}">
            <div>
                <p>PREDICTED CLASS</p>
                <h3>${escapeHtml(predictedClass)}</h3>
            </div>
            <span class="device-badge">DEVICE: ${escapeHtml(deviceText)}</span>
        </div>

        ${scoresHTML}
        ${renderDisclaimer(noteText)}

        <div class="result-actions">
            <button id="anotherImageButton" class="btn primary-button">Analyze Another Image</button>
            <button id="clearCTButton" class="btn secondary-button">Clear Result</button>
        </div>
    `;

    resultBox.hidden = false;
    animateScoreBars(resultBox);

    document.getElementById("anotherImageButton").addEventListener("click", showCTAnalysis);
    document.getElementById("clearCTButton").addEventListener("click", () => {
        resultBox.hidden = true;
        resultBox.innerHTML = "";
    });

    resultBox.scrollIntoView({ behavior: "smooth", block: "nearest" });
}

// =====================================================
// 11. PROJECT DASHBOARD
// =====================================================

function showProjectDashboard() {
    app.innerHTML = `
        ${renderNoticeRibbon()}
        ${renderHeader("dashboard")}

        <main class="page-shell view-enter">
            <button type="button" class="back-button" id="backButton">
                ${icons.arrowLeft}
                Back to Home
            </button>

            <header class="page-header">
                <span class="section-kicker">Architecture &amp; Metrics</span>
                <h1>Project Dashboard</h1>
                <p>Overview of datasets, model specifications, technology stack, and methodological limitations.</p>
            </header>

            ${renderDisclaimer()}

            <section class="stats-row">
                <div class="stat-card">
                    <div class="stat-value">276</div>
                    <h3>Survey Records</h3>
                    <p>After deduplication</p>
                </div>
                <div class="stat-card">
                    <div class="stat-value blue">1,097</div>
                    <h3>CT Scan Images</h3>
                    <p>3 image classes</p>
                </div>
                <div class="stat-card">
                    <div class="stat-value">15</div>
                    <h3>ML Features</h3>
                    <p>Tabular inputs</p>
                </div>
                <div class="stat-card">
                    <div class="stat-value blue">224&sup2;</div>
                    <h3>CNN Resolution</h3>
                    <p>PyTorch input</p>
                </div>
            </section>

            <section class="dash-section">
                <h2>CT Dataset Distribution</h2>
                <p>Image-level split across training, validation, and testing subsets (1,097 total images).</p>

                <div class="split-bar" aria-label="CT dataset split proportions">
                    <div class="split-train" style="width: 70%" title="Training: 767 (70%)"></div>
                    <div class="split-val" style="width: 15%" title="Validation: 165 (15%)"></div>
                    <div class="split-test" style="width: 15%" title="Testing: 165 (15%)"></div>
                </div>

                <div class="split-grid">
                    <div class="split-item">
                        <span class="split-dot-row"><span class="split-dot split-train"></span>Training</span>
                        <span class="split-val-text">767 (70%)</span>
                    </div>
                    <div class="split-item">
                        <span class="split-dot-row"><span class="split-dot split-val"></span>Validation</span>
                        <span class="split-val-text">165 (15%)</span>
                    </div>
                    <div class="split-item">
                        <span class="split-dot-row"><span class="split-dot split-test"></span>Testing</span>
                        <span class="split-val-text">165 (15%)</span>
                    </div>
                </div>
            </section>

            <section class="two-col-grid">
                <article class="spec-card">
                    <h2>Machine Learning Model</h2>
                    <p class="spec-subtitle">Tuned Logistic Regression</p>
                    <div class="spec-row"><span class="spec-key">Model Type</span><span class="spec-val">Supervised ML</span></div>
                    <div class="spec-row"><span class="spec-key">Input Features</span><span class="spec-val">15</span></div>
                    <div class="spec-row"><span class="spec-key">Output Classes</span><span class="spec-val">YES / NO</span></div>
                    <div class="spec-row"><span class="spec-key">Artifact</span><span class="spec-val">tuned_logistic_regression.joblib</span></div>
                </article>

                <article class="spec-card">
                    <h2>Deep Learning Model</h2>
                    <p class="spec-subtitle">Convolutional Neural Network (CNN)</p>
                    <div class="spec-row"><span class="spec-key">Framework</span><span class="spec-val">PyTorch</span></div>
                    <div class="spec-row"><span class="spec-key">Input Size</span><span class="spec-val">224 &times; 224</span></div>
                    <div class="spec-row"><span class="spec-key">Output Classes</span><span class="spec-val">Benign / Malignant / Normal</span></div>
                    <div class="spec-row"><span class="spec-key">Processing</span><span class="spec-val">CUDA GPU when available</span></div>
                    <div class="spec-row"><span class="spec-key">Artifact</span><span class="spec-val">cnn_best.pth</span></div>
                </article>
            </section>

            <section class="dash-section">
                <h2>Technology Stack</h2>
                <p>Core frameworks and libraries powering the frontend, API gateway, and inference pipeline.</p>

                <div class="stack-grid">
                    <div class="stack-group">
                        <h3>Frontend</h3>
                        <div class="chip-row">
                            <span class="tag-chip">HTML5</span>
                            <span class="tag-chip">CSS3</span>
                            <span class="tag-chip">JavaScript</span>
                        </div>
                    </div>
                    <div class="stack-group">
                        <h3>Backend</h3>
                        <div class="chip-row">
                            <span class="tag-chip">Java</span>
                            <span class="tag-chip">Spring Boot</span>
                            <span class="tag-chip">Python Flask API</span>
                        </div>
                    </div>
                    <div class="stack-group">
                        <h3>AI &amp; ML</h3>
                        <div class="chip-row">
                            <span class="tag-chip">Scikit-learn</span>
                            <span class="tag-chip">PyTorch</span>
                            <span class="tag-chip">NumPy &amp; Pandas</span>
                        </div>
                    </div>
                </div>
            </section>

            <section class="dash-section">
                <h2>Research Limitations</h2>
                <p>Important caveats to keep in mind when interpreting model outputs.</p>

                <ul class="limitation-list">
                    <li>This project is an educational research prototype and is not validated for medical diagnosis.</li>
                    <li>The CT dataset does not provide reliable patient-level identifiers; the split is therefore image-level, not patient-level.</li>
                    <li>Model scores represent raw outputs of the trained models, not clinical probabilities or disease-risk estimates.</li>
                </ul>
            </section>
        </main>

        ${renderFooter()}
    `;

    bindNavbarEvents();
    document.getElementById("backButton").addEventListener("click", () => navigateTo("home"));
    scrollToTop();
}

// =====================================================
// 12. INITIALIZE APPLICATION & HISTORY ROUTING
// =====================================================

window.addEventListener("popstate", () => {
    renderRoute(getCurrentRoute());
});

window.addEventListener("hashchange", () => {
    if (!isHandlingRoute) {
        renderRoute(getCurrentRoute());
    }
});

navigateTo(getCurrentRoute(), { replace: true });
