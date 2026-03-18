const API_BASE = "http://127.0.0.1:8000";

let selectedFile = null;

/* ---------------- TAB HANDLING ---------------- */
function showTab(tabId) {
    document.querySelectorAll(".tab").forEach(tab => {
        tab.classList.remove("active");
    });

    document.querySelectorAll(".tabs button").forEach(btn => {
        btn.classList.remove("active");
    });

    document.getElementById(tabId).classList.add("active");

    document
        .querySelector(`.tabs button[onclick="showTab('${tabId}')"]`)
        .classList.add("active");
}

/* ---------------- INITIAL LOAD ---------------- */
document.addEventListener("DOMContentLoaded", () => {
    showTab("summary");

    // Disable buttons until file upload
    document.querySelectorAll("button").forEach(btn => {
        if (btn.id !== "fileInput") btn.disabled = true;
    });

    document.getElementById("fileInput").addEventListener("change", (e) => {
        selectedFile = e.target.files[0];

        if (selectedFile) {
            document.querySelectorAll("button").forEach(btn => {
                btn.disabled = false;
            });
        }
    });
});

/* ---------------- COMMON FORM DATA ---------------- */
function getFormData(extra = {}) {
    if (!selectedFile) {
        alert("Please upload a PDF first");
        return null;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);

    for (const key in extra) {
        formData.append(key, extra[key]);
    }

    return formData;
}

/* ---------------- SUMMARY ---------------- */
async function getSummary() {
    const output = document.getElementById("summaryResult");
    output.innerHTML =
        `<div class="loading-box"><span class="spinner"></span>Generating summary...</div>`;

    const formData = getFormData();
    if (!formData) return;

    try {
        const res = await fetch(`${API_BASE}/summarize-offline`, {
            method: "POST",
            body: formData
        });

        const data = await res.json();
        output.textContent = data.summary || "No summary generated.";
    } catch (err) {
        output.textContent = "Error generating summary.";
    }
}

/* ---------------- Q&A ---------------- */
async function askQuestion() {
    const question = document.getElementById("questionInput").value.trim();
    const output = document.getElementById("qaResult");

    if (!question) {
        alert("Enter a question");
        return;
    }

    output.innerHTML =
        `<div class="loading-box"><span class="spinner"></span>Searching answer...</div>`;

    const formData = getFormData({ question });
    if (!formData) return;

    try {
        const res = await fetch(`${API_BASE}/ask-question`, {
            method: "POST",
            body: formData
        });

        const data = await res.json();
        output.textContent = data.answer || "No answer found.";
    } catch (err) {
        output.textContent = "Error fetching answer.";
    }
}

/* ---------------- RISK ANALYSIS ---------------- */
async function getRisks() {
    const output = document.getElementById("riskResult");
    output.innerHTML =
        `<div class="loading-box"><span class="spinner"></span>Analyzing risks...</div>`;

    const formData = getFormData();
    if (!formData) return;

    try {
        const res = await fetch(`${API_BASE}/analyze-risks`, {
            method: "POST",
            body: formData
        });

        const data = await res.json();

        if (!data.risks || data.risks.length === 0) {
            output.textContent = "No major risks detected.";
            return;
        }

        const formattedRisks = data.risks.map(r => `Risk: ${r.risk_type}\nSeverity: ${r.severity}\nClause: ${r.clause}`).join("\n\n---\n\n");
        output.textContent = formattedRisks;
    } catch (err) {
        output.textContent = "Error analyzing risks.";
    }
}

/* ---------------- CLAUSE GENERATOR ---------------- */
async function generateClause() {
    const clauseType = document.getElementById("clauseType").value;
    const output = document.getElementById("clauseResult");

    output.innerHTML =
        `<div class="loading-box"><span class="spinner"></span>Generating clause...</div>`;

    const formData = getFormData({ clause_type: clauseType });
    if (!formData) return;

    try {
        const res = await fetch(`${API_BASE}/generate-clause`, {
            method: "POST",
            body: formData
        });

        const data = await res.json();
        output.textContent = data.generated_clause || "Clause could not be generated.";
    } catch (err) {
        output.textContent = "Error generating clause.";
    }
}
