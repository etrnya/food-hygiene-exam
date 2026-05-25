# 國考智能學習與解題門戶 (MOEX AI Study Portal) 專案規劃規格書 (RPD)

> [!NOTE]
> 本規格書依據專家審查意見進行了深度修正，納入精準的 Question Schema、階層式主題大綱、IndexedDB 離線儲存架構、以及基於瀏覽器本機端運行的 RAG 防幻覺引擎。

---

## 1. 專案說明與系統目的 (System Purpose)
本專案旨在提供一個**離線優先 (Offline-First)**、**開源共享**的國家考試學習與 AI 智能解題平台。
由於國家考試歷屆考題皆以 PDF 格式分散在考選部官方網站中，且常包含複雜的雙欄、表格與掃描圖片，導致考生難以進行結構化主題複習。此外，傳統 AI 解題常因缺乏最新法規約束與檢索依據，產生嚴重的「幻覺」，給出過時或錯誤的答案。

本系統透過 **OCR + 規則雙重管道 (Dual-Pipeline)** 技術批量抓取、解析、與清洗考選部歷屆試題，並將考題完全結構化分科分類。前端介面為純 HTML/JS 單頁應用，使用者無須安裝複雜的後端資料庫，可直接使用自己的 API Key 於瀏覽器中安全地調用 Google Gemini、OpenAI 或 Claude 模型進行答題，並能載入個人筆記或最新法規（如食安法）作為本機 IndexedDB 與向量 RAG 的檢索依據，防範幻覺並提高解答的可驗證性（提供引用標示）。

---

## 2. 系統範圍 (System Scope)

### 2.1 資料獲取與解析管道 (Data Pipeline & Version Control)
*   **多考科通用爬蟲**：支援依據考科識別碼或關鍵字（如：食品衛生檢驗、食品技師），動態調用考選部高級查詢系統，批量下載 PDF 考卷。
*   **OCR 與結構化提取 (OCR Fallback Pipeline)**：
    *   主要解析使用 `pypdf` / `pdfplumber` 進行數位文本提取。
    *   針對掃描版 PDF，導入 OCR Fallback 機制（支援 `OCRmyPDF` / `Tesseract` 引擎）。
    *   計算 **解析可信度評分 (Parser Confidence Score)**，對格式紊亂的題目打上警告標記，供人工修正。
*   **可攜式增量更新格式**：所有提取的題目、法規及 AI 擬答均採用 **JSONL (JSON Lines)** 格式存儲於源碼庫中，便於 Git 進行版本控制、增量更新與 Diff 審查。
*   **版本控制系統**：
    *   **題目版本控制**：記錄題目的修改歷史、更新時間與編輯者。
    *   **法規版本系統**：明確標記檢索用法律條文的修訂日期與有效狀態，防止 AI 引用舊法答題。

### 2.2 離線學習門戶端 (Offline Study Portal Web App)
*   **IndexedDB 離線資料庫**：放棄傳統 5MB 限制的 `localStorage`，改用 **IndexedDB** 儲存數千道考題、大量個人筆記、法規條文與本機向量索引（Vector Index）。
*   **樹狀階層式主題分類 (Hierarchical Taxonomy)**：
    *   採用多層級 JSON 大綱，支援多重分類與別名映射（Alias Mapping），防範主題定義膨脹。
*   **多模型 API 金鑰本機管理**：金鑰儲存於本機 IndexedDB/LocalStorage，直接從瀏覽器端發送 API 請求，代碼完全不經過第三方後端，確保密鑰安全。
*   **本機 RAG 檢索與引用引擎 (Browser-side RAG)**：
    *   **切塊策略 (Chunking Strategy)**：法規以「單條法條」為切塊；參考書以「段落」或「題目解析」為切塊。
    *   **混合檢索 (Hybrid Search)**：在網頁端整合 **BM25 文本檢索** 與 **向量檢索**（使用 ONNX Runtime Web 於瀏覽器運行輕量 Embedding 模型），計算最相關的條文作為 Prompt 上下文。
    *   **來源追蹤與引用 (Provenance & Citations)**：AI 解答必須精確列出引用的法規名稱、條號與可信度資訊，不得憑空捏造條文內容。
    *   **CoT 替代引導**：不依賴要求模型展示推理過程，改為「依據提供法規逐步分析，並引用條文來源」的客觀推導。

