# 國考智能學習與解題系統 — 專案辭典 (Domain Glossary & Dictionary)

本文件定義專案中的核心資料結構、階層式主題分類結構、系統架構名詞，以確保開發語意一致。

---

## 1. 核心資料模型規格 (Core Data Schemas)

### 1.1 Question Schema (考題資料模型)
每個考題在系統中的 JSON 表達式必須符合以下欄位定義：

```json
{
  "question_id": "string (唯一識別碼，格式：moex-{subject_id}-{year}-{level_id}-{q_number})",
  "year": "string (ROC年份，如 '114')",
  "exam_type": "string (考試類別，如 '高考三級', '普考', '食品技師')",
  "subject": "string (科目名稱，如 '食品微生物學')",
  "topic": ["string (歸屬主題列表，階層路徑格式：大類/中類/小類)"],
  "difficulty": "string (難易度：'easy', 'medium', 'hard', 'undetermined')",
  "question_type": "string (題型：'non-choice' 申論題, 'choice' 選擇題)",
  "source_pdf": "string (原始 PDF 檔名)",
  "question_text": "string (完整題目純文字，包含子題配分)",
  "options": ["string (若為選擇題，選項列表；申論題則為空)"],
  "official_answer": "string (官方公佈答案；申論題通常為空)",
  "references": ["string (學術文獻/教科書引用來源)"],
  "law_reference": ["string (引用之法規與條文，如 '食品安全衛生管理法第15條')"],
  "related_questions": ["string (相關題目ID列表，用於關聯推薦)"],
  "version": "string (資料版本，如 '1.0.0')",
  "updated_at": "string (ISO 8601 時間戳記)",
  "editor": "string (最後編輯人/系統)"
}
```

### 1.2 Law Schema (法規版本資料模型)
作為 AI 檢索約束的法規條文結構：

```json
{
  "law_name": "string (法規名稱，如 '食品安全衛生管理法')",
  "version_date": "string (法規修訂/生效日期，如 '2024-04-17')",
  "effective": "boolean (是否為目前現行有效法規)",
  "chapters": [
    {
      "chapter_name": "string (章名，如 '第一章 總則')",
      "articles": [
        {
          "article_num": "string (條號，如 '第15條')",
          "content": "string (條文內容)"
        }
      ]
    }
  ]
}
```

### 1.3 AI Answer Provenance Schema (AI 解題來源追蹤)
每次呼叫 AI 產生答案時，必須附帶以下元數據以利審計與可信度渲染：

```json
{
  "answer_id": "string (解題ID)",
  "question_id": "string (關聯考題ID)",
  "model": "string (呼叫的模型名稱，如 'gemini-2.5-pro')",
  "context_used": [
    {
      "source_id": "string (關聯之 Knowledge Source ID)",
      "source_name": "string (來源名稱，如 '食品安全衛生管理法')",
      "authority_level": "string (來源可信度等級: 'A', 'B', 'C', 'D', 'E')",
      "chunk_text": "string (檢索到的文本片段)"
    }
  ],
  "prompt_template": "string (使用的 System/User Prompt 模板版本)",
  "generated_answer": "string (AI 生成之擬答 Markdown)",
  "answer_provenance": {
    "verification_level": "string (最終答案驗證等級：'Level 3' 法規匹配, 'Level 2' 概念引用, 'Level 1' 純AI推理)",
    "confidence_rating": "number (可信度得分，基於相似度與來源權重計算，0.0 - 1.0)",
    "traps_highlighted": "boolean (是否已標出考點陷阱與爭議)"
  },
  "generated_at": "string (ISO 8601 時間戳記)",
  "temperature": "number (模型參數溫度)"
}
```

### 1.4 Knowledge Registry Schema (知識源註冊規格)
此表註冊所有餵給 AI 作為 RAG Constraint 的權威知識庫元數據，以防止 AI 被無效或受污染的資料來源誤導。

```json
{
  "source_id": "string (唯一來源識別碼，格式：src-{category}-{type}-{name_slug})",
  "title": "string (法規、教科書或文件名稱，如 '食品安全衛生管理法')",
  "source_type": "string (類型：'law' 官方法規, 'standard_method' 官方公告檢驗方法, 'textbook' 權威教科書, 'prep_material' 考試整理, 'user_notes' 個人筆記)",
  "authority_level": "string (可信度等級：'A' 官方與法規最高, 'B' 教科書與標準方法高, 'C' 專家與整理中, 'D' 個人筆記低, 'E' 未經驗證/AI生成最低)",
  "publisher": "string (發布單位，如 '衛生福利部食品藥物管理署', 'AOAC International', 'Elsevier')",
  "edition": "string (版次或修訂日期，如 '第8版', '2025-01-01')",
  "isbn_doi": "string (可選，圖書 ISBN 或數位對象標識符 DOI，用於權威度交叉驗證)",
  "verified": "boolean (是否經過開源社群或專家審查核對)",
  "retrieval_weight": "number (檢索排序權重，0.0 - 1.0，如 A級為 1.0, B級為 0.85, D級為 0.3)",
  "updated_at": "string (ISO 8601 更新時間)"
}
```


---

## 2. 階層式主題大綱與別名 (Hierarchical Taxonomy & Alias)

考科的主題結構改為**階層樹狀結構**，並引入**別名對照表 (Alias Table)** 以防分類爆炸。

### 2.1 樹狀結構範例
```json
{
  "食品安全與衛生法規": {
    "食品良好衛生規範": {
      "GHP": ["良好衛生規範", "GHP準則", "廠房衛生"],
      "HACCP": ["危害分析重要管制點", "CCP", "重要管制點", "管制界限"]
    },
    "食品良好生產規範": {
      "GMP": ["優良製造標準", "GMP"]
    }
  }
}
```

### 2.2 別名解析規則
分類器在進行關鍵字匹配前，需先經由對照表進行標準化：
- `食添` ➔ `食品添加物`
- `毒素` ➔ `食物中毒與天然毒素`
- `食安法` ➔ `食品安全衛生管理法`

---

## 3. 本機資料庫與離線儲存字典 (Storage & Index Glossary)

*   **IndexedDB**: HTML5 本機網頁資料庫。容量無 5MB 限制（預設可使用磁碟空間的 50% 以上），支援索引查詢，用於儲存 `Question`、`Law`、`AI Answers` 及大量 `Student Notes`。
*   **Vector Embeddings (ONNX Runtime Web)**: 於瀏覽器端執行輕量級 Embedding 模型（如 `xenova/all-MiniLM-L6-v2`），將法條與筆記轉為向量，直接在前端進行餘弦相似度 (Cosine Similarity) 檢索，實現 100% 離線本機 RAG。
*   **BM25 (Best Matching 25)**: 網頁端純 JavaScript 實現的傳統文本檢索演算法，與向量檢索進行混合檢索 (Hybrid Search)，提升中文法條關鍵字匹配率。
