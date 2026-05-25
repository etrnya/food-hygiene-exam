# MOEX AI Study Portal

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Offline First](https://img.shields.io/badge/Offline--First-IndexedDB-blueviolet)](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)
[![AI Powered](https://img.shields.io/badge/AI--Powered-Gemini%20%7C%20GPT%20%7C%20Claude-blue)](https://twinkleai.tw)

An **Offline-First**, **open-source** study and AI-assisted tutoring platform for National Exams (Taiwan MOEX). Designed to help students review past exam questions systematically while leveraging local regulations and personal study notes (RAG) to constrain AI models, preventing hallucinations and generating high-precision, citation-backed model answers.

> [!WARNING]
> **⚠️ AI Hallucination Warning & Limitations**: AI-generated model answers, chemical equations, microbiological calculations (e.g. D-value/z-value), and law article numbers can occasionally contain errors or hallucinations. Users **MUST** cross-verify answers against standard textbooks and the official Taiwan Laws & Regulations Database. This platform is an educational study aid, not an official scoring key.

*Read in Traditional Chinese: [繁體中文 README](README.md)*

---

## 🌟 Key Features

1. **Offline-First & Local Caching**:
   * Download the ZIP, unzip it, and **double-click `study_portal.html` to run the portal instantly**—no server setup, database installations, or internet CORS blockers required.
   * **Local Solver Caching**: The new version supports local caching for AI solver answers. When you click "Call Gemini AI Live Solver", the streamed answer is saved to `localStorage`. Opening the same question next time loads the cached content instantly **without consuming any API tokens**.
2. **Consolidated Settings Modal**:
   * Cluttered API settings, database imports, and policies are now clean and unified into a tabbed Settings Modal.
   * **Data Backup & Restore**: Easily export all personal study data (notes, cached AI answers, custom study cards) into a single JSON file. You can restore your data anytime, protecting against browser cache clearances.
   * **Markdown Export**: Brand new "Copy Markdown" and "Download as .md" buttons added directly on study cards and AI answers to help learners export high-quality notes to local knowledge tools (like Obsidian or Notion) without consuming extra API tokens.
   * **About Project**: Displays project author info (`etrnya`) and the home repository link (https://github.com/etrnya/food-hygiene-exam).
3. **Optimized Sidebar & Responsive Collapse**:
   * Expanded sidebar width to 320px for better long title readability.
   * Features a responsive **collapse/expand toggle button** to optimize viewing layout when diving into question details.
4. **Regulation-Constrained Answers (Local RAG)**:
   * Specially customized for the Food Hygiene & Inspection and Food Technologist categories, pre-loaded with national food safety law indexes.
   * AI generated answers enforce citation format rules, clearly linking back to specific law articles for verification.
5. **Secure Local Storage & Cost Efficiency**:
   * Your AI API Key (supporting Google Gemini 2.5 Pro / Flash, etc.) is stored 100% locally in `localStorage` and never sent to third-party servers.
   * **AI Model Cost Efficiency**: We recommend **Gemini 2.5 Flash** for everyday learning. Its response speed is fast and the pricing per million tokens is dozens of times cheaper than Claude 3.5 Sonnet. Combined with local caching, it offers a near zero-cost, high-performance study assistant.

---

## 🏗️ System Architecture & Decisions

This project adopts an extreme **offline-first, client-side static single-page app** design. The architectural decisions include:

### 1. LocalStorage instead of IndexedDB
In our initial specifications (RPD), we planned to use IndexedDB wrapped by Dexie.js. However, we finalized on native `LocalStorage` during implementation for the following reasons:
* **True Offline & Zero CDN Dependencies**: To ensure the dashboard can run 100% offline (e.g. by double-clicking the HTML file) without requiring any internet connection or external libraries, we eliminated all third-party database libraries.
* **Synchronous & Simple State Management**: LocalStorage utilizes synchronous `getItem` and `setItem` methods, which avoids the asynchronous transaction complexities of IndexedDB and significantly enhances codebase reliability.
* **Database Size Constraints**: The structured question database (~700+ questions) and user notes total around `200KB - 400KB`, which is well below the standard **5MB localStorage limit** across all modern browsers. Hence, LocalStorage is the most elegant, robust, and zero-dependency solution.

### 2. Google Gemini Exclusivity
We focused exclusively on Google's Gemini models for direct browser-to-API connectivity:
* **No Middleman Server Required (CORS Enabled)**: Unlike OpenAI (ChatGPT) and Anthropic (Claude), which block browser-based client-side requests via strict CORS headers, Google's Gemini API officially supports direct client-side HTTPS calls. Using OpenAI or Claude would force us to host a CORS Proxy server, increasing costs and exposing users' private API Keys to a third-party server.
* **Privacy & Security First**: Direct HTTPS connection to Google's official endpoints ensures your API Key remains completely within your browser's local sandbox, making it 100% private.
* **Cost Efficiency**: Gemini 2.5 Flash provides generous free tier quotas and extremely cheap pricing, making it the most economical choice for students.

---

## 📂 Repository Directory Structure

*   `study_portal.html`: Premium glassmorphic single-page study dashboard.
*   `questions_db.js`: Compiled JavaScript-loadable question database (the bundled `categorized_questions.json` and `questions_db.js` contain official MOEX Food Hygiene & Inspection exam questions from years **101 to 114**, totaling **725 questions**).
*   `answers_db.js`: Curated AI model answers and study cards for core exam questions.
*   `dictionary.md`: Schema dictionaries for Question, Law, and Provenance data models.
*   `rpd_draft.md`: Requirements Product Document (RPD) detailing the system spec.
*   `query_moex_category_robust.py`: Playwright-based crawler to query MOEX advanced search interface.
*   `download_and_extract_async.py`: Concurrently downloads PDF papers and extracts raw texts.
*   `extract_questions.py`: Smart question splitter and parser.
*   `categorize_questions.py`: Hierarchical categorization script.
*   `downloads/`: Downloaded original PDF exam papers.
*   `extracted_texts/`: Extracted text files.
*   `archive/`: Archive folder for testing and historical debug scripts.

---

## 🚀 Quick Start

### For Students:
1. Download the ZIP file of this repository and extract it.
2. Double-click **`study_portal.html`** to open the dashboard.
3. Input your AI API Key in the top toolbar settings.
4. Browse subjects and topics, write notes, or click "AI 智能解析" to obtain regulation-restricted, citation-rich answers!

### 🔄 Database Update & Maintenance Guide (Adding New Years)
To add new exam cycles (e.g. year 115, 116) or update the question database in the future, follow these data pipeline steps:

1. **Install Python Dependencies**:
   ```bash
   pip install httpx pypdf playwright beautifulsoup4
   playwright install chromium
   ```
2. **Scrape MOEX Exam URL Mapping**:
   Open `query_moex_category_robust.py`, add the new years to the `target_years` variable and adjust keywords, then run:
   ```bash
   python query_moex_category_robust.py
   ```
3. **Concurrent PDF Download & Text Extraction**:
   ```bash
   python download_and_extract_async.py
   ```
4. **Regex Question Segmenter**:
   ```bash
   python extract_questions.py
   ```
5. **Topic Classification & Database Rebuild**:
   This runs the classification model which groups questions into the 6 major subjects and topics:
   ```bash
   python categorize_questions.py
   ```
6. **Update Front-end Database File**:
   * Copy the contents of the generated `categorized_questions.json` and overwrite the entire `window.QUESTIONS_DB = {...}` block in `questions_db.js`.
   * Alternatively, you can upload `categorized_questions.json` directly via the web portal's Settings Modal ("Import Custom Database") to test locally.

---

### 🎓 Adapting the Platform for Other Exams (Transplanting Guide)
This platform implements strict "Engine-Data Separation", meaning it is completely agnostic of the subject matter. You can easily adapt it for other professional licensing exams (e.g. Pharmacy, Civil Engineering, Law, Nursing, etc.):

1. **Format Your Custom `questions_db.js`**:
   Format your custom questions into a JS file (or JSON file) following this schema:
   ```javascript
   window.QUESTIONS_DB = {
       "Your Custom Subject": {
           "Topic 1: Specific Concept": [
               {
                   "id": "Q_UNIQUE_ID_001",
                   "year": "114年",
                   "level": "高考三級",
                   "subject": "Your Custom Subject",
                   "number": 1,
                   "text": "The exam question text goes here...",
                   "options": [] // Leave empty array [] for essays/short-answers
               }
           ]
       }
   };
   ```
2. **Customize Subject Navigation Icons**:
   Open `study_portal.html` and search for `const iconMap = {`. Replace the keys with your new subject names and assign matching FontAwesome icon classes (e.g. `fa-gavel` for Law, `fa-stethoscope` for medicine).
3. **Tune AI RAG Instructions**:
   Adjust the `promptText` template inside the `callGeminiAPIStream` function of `study_portal.html` to reflect the specific answering standards of your target exam (e.g. IRAC method for Law exams, formula derivation format for Engineering exams).
4. **Clear Preloaded Datasets**:
   Empty the preloaded `answers_db.js` and `study_cards_db.js` databases by declaring them as `{}` empty objects. The application will then rely entirely on the student's API key to generate custom explanations and study cards on the fly.

---

## 🌐 Deployment on GitHub Pages

Since this project is completely a **client-side static web application**, it requires zero server-side maintenance costs and can be hosted for free on GitHub Pages:

1. **Create a GitHub Repository**: Create a new repository under your GitHub account (e.g., `moex-study-portal`).
2. **Push the Files**: Push the codebase (including `study_portal.html`, `questions_db.js`, `answers_db.js`, `study_cards_db.js`, and other resource files) to the repository.
3. **Enable GitHub Pages**:
   * Navigate to **Settings** -> **Pages** in your repository.
   * Under **Build and deployment**, select your deployment source as the `main` branch and `/ (root)` folder, then click **Save**.
4. **Access & Share**:
   * In a few minutes, your site will be live at `https://<username>.github.io/moex-study-portal/study_portal.html`.
   * **Any user who opens this URL** can paste their own Gemini API Key into the sidebar settings (saved securely in their browser's local `localStorage` and never sent to any remote server except Google's Gemini API endpoints via secure HTTPS) to begin study card generation and interactive learning.
   * If a user does not have an API key, they can simply click "Copy AI Prompt" to copy the structured prompt template and paste it manually into their choice of LLM web interface (ChatGPT, Gemini, Claude).

---

## 🛡️ Public-Safety & Copyright Policy

This project strictly aligns with privacy, public-safety, and copyright regulations:

1. **Zero Privacy Collection (No Patient Data)**: The application is designed to be entirely offline-first and client-side. No notes, search queries, or generated study materials are ever uploaded to a server. No patient information or medical histories are stored or collected.
2. **Copyright Compliance (No Raw Copyrighted Content)**:
   * The public `questions_db.js` and `answers_db.js` files provided in this repository **only contain rewritten educational scenarios and mock questions** for academic demonstration.
   * We do not host or distribute raw PDFs, copyrighted textbook contents, paid academic journals, or raw exam/NephSAP questions.
   * For non-open-access sources or items with unclear licensing, we only provide bibliographic citations and official source links without displaying the full text.
3. **Bring Your Own Data (BYOD) Local Compilation**:
   * The included Python scraper scripts are provided solely as open-source automation tools for local developer use.
   * To study with full past exam question banks, users can run these crawler and parser tools **locally on their own machines** to compile their own private `questions_db.js` databases. This keeps all raw public exam questions strictly on the user's local machine, complying with public hosting regulations.
4. **Engine-Data Separation & Distribution Guide**:
   * To ensure copyright safety and repository cleanliness, **this Git repository is kept strictly clean (UI code and original mock questions only)**. We do not commit official public exam question datasets to the source history.
   * **Best Practice for Sharing**: If you want to share the compiled 700+ question database (`categorized_questions.json` or `questions_db.js`) with classmates or others:
     1. Keep the Git codebase clean of public exam text content.
     2. Create a **GitHub Release** in your repository.
     3. Upload the compiled database files (`categorized_questions.json` or `questions_db.js`) as **Release Assets** (attachment files).
     4. Other users can download this attachment, open the public portal, and navigate to **"Settings" ➔ "Import Database" ➔ "Select Database File"** to import all questions instantly. This maintains clear copyright boundaries while providing an incredibly smooth distribution workflow.

---

## ⚖️ License

This project is released under the [MIT License](LICENSE).
Exam bibliographic citations and source data are based on public information published by the Ministry of Examination (MOEX), Taiwan.