### 2.3 知識源治理與防污染機制 (Knowledge Governance & Pollution Defense)
*   **知識可信度金字塔 (Knowledge Trust Pyramid)**：
    *   **Level A (官方法規/公告，權重 1.0)**：全國法規資料庫、公報等，為系統最高權威。
    *   **Level B (官方標準/經典教材，權重 0.85)**：食藥署公告檢驗方法、AOAC Methods、大學經典教科書（如 Fennema, Lehninger）。
    *   **Level C (專家整理/補充教材，權重 0.6)**：教授講義、名師整理。
    *   **Level D (個人讀書筆記，權重 0.3)**：考生自行輸入的學習心得。
    *   **Level E (未驗證/AI生成內容，權重 0.1)**：非權威或 AI 自身產出的資料。
*   **混合檢索加權排序 (Weighted Retrieval)**：本機檢索排序公式調整為：`Final_Score = Similarity_Score * Retrieval_Weight`。確保高相似度但低可信度（如 Level D/E）的資料不會在解題時凌駕於權威法條之上。
*   **知識污染防禦系統 (Pollution Defense)**：使用者上傳自定義文件時，系統對文件進行特徵分析（包含政府/學術域名驗證、ISBN/DOI 簽章校驗、AI 寫作特徵檢測），自動判定並標示可信度等級，防止劣質或 AI 二手內容污染知識庫。
*   **引導型學習教練範式 (Learning Coach Mode)**：解題渲染不再只是單向提供答案，必須包含：
    1. 引用依據與可信度等級（明確標示來源等級為 A/B/C/D/E）。
    2. 選用該法條/方法的推論依據與適用性判定。
    3. 陷阱分析（其他干擾項為何錯誤、常見國考易錯點）。
    4. 答題爭議說明（理論教科書與法律實務見解之差異）。
    5. 解題可信度總評估。

---


## 3. 角色權限 (Roles & Permissions)

由於系統採離線優先與無伺服器架構，角色與權限均在客戶端運行：

| 角色 | 適用對象 | 權限與功能範圍 |
| :--- | :--- | :--- |
| **一般考生 (Student)** | 所有下載並開啟 Portal 的使用者 | 1. 瀏覽所有學科與主題考題。<br>2. 設定個人 API Key 與選擇解題模型（Gemini/GPT/Claude）。<br>3. 上傳個人參考書/法規文件進行本機 RAG 檢索解題。<br>4. 撰寫與儲存個人讀書筆記與模擬擬答（儲存於 IndexedDB）。<br>5. 匯出/匯入個人筆記備份。 |
| **開源貢獻者 (Contributor)** | 開發人員、教師或考題整理志工 | 1. 執行爬蟲與解析腳本更新題庫（JSONL 格式）。<br>2. 編輯與擴充考科大綱分類字典 (`taxonomy.json`)。<br>3. 批次產生高頻考題擬答並打包寫入 `answers_db.jsonl`。<br>4. 推送更新至 GitHub 供大眾下載。 |

---

## 4. 作業流程 (Workflow)

### 4.1 通用多考科爬取與 OCR 結構化解析流程 (MOEX Scraper Pipeline)
本流程主要由開發者或開源貢獻者執行，用於增量更新考題資料庫，支援多學科擴充。

```mermaid
graph TD
    A[輸入參數: 考科代碼/關鍵字/年份起訖] --> B[Playwright 模擬瀏覽器查詢考選部]
    B --> C[比對 questions.jsonl 進行去重]
    C --> D[httpx 非同步下載新 PDF 試卷]
    D --> E{偵測 PDF 是否有文字?}
    E -->|有文字| F[pypdf 提取純文字]
    E -->|無文字/掃描版| G[OCR Fallback: OCRmyPDF/Tesseract]
    F --> H[計算解析可信度 Parser Confidence]
    G --> H
    H --> I[正則表達式自動切割試題]
    I --> J[依據 taxonomy.json 大綱與別名匹配分類]
    J --> K[寫入或追加至 questions.jsonl]
```

