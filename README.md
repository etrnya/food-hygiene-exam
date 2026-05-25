# 國考智能學習與解題門戶 (MOEX AI Study Portal)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Offline First](https://img.shields.io/badge/Offline--First-IndexedDB-blueviolet)](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)
[![AI Powered](https://img.shields.io/badge/AI--Powered-Gemini%20%7C%20GPT%20%7C%20Claude-blue)](https://twinkleai.tw)

本專案是一個**離線優先 (Offline-First)**、**開源共享**的國家考試學習與 AI 智能解題平台。旨在協助考生結構化複習歷屆考古題，並透過本機法規與筆記檢索（RAG）約束 AI 模型，防範 AI 解題幻覺，提供高精準度、具引用出處的擬答。

> [!WARNING]
> **⚠️ AI 解題幻覺警語與限制**：AI 產生的擬答（特別是化學反應式、微生物學公式如 D值/z值計算、以及各法規條項號碼）可能存在幻覺、邏輯偏誤或計算錯誤。請使用者務必對照官方「全國法規資料庫」與權威教科書進行雙重核對，切勿盲信 AI 的單一答案。本平台定位為學習輔助與答題框架練習工具，而非官方標準答案。

*閱讀英文版說明：[English README](README_EN.md)*

---

## 🌟 核心特色

1. **離線優先 (Offline-First) 與本機快取**：
   * 下載後解壓縮，**雙擊 `study_portal.html` 即可直接開啟使用**，無須安裝複雜的資料庫或伺服器。
   * **本機即時解答快取 (Local Caching)**：新版實作了即時解題本機快取。當您點擊「AI 即時解題」後，回答會自動保存至本機。下次重複點開同題時，將直接載入快取，**不消耗任何 API Token**，兼顧隱私與零成本。
2. **多功能集中設定視窗 (Settings Modal)**：
   * 將原先雜亂的 API 金鑰設定、合規聲明、自訂題庫匯入整合至集中式設定視窗中。
   * **研讀數據備份/還原 (Data Backup/Restore)**：支援將個人筆記、AI 即時解答快取、自訂合成卡片及金鑰設定一鍵導出為單一 JSON 備份檔，避免瀏覽器清理快取時遺失學習數據。
   * **卡片與解答導出 (Markdown Export)**：新版在即時 AI 解答及 AI 智慧合成複習卡頁面新增了「複製 Markdown」與「下載為 .md 檔」功能，方便學習者將 AI 的優質回答直接同步到個人筆記系統（如 Obsidian、Notion）或列印研讀，不需重覆消耗 Token。
   * **關於專案**：提供 GitHub 專案首頁連結（https://github.com/etrnya/food-hygiene-exam）及作者 `etrnya` 的開發資訊。
3. **優化側邊欄與響應式折疊**：
   * 側邊欄加寬至 320px，提供更流暢的長標題閱讀體驗。
   * 支援**側邊欄一鍵收折/展開與釘選功能**，當開啟題目細節時自動優化版面，讓學習專注度最大化。
4. **法規約束防幻覺 (RAG-Driven & Provenance)**：
   * 專為食品衛生檢驗及食品技師設計，內建最新食安法規大綱。
   * 支援在瀏覽器本機端載入最新法規、參考書 PDF 或個人筆記，使用本機檢索約束 AI 模型（Context），防範 AI 幻覺，且解答自動標明引用條文出處，確保答案可驗證性。
5. **安全金鑰本機儲存與模型成本效益**：
   * 考生的 API Key（支援 Google Gemini 2.5 Pro / Flash 等）僅儲存於本機網頁 `localStorage`，直接從瀏覽器發送請求，絕不上傳至任何第三方伺服器。
   * **AI 模型成本效益指南**：推薦使用 **Gemini 2.5 Flash**，其速度極快，且每百萬 token 價格比 Claude 3.5 Sonnet 便宜數十倍，搭配本機快取，可實現極高性價比的智能解題體驗。

---

## 🏗️ 系統架構與開發決策 (Architecture & Tech Decisions)

本專案採用了極致的**離線單檔案 (Single-page app) 純前端**設計，背後有著明確的架構決策與考量：

### 1. 為什麼採用 LocalStorage 替代 IndexedDB？
在最初規劃（RPD）中，我們曾考慮使用由 Dexie.js 封裝的 IndexedDB。但在實際實作中，我們選擇了原生的 `LocalStorage`，原因如下：
* **完全離線與零外接 CDN 依賴**：為了使網頁在完全沒有網路（或在嚴格內網）的環境下雙擊 HTML 就能 100% 運行，我們避免了載入任何外部資料庫套件（如 Dexie.js 等 CDN）。
* **同步狀態管理的穩定性**：LocalStorage 提供簡單且同步的 `getItem`/`setItem` 方法，不需要處理非同步的 `IndexedDB` 交易與開啟讀寫狀態，大幅降低了代碼的複雜度。
* **容量契合**：本專案結構化題庫（約 700+ 題）加上考生的個人筆記與快取擬答，整體體積僅約 `200KB ~ 400KB`，遠低於大部分主流瀏覽器對單一網域 `localStorage` 規定的 **5MB 容量限制**。因此，使用 LocalStorage 是兼顧極速、極簡與高穩定性的最佳解。

### 2. 為什麼僅支援 Google Gemini 獨佔？
本平台目前專注於 Google Gemini 系列大模型，其技術考量包括：
* **原生瀏覽器跨網域直連 (CORS 支援)**：OpenAI (ChatGPT) 與 Anthropic (Claude) 的 API 網域設有嚴格的 CORS 限制，**禁止從瀏覽器端（前端）發送直接連線**，這迫使開發者必須搭建一個後端中轉伺服器 (CORS Proxy)。而中轉伺服器不僅會增加維護成本，更會導致考生的個人 API Key 有外洩給第三方的安全風險。
* **安全與隱私首選**：Google Gemini API 允許直接從靜態 HTML 中進行 HTTPS 直連。因此，本專案可在無任何後端伺服器的情況下，安全地讓考生的 Key 留在本機，實現真正的 100% 隱私安全。
* **性價比與超長 Context**：Gemini 2.5 Flash 的免費額度非常大，且付費費率極低，非常適合考生進行高頻次、大容量的考古題研讀，不會產生高昂的 Token 費用支出。

---

## 📂 專案目錄結構

*   `study_portal.html`：高質感毛玻璃風格的單頁學習門戶網頁。
*   `questions_db.js`：匯出的結構化考題資料庫（本專案隨附之 `categorized_questions.json` 與 `questions_db.js` 內含 **101 年至 114 年** 食品衛生檢驗高考、普考、專技高考的結構化考題，共計 **725 題**）。
*   `answers_db.js`：預先載入的精選核心考題 AI 滿分擬答與知識卡片。
*   `dictionary.md`：專案核心資料結構（Question/Law/Provenance Schema）的定義辭典。
*   `rpd_draft.md`：專案規格規劃書。
*   `query_moex_category_robust.py`：基於 Playwright 的考選部高級查詢自動化爬蟲腳本。
*   `download_and_extract_async.py`：非同步歷年考卷 PDF 下載與文字自動提取器。
*   `extract_questions.py`：考題純文字智慧分割與結構化解析腳本。
*   `categorize_questions.py`：階層式主題分類與大綱生成腳本。
*   `downloads/`：下載的原始 PDF 試卷目錄。
*   `extracted_texts/`：PDF 提取出的純文字目錄。
*   `archive/`：開發與測試用歷史腳本封存區。

---

## 🚀 快速上手 (Quick Start)

### 考生/學習者：
1. 下載本專案的 ZIP 壓縮包並解壓縮。
2. 雙擊開啟 **`study_portal.html`**。
3. 點選左下角的 **「設定」 (齒輪圖示)** 開啟設定面板。
4. 在「AI 解題設定」中輸入您的 Gemini API Key 並儲存。
5. 開始依科目、主題瀏覽考題，撰寫筆記。
6. 點擊「呼叫 Gemini AI 即時解題」即可取得解答。完成後該題將會被標記上「自訂 AI」標章，且解答會永久快取於本機。
7. 定期點開設定面板中的「研讀數據備份」頁籤，點擊「立即導出備份」以下載備份檔。

### 🔄 題庫更新與維護指南 (題庫擴充教學)
若您想在未來（例如 115 年、116 年考試釋出時）為本系統**新增食品衛生檢驗年度考題**，請安裝 Python 環境並執行以下步驟：

1. **安裝相依套件**：
   ```bash
   pip install httpx pypdf playwright beautifulsoup4
   playwright install chromium
   ```
2. **爬取考選部試卷對照表**：
   打開 `query_moex_category_robust.py`，調整 `target_years` 變數（例如加入 115）與考試種類關鍵字，然後執行：
   ```bash
   python query_moex_category_robust.py
   ```
3. **高併發非同步下載 PDF 並轉為文字**：
   ```bash
   python download_and_extract_async.py
   ```
4. **正規表達式智慧切割考題**：
   ```bash
   python extract_questions.py
   ```
5. **分科主題歸類與 JSON 生成**：
   執行分類腳本（會讀取關鍵字設定將題目分流到六大科目與子主題）：
   ```bash
   python categorize_questions.py
   ```
6. **更新前端預設題庫**：
   * 將生成的 `categorized_questions.json` 內容複製，並覆蓋 `questions_db.js` 中的整個 `window.QUESTIONS_DB = {...}` 物件；
   * 或者，您也可以在網頁的「設定」➔「自訂題庫匯入」中上傳 `categorized_questions.json` 直接載入本機。

---

### 🎓 如何將專案移植至其他考試科目 (Other Exams Adaptation)
本平台採用「軟體引擎與資料內容完全分離」的設計，代表它並不只限於食品衛生檢驗。您可以極易地將其改造為其他國考或專業科目（例如：藥師、土木、法律、醫師等）：

1. **重新打包您的 `questions_db.js`**：
   編寫或用腳本生成一份符合以下格式的 `questions_db.js` 或 JSON 檔：
   ```javascript
   window.QUESTIONS_DB = {
       "您的新考科科目名稱": {
           "主題 Topic 1: 概念 A": [
               {
                   "id": "Q_UNIQUE_ID_001",
                   "year": "114年",
                   "level": "高考三級",
                   "subject": "您的新考科科目名稱",
                   "number": 1,
                   "text": "這是此考科的題目內容...",
                   "options": [] // 申論題請設為空陣列 []
               }
           ]
       }
   };
   ```
2. **替換科目視覺圖示**：
   開啟 `study_portal.html`，尋找 `const iconMap = {`，將舊的食品科目名稱改為您新考科的名稱，並設定對應的 FontAwesome 圖示（如 `fa-gavel` 代表法規、`fa-stethoscope` 代表醫療等）。
3. **微調 AI 提示詞大綱約束**：
   若新學科有特殊作答規範（如法律申論題需要三段論法），您可以至 `study_portal.html` 內修改 `callGeminiAPIStream` 函數中的 `promptText` 樣板，提供更精準的引導特徵。
4. **清空或重建解答庫**：
   清空 `answers_db.js` 與 `study_cards_db.js` 的預載資料（直接將其變數宣告為 `{}` 空物件），讓系統全權交由考生的 API 金鑰來即時生成並儲存新解答。

---

## 🌐 部署至 GitHub Pages (Deployment Guide)

本專案完全為**客戶端 (Client-side) 靜態架構**，無須任何後端伺服器或資料庫維護成本，非常適合免費部署於 GitHub Pages 上：

1. **建立 GitHub 儲存庫**：在您的 GitHub 帳號下建立一個新的 Repository（例如 `moex-study-portal`）。
2. **推送代碼**：將本專案的程式碼（包含 `study_portal.html`、`questions_db.js`、`answers_db.js`、`study_cards_db.js` 及其它必要資源）推送到您的 GitHub 儲存庫。
3. **啟用 Pages**：
   * 進入儲存庫的 **Settings** -> **Pages**。
   * 在 **Build and deployment** 下，選擇從分支部署（通常為 `main` 分支的 `/ (root)` 目錄），點擊 **Save**。
4. **共享與使用**：
   * 數分鐘後，GitHub 將提供您的專案網址（如 `https://<username>.github.io/moex-study-portal/study_portal.html`）。
   * **任何人打開此網址**，均可在左側輸入他們自己的 Gemini API Key（安全儲存於該使用者瀏覽器的本機 `localStorage`，絕不上傳），即可開始即時解題與生成複習卡。
   * 若不使用 API Key，使用者亦可直接點擊「複製 AI 提示詞」，手動貼到各大 LLM 網頁端取得解答。

---

## 🛡️ 公共安全與合規政策聲明 (Public-Safety Policy)

本專案嚴格遵循公共安全、個人隱私與智慧財產權保護政策：

1. **零隱私收集與本機快取安全**：本專案為離線優先設計，所有使用者筆記、API 金鑰、快取之 AI 即時解答及自訂學習卡均儲存在使用者本機網頁的 `localStorage` 中。系統無後端、無資料上傳行為，絕不收集或儲存任何個人隱私、醫療、病人資訊。
2. **數據自由控制 (Backup & Restore)**：提供一鍵備份匯出與匯入功能，您擁有對個人所有學習數據的完全控制與擁有權，隨時可以導出或在本機徹底清除。
3. **版權合規 (不公開未授權原文)**：
   * 本儲存庫公開提供的 `questions_db.js` 與 `answers_db.js` **僅包含原創編寫或經學術重構後的教育型模擬題目與解析**。
   * 本專案不存放或散佈任何未經授權的教科書內容、付費學術期刊全文、以及未獲授權的原始考卷題幹或 NephSAP 題幹原文。
   * 任何非 open-access 或授權不明的來源，本專案僅提供文獻引用 (Bibliographic Citation) 與官方網址連結，不公開亦不儲存原文。
4. **本機自建模式 (Bring Your Own Data - BYOD)**：
   * 本專案隨附的 Python 自動化腳本（如 `query_moex_category_robust.py` 等）僅作為開源的本機自動化工具。
   * 學習者若為個人讀書與學術研究需要，可自行在**個人電腦本機環境**中執行這些腳本，從官方公開管道下載並編譯個人專屬的歷屆考題資料庫。該過程完全發生在使用者本機端，符合合理使用規範，且避免了將受版權保護的內容公開上傳至網路。
5. **引擎與資料分離 (Engine-Data Separation) 與共享指南**：
   * 為確保代碼庫的法規合規性，**本專案 Git 原始碼庫保持極致乾淨，僅儲存 UI 與原創教育模擬題**，不將政府考卷的大量原文直接簽入 (commit) 程式碼歷史紀錄中。
   * **最佳共享實踐**：若您想將爬取整理好的 700+ 題完整歷屆考題資料庫 (`categorized_questions.json` 或 `questions_db.js`) 分享給同學或他人，最安全且乾淨的做法是：
     1. 保持 Git 原始碼庫乾淨無考卷全文。
     2. 在 GitHub 儲存庫上建立一個 **GitHub Release (發行版)**。
     3. 將完整編譯好的資料庫檔案作為 **Release Assets (發行附件)** 上傳（例如上傳 `categorized_questions.json` 壓縮檔）。
     4. 其他使用者只需下載該 JSON/JS 檔案，打開此網頁並點選 **「設定」➔「自訂題庫匯入」➔「選擇題庫檔案」** 匯入，便能一鍵載入全部考古題！這既實現了版權安全隔離，又提供了極其流暢的考題同步共享體驗。

---

## ⚖️ 開源授權

本專案採用 [MIT License](LICENSE) 授權釋出，歡迎學術、個人學習與教學使用。
考題文獻引用與資料來源為中華民國考選部 (MOEX) 公開資訊，版權屬原官方機構所有。

