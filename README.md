# 🧪 Interactive QA Automation CV – Haitam El Bathaoui

An interactive, web-based CV built for **Software Test Engineering & QA Automation** roles, paired with automated **Playwright + pytest** end-to-end tests that verify every section of the resume.

🌐 **Live Demo:** `https://haitam123.github.io/Lebenslauf-Haitam/`

---

## ✨ Features

- **Clean German CV Layout:** Structured according to German engineering hiring standards (`Kurzprofil`, `Beruflicher Werdegang`, `Ausbildung`, `Technische Kompetenzen`, `Projekte`, `Zertifizierungen`, `Sprachen`).
- **Built-in Interactive Playwright Self-Check:** Click **"Run Playwright CV Check"** directly on the page to validate DOM sections via `data-testid` selectors and view a live test execution summary.
- **Skill Category Filtering & Print/PDF Support:** Filter technical skills interactively or export cleanly to PDF (`Ctrl + P` / `Cmd + P`).
- **Real E2E Test Suite (`test_cv.py`):** Automated verification using Python, `playwright`, and `pytest`.

---

## 🛠️ Tech Stack

- **Frontend:** Semantic HTML5, CSS3 (Responsive & Print-ready), Vanilla JavaScript
- **Test Automation:** Python 3.11+, Playwright (`sync_api`), pytest

---

## 🚀 Run the Playwright Tests Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/haitam123/Lebenslauf-Haitam.git](https://github.com/haitam123/Lebenslauf-Haitam.git)
   cd Lebenslauf-Haitam