1. **參數輸入**：執行爬蟲腳本時，輸入目標考科代碼（如食品衛生檢驗、食品技師）、篩選關鍵字與民國年份範圍。
2. **自動化檢索**：Playwright 啟動無頭瀏覽器，自動導航至考選部試題查詢頁面，選取條件並點擊查詢，爬取結果列表。
3. **去重比對**：與專案中現有的 `questions.jsonl` 進行 `question_id` 比對，僅針對新考卷或修改過的考卷進行後續處理。
4. **非同步下載**：透過 `httpx` 非同步下載考卷 PDF，並加入隨機延遲（1-2秒）防範 IP 被鎖。
5. **文字提取分流 (Dual-Pipeline)**：
   * **管道 A**：使用 `pypdf` 提取純文字，若提取出的文字長度大於 50 字，則直接採用。
   * **管道 B (OCR Fallback)**：若提取字數小於 50 字（如老舊掃描版考卷），調用系統安裝的 `Tesseract` 或 `OCRmyPDF` 進行光學字元識別，補齊純文字。
6. **解析可信度評估**：針對提取的文字進行格式檢查，計算可信度評分（如：是否有亂碼或特殊字元比例過高），並寫入 Meta 資訊中。
7. **題目智慧分割**：使用正則表達式識別中文題號開頭（如 `一、`, `二、`），將考卷分割為單一題目的 Question 物件。
8. **分類路由 (Taxonomy Routing)**：比對 `taxonomy.json` 中的階層關鍵字與別名表，自動判定考題所屬的知識主題。
9. **資料庫更新**：以 JSONL 格式追加寫入原始庫，便於 Git 進行差異對比。

---

### 4.2 前端客戶端啟動與 IndexedDB 同步流程 (Client Bootstrapping)
本流程在考生雙擊打開 `study_portal.html` 時自動執行。

```mermaid
sequenceDiagram
    participant User as 考生 (Browser)
    participant Portal as study_portal.html
    participant DB_JS as questions_db.js
    participant IDB as IndexedDB (Local)
    
    User->>Portal: 雙擊開啟頁面
    Portal->>Portal: 載入內建 JS 資料庫
    Portal->>IDB: 初始化資料庫結構與版本檢測
    alt 資料庫為空 或 版本較舊
        Portal->>DB_JS: 讀取最新考題與預置解答
        Portal->>IDB: 增量寫入 questions 與 answers 表
    end
    Portal->>IDB: 載入使用者本機筆記與偏好設定
    Portal->>Portal: 渲染階層式大綱與統計儀表板
    Portal->>User: 呈現高質感研讀介面
```

1. **靜態載入**：瀏覽器載入 HTML 後，同步載入預置的 `questions_db.js` 與 `answers_db.js`。
2. **IndexedDB 初始化**：建立並開啟本機 IndexedDB（名為 `MOEX_STUDY_DB`），建立相關對照表：`questions`、`laws`、`user_notes`、`ai_answers`。
3. **版本比對與增量寫入**：
   * 讀取 IndexedDB 中儲存的資料庫版本。
   * 若發現 `questions_db.js` 攜帶的版號高於本機資料庫，則執行增量更新，將新考題寫入 IndexedDB，同時**保留並合併使用者原有的個人筆記與解題紀錄**。
4. **狀態復原**：從 `localStorage` 讀取考生設定的 API Key 與上次選取的考科，渲染左側科目樹與大綱列表。

---

### 4.3 離線本機 RAG 與 AI 引用解題驗證流程 (Local RAG & Verification)
本流程在考生針對某道題目點選「AI 智能解析」時觸發。

```mermaid
graph TD
    A[選定考題與點擊 AI 智能解析] --> B[讀取本機 IndexedDB 中的法規與教科書文本]
    B --> C[文本切塊與網頁端混合檢索: BM25 + 向量相似度]
    C --> D[篩選出關聯度最高之前 3 筆法條片段]
    D --> E[組裝 AI Prompt: 包含法規背景資料與條文引用限制]
    E --> F[從本機 localStorage 讀取 API Key]
    F --> G[直接向 AI 模型發送 HTTPS 請求]
    G --> H[AI 串流回傳並依據約束產出擬答]
    H --> I[前端使用 marked.js 即時渲染 Markdown 答案]
    I --> J[將解題結果與檢索元數據寫入 IndexedDB]
```

1. **觸發檢索**：系統擷取選定考題的題目文字。
2. **本機文本切塊檢索 (Local RAG)**：
   * 從 IndexedDB 中取出「食品安全衛生管理法」等最新法條與教材。
   * 將法規與教材文本按「條」或「段落」進行切塊（Chunking），並關聯其在 `knowledge_sources` 表中註冊的權重 (Retrieval Weight)。
   * 網頁端執行 **BM25 關鍵字檢索** 與向量檢索，並將檢索結果乘以其來源的權重比重 (`Similarity * Retrieval_Weight`) 進行最終排序。
3. **法規約束 Prompt 組裝**：
   * 取出分數最高的前 3 條法規條文或教材片段。
   * 將其作為 Prompt 中的 `Context`，同時將其可信度等級 (Level A/B) 傳入 Prompt。
   * 注入約束提示詞：限制 AI 進行發散推論，強制要求依據給定法規回答，並**必須明確引用條文名稱與條號**。
4. **安全 API 呼叫**：讀取儲存在本機的金鑰，由瀏覽器直接對 Google Gemini、OpenAI 或 Claude 的 API 端點進行非同步 HTTPS 請求。
5. **渲染與存檔**：
   * 前端使用 `marked.js` 即時串流渲染 Markdown。
   * 答案生成完畢後，將包含模型名稱、使用溫度、檢索引用法條在內的「解題來源追蹤（Answer Provenance）」中繼資料與擬答一同寫入 IndexedDB，方便日後校對。


## 5. 技術限制 (Technical Constraints)

本系統為「無伺服器離線優先」架構，技術堆疊區分為**本機執行之 CLI 資料管道**以及**瀏覽器端運行之學習門戶**。

### 5.1 前端核心技術限制與套件
*   **介面開發與排版**：採用原生 HTML5、CSS3 (預設深色毛玻璃主題)，完全不依賴 Tailwind 或 React/Vue 等框架，確保在任何環境下皆能透過雙擊 `study_portal.html` 直接載入。
*   **本機儲存 (IndexedDB Wrapper)**：採用 **Dexie.js** (約 20KB)。它是 IndexedDB 的輕量化封裝庫，提供強大的 Promise 鏈式查詢、索引優化與資料遷移機制。
*   **Markdown 解析**：採用 **marked.js**，以串流 (Stream) 形式將 AI 回傳的 Markdown 純文字渲染為符合閱讀排版的 HTML。
*   **本機混合檢索 (Local Search & RAG)**：
    *   **BM25 文本檢索**：使用原生 JS 實現的簡易 BM25 檢索，或導入 **FlexSearch** 進行中文字詞的索引與即時權重配對。
    *   **向量檢索 (ONNX Web)**：採用 **Transformers.js (@xenova/transformers)**，在瀏覽器端載入 ONNX 格式的超輕量級向量模型（如 `xenova/all-MiniLM-L6-v2`，大小約 20MB），進行本地端 Embedding 計算與餘弦相似度對比。
*   **API 通訊**：直接使用瀏覽器原生 `fetch` API，支援呼叫 Google Gemini, OpenAI 及 Anthropic 的 Server-Sent Events (SSE) 串流協定。

### 5.2 資料管道 (Python CLI) 技術限制與套件
*   **開發環境**：Python 3.10+。
*   **動態網頁爬蟲**：採用 **Playwright (Python)** 驅動 Chromium，用以模擬 ASP.NET 頁面回傳狀態 (ViewState / EventValidation) 並破解考選部的動態查詢。
*   **文字提取**：
    *   主要管道：採用 `pypdf` 與 `pdfplumber` 讀取向量式 PDF 考卷。
    *   OCR 管道：針對老舊掃描版，調用系統的 `Tesseract-OCR` 或透過 `OCRmyPDF` 進行離線批次識別。
*   **資料儲存與版本控管**：題目與參考解析輸出為 **JSONL (JSON Lines)** 格式，每行代表一個獨立 JSON，確保 Git Diff 的清晰度，並減少衝突。


## 6. 資安規範 (Security Standards)

由於系統採用「無伺服器離線優先」的無後端架構，資安防護的核心在於**客戶端瀏覽器沙箱防禦**與**金鑰生命週期管理**。

### 6.1 API 金鑰隔離與本機儲存安全
*   **零伺服器傳輸 (Zero-Transit)**：考生的 API 金鑰（如 Gemini、OpenAI 或 Claude 密鑰）**絕不**上傳至任何第三方雲端或代理伺服器。所有網路呼叫均由考生瀏覽器直接與 AI 官方端點建立 HTTPS 連線。
*   **儲存隔離 (Storage Isolation)**：
    *   金鑰加密儲存於瀏覽器本機的 `localStorage` 或 IndexedDB 中。
    *   提供「暫存模式」：使用者可選擇「關閉瀏覽器即忘記金鑰」，此時金鑰僅存在於記憶體中的 JavaScript 變數中，不寫入硬碟。
*   **防 Git 洩漏**：在專案 `.gitignore` 中明確排除任何 `.env` 或 `local_secrets.json` 等金鑰設定檔，防止開發者或開源貢獻者將開發用金鑰推送至 GitHub 公開倉庫。

### 6.2 XSS 跨網站指令碼防護與 Markdown 清洗
*   **擬答渲染清洗 (Output Sanitization)**：AI 串流生成的擬答中若包含惡意 HTML 標記，直接渲染將導致跨網站指令碼攻擊 (XSS)。因此，在 `marked.js` 解析完 Markdown 後，必須使用簡易的 DOMPurify 邏輯或正則清洗，**禁止執行任何 `<script>` 標籤及 `onload`/`onerror` 等內聯 JavaScript 事件**。
*   **內容安全策略 (Content Security Policy, CSP)**：
    *   雖然在 `file:///` 離線模式下 CSP 限制較弱，但網頁代碼中仍將配置 CSP Meta 標籤，明確限制只能向以下官方域名發送 API 連線 (`connect-src`)：
        *   `https://generativelanguage.googleapis.com` (Gemini API)
        *   `https://api.openai.com` (OpenAI API)
        *   `https://api.anthropic.com` (Claude API)
        *   `https://cdn.jsdelivr.net` (CDN 靜態資源載入)

### 6.3 幻覺與內容可信度審查邊界 (AI Guardrails)
*   **可信度分級標記 (Verification Badges)**：
    *   **Level 3 (法規實證)**：解答中所引用的法規條文與 IndexedDB 本地法規庫內容 100% 字面匹配成功。
    *   **Level 2 (關聯指引)**：解答中有提及法條，但為 AI 概念性引用，未完全匹配條文內文。
    *   **Level 1 (純 AI 推理)**：無本地法規庫約束，純屬 AI 模型自身知識推理，標示「請審慎評估」。
*   **防幻覺系統 Prompt 約束**：系統提示詞中設置嚴格的負面約束（Negative Constraints），例如：*"若資料庫中無此法條，請說明查無條文，禁止捏造法規名稱或條號。"*

### 6.4 使用者資料備份與攜帶安全性
*   **本機明文匯出**：使用者個人筆記與自備擬答可一鍵匯出為標準 `JSON` 或 `Markdown` 封裝檔案，所有資料攜帶均在瀏覽器本機端使用 `Blob` 和 `URL.createObjectURL` 完成，保證不經過外部伺服器。


## 7. 資料庫 Schema (Database Design)

本系統主要資料庫存儲於瀏覽器端 **IndexedDB** 中，名為 `MOEX_STUDY_DB`。以下定義 5 張核心資料表的 Schema 設計及關聯性：

### 7.1 IndexedDB 資料表定義 (Dexie.js 語法格式)

```javascript
// Dexie 資料表初始化 schema 定義
db.version(1).stores({
    questions: 'question_id, year, exam_type, subject, *topic, difficulty, question_type',
    laws: 'law_id, law_name, version_date, effective',
    law_chunks: 'chunk_id, law_name, article_num',
    knowledge_sources: 'source_id, title, source_type, authority_level, publisher, verified',
    user_notes: 'note_id, question_id, updated_at',
    ai_answers: 'answer_id, question_id, model, generated_at'
});
```

### 7.2 核心資料表欄位細節

#### 1. `questions` 表 (考題主表)
儲存從考選部解析出的所有考古題項目。
*   `question_id` (String, 主鍵): 唯一考題 ID (如 `moex-micro-114-高考-01`)
*   `year` (String): 民國年份 (如 `"114"`)
*   `exam_type` (String): 考試類別 (如 `"高考三級"`, `"食品技師"`)
*   `subject` (String): 考科名稱 (如 `"食品化學"`)
*   `topic` (Array of Strings, 多值索引): 歸屬的主題路徑 (如 `["食品良好規範/HACCP"]`)
*   `difficulty` (String): 難易度
*   `question_type` (String): 題型 (`"choice"` 或 `"non-choice"`)
*   `question_text` (String): 題目內容
*   `options` (Array, 可選): 選擇題選項
*   `official_answer` (String, 可選): 選擇題標準答案
*   `source_pdf` (String): 原始考卷檔名
*   `version` (String): 題目資料版本
*   `updated_at` (String): ISO 時間戳記

#### 2. `laws` 表 (法規主表)
儲存系統中做為約束 AI 回答的法規條文。
*   `law_id` (String, 主鍵): 法規唯一代碼 (如 `"law-food-safety"`)
*   `law_name` (String): 法規名稱 (如 `"食品安全衛生管理法"`)
*   `version_date` (String): 修訂/生效日期
*   `effective` (Boolean): 是否現行有效

#### 3. `law_chunks` 表 (法規切塊表)
用於 RAG 檢索的細分法條切塊，加速向量或文本匹配。
*   `chunk_id` (String, 主鍵): 切塊 ID (如 `"chunk-food-safety-art15"`)
*   `law_name` (String): 關聯之法規名稱
*   `article_num` (String): 條號 (如 `"第15條"`)
*   `content` (String): 該法條之完整內文
*   `embedding` (Float32Array, 可選): 本機端計算之 384 維度向量

#### 4. `knowledge_sources` 表 (知識源註冊表)
管理系統中做為約束 AI 的全部知識背景元數據。
*   `source_id` (String, 主鍵): 唯一來源代碼 (如 `src-food-law-safety`)
*   `title` (String): 書名或法規名稱
*   `source_type` (String): 類型 (`"law"`, `"standard_method"`, `"textbook"`, `"prep_material"`, `"user_notes"`)
*   `authority_level` (String): 可信度等級 (`"A"`, `"B"`, `"C"`, `"D"`, `"E"`)
*   `publisher` (String): 出版或發布單位
*   `edition` (String): 版次或修訂日期
*   `isbn_doi` (String): 國際標準書號或數位對象標識符
*   `verified` (Boolean): 專家驗證狀態
*   `retrieval_weight` (Number): 排序權重 (如 `1.0` 或 `0.85`)
*   `updated_at` (String): 更新時間

#### 5. `user_notes` 表 (使用者個人筆記與擬答表)
紀錄考生針對題目自行撰寫的重點。與 `questions` 表呈 **1:1** 關聯。
*   `note_id` (Integer, 自增主鍵)
*   `question_id` (String, 索引): 關聯之考題 ID
*   `note_text` (String): 個人讀書筆記內容
*   `user_answer_text` (String): 個人手寫擬答內容
*   `updated_at` (String): 最後修改時間

#### 5. `ai_answers` 表 (AI 智能解析歷史與 Provenance 表)
儲存 AI 模型生成的最佳答案及檢索來源元數據。與 `questions` 表呈 **1:N** 關聯（允許不同模型或不同參數的解答歷史共存）。
*   `answer_id` (String, 主鍵): 唯一解題 ID
*   `question_id` (String, 索引): 關聯之考題 ID
*   `model` (String): 解題所採用的模型名稱 (如 `"gemini-2.5-pro"`)
*   `prompt_template` (String): 解題所用的 Prompt 版本
*   `context_used` (Array of Objects): 檢索並提供給 AI 的法條或參考書切塊列表 (Provenance 追蹤)
*   `generated_answer` (String): AI 回傳的 Markdown 答案
*   `temperature` (Number): 溫度參數
*   `generated_at` (String): 生成時間

