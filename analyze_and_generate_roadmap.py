import json
import os
import sys

# Ensure UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

# Define taxonomy and keywords for classification (synchronized with categorize_questions.py)
TAXONOMY = {
    "食品微生物學": {
        "Topic 2: 食品病原菌與食物中毒": [
            "食物中毒", "致病菌", "病原菌", "李斯特菌", "Listeria", "沙門氏菌", "Salmonella", "金黃色葡萄球菌", "Staphylococcus", 
            "肉肉毒", "肉毒桿菌", "Clostridium botulinum", "腸炎弧菌", "Vibrio parahaemolyticus", "仙人掌桿菌", "Bacillus cereus", 
            "大腸桿菌O157", "O157", "Campylobacter", "曲狀桿菌", "志賀氏菌", "Shigella", "耶爾辛氏菌", "Yersinia", "毒素"
        ],
        "Topic 5: 微生物生長因子與控制": [
            "水分活性", "Aw", "pH", "生長溫度", "D值", "z值", "F值", "殺菌", "商業無菌", "HPP", "高壓加工", "輻射", "照射", 
            "防腐劑", "抑菌", "柵欄技術", "Hurdle", "芽孢", "Spore"
        ],
        "Topic 1: 食品指標微生物": [
            "指標", "生菌數", "大腸桿菌", "腸桿菌", "Coliform", "E. coli", "Enterobacteriaceae", "菌落數", "標準", "限量"
        ],
        "Topic 3: 黴菌、真菌與黴菌毒素": [
            "黴菌", "真菌", "黴菌毒素", "Mycotoxin", "黃麴毒素", "Aflatoxin", "赭麴毒素", "Ochratoxin", "棒麴毒素", "展青黴素", 
            "Patulin", "橘黴素", "Citrinin", "鐮刀菌毒素", "Penicillium", "Aspergillus", "Fusarium", "酵母菌", "Yeast"
        ],
        "Topic 6: 快速檢測與新型技術": [
            "快速檢測", "PCR", "聚合酶", "ELISA", "免疫", "ATP", "冷光", "基因定序", "NGS", "生化鑑定", "快速試紙", "Monoclonal"
        ],
        "Topic 4: 食品發酵與有益微生物": [
            "發酵", "乳酸菌", "Lactic acid bacteria", "酵母", "Saccharomyces", "納豆菌", "Bacillus natto", "醋酸菌", "Acetobacter", 
            "益生菌", "Probiotics", "克弗爾", "kefir", "麴菌", "Aspergillus oryzae", "單細胞蛋白", "發酵機制"
        ]
    },
    "食品安全與衛生法規": {
        "Topic 1: 食品安全衛生管理法與相關法規": [
            "食安法", "食品安全衛生管理法", "法規", "罰則", "處罰", "標示", "營養標示", "殘留標準", "添加物規格", 
            "追溯", "追蹤", "登錄", "非登不可", "食品安全委員會", "查驗"
        ],
        "Topic 2: 食品良好衛生規範準則與危害分析重要管制點": [
            "HACCP", "GHP", "良好衛生規範", "重要管制點", "管制界限", "危害分析", "CCP", "監控", "矯正措施", "驗效", "確認", "核心原則"
        ],
        "Topic 5: 攙偽假冒與食品摻假事件": [
            "攙偽", "假冒", "摻假", "塑化劑", "地溝油", "餿水油", "蘇丹紅", "Sudan", "重金屬", "鉛", "鎘", "汞", "砷", 
            "三聚氰胺", "Melamine", "黃麴毒素污染", "微塑膠", "戴奧辛", "Dioxin", "多氯聯苯", "PCB"
        ],
        "Topic 4: 食品添加物與安全評估": [
            "食品添加物", "添加物", "防腐劑", "漂白劑", "抗氧化劑", "著色劑", "色素", "香料", "煤焦油", "ADI", "每日安全攝食量", 
            "LD50", "半致死量", "NOAEL", "無可觀察危害效應劑量", "毒性評估", "安全性評估"
        ],
        "Topic 3: 食物中毒與天然毒素": [
            "食物中毒", "天然毒素", "河豚毒", "蕈菇", "貝類毒素", "麻痺性", "腹瀉性", "組織胺", "Histamine", "發芽馬鈴薯", "茄鹼", "Solanine", 
            "氰酸", "Cyanide", "黃樟素", "Safrole", "棉酚", "Gossypol"
        ],
        "Topic 6: 風險評估與食品安全管理": [
            "風險評估", "Risk Assessment", "危害辨識", "危害特徵", "暴露評估", "風險特徵", "風險溝通", "風險管理", 
            "邊境", "輸入食品", "食品防禦", "Food Defense", "溯源"
        ]
    },
    "食品化學": {
        "Topic 3: 脂質/脂肪": [
            "脂質", "脂肪", "脂肪酸", "甘油三酯", "飽和", "不飽和", "酸敗", "Rancidity", "脂質氧化", "自動氧化", 
            "過氧化物", "POV", "TBA", "過氧化值", "抗氧化劑", "反式脂肪", "發煙點", "碘價", "皂化價"
        ],
        "Topic 2: 醣類/碳水化合物": [
            "醣", "碳水化合物", "單醣", "雙醣", "澱粉", "直鏈澱粉", "支鏈澱粉", "糊化", "老化", "回凝", "Retrogradation", 
            "梅納反應", "Maillard", "焦糖化", "褐變", "非酵素性褐變", "果膠", "纖維素", "膳食纖維", "親水膠體"
        ],
        "Topic 4: 蛋白質與酵素": [
            "蛋白質", "胺基酸", "變性", "Denaturation", "等電點", "pI", "膠體", "凝膠", "酵素", "酶", "酵素性褐變", 
            "多酚氧化酶", "PPO", "梅納", "功能性質", "乳化性", "起泡性"
        ],
        "Topic 5: 色素與風味物質": [
            "色素", "葉綠素", "類胡蘿蔔素", "花青素", "葉黃素", "肌紅蛋白", "血紅素", "風味", "香氣", "呈味", "酸味", 
            "甜味", "苦味", "辣味", "Umami", "鮮味"
        ],
        "Topic 1: 水分與水分活性": [
            "水分", "水分活性", "Aw", "自由水", "結合水", "單分子層水分", "吸濕等溫線", "BET", "水分吸附", "遲滯現象", "Hysteresis"
        ],
        "Topic 6: 食品添加物與維生素化學": [
            "維生素", "Vitamin", "維他命", "礦物質", "降解", "流失", "防腐劑化學", "乳化劑化學", "增稠劑", "化學結構"
        ]
    },
    "食品分析與檢驗": {
        "Topic 3: 層析技術": [
            "層析", "Chromatography", "HPLC", "高效液相層析", "GC", "氣相層析", "LC-MS", "GC-MS", "質譜", "串聯質譜", "管柱", 
            "移動相", "固定相", "波長", "偵測器", "FID", "ECD", "DAD", "UV detector"
        ],
        "Topic 5: 實驗室品質與方法驗證": [
            "方法驗證", "LOD", "偵測極限", "LOQ", "定量極限", "精密度", "Precision", "準確度", "Accuracy", "特異性", "Specificity", 
            "線性", "回收率", "實驗室品質", "ISO 17025", "認證", "空白樣品"
        ],
        "Topic 2: 一般成分分析": [
            "一般成分", "粗蛋白", "凱氏定氮", "Kjeldahl", "粗脂肪", "Soxhlet", "索氏萃取", "水分測定", "灰分", "粗纖維", "膳食纖維測定"
        ],
        "Topic 4: 光譜與質譜技術": [
            "光譜", "UV-Vis", "紫外", "可見光", "原子吸收光譜", "AAS", "ICP-MS", "感應耦合電漿", "螢光光譜", "紅外線光譜", "FTIR", "質譜儀", "MS"
        ],
        "Topic 1: 取樣與樣品前處理": [
            "取樣", "採樣", "樣品前處理", "前處理", "萃取", "SPE", "固相萃取", "QuEChERS", "灰化", "濕式消化", "乾燥法", "衍生化"
        ],
        "Topic 6: 免疫與分子檢驗技術": [
            "ELISA", "免疫分析", "抗體", "抗原", "PCR", "聚合酶連鎖反應", "引物", "Primer", "快速檢驗", "試紙", "膠體金", "生物晶片"
        ]
    },
    "食品加工學": {
        "Topic 1: 熱處理與加工": [
            "熱處理", "殺菌", "滅菌", "巴氏殺菌", "商業無菌", "罐頭", "殺菌值", "F0", "熱傳導", "熱對流", "無菌包裝", "蒸發", "濃縮"
        ],
        "Topic 6: 各類食品加工製程": [
            "肉製品", "香腸", "貢丸", "火腿", "乳製品", "煉乳", "起司", "烘焙", "麵包", "麵條", "穀物加工", "碾米", "油脂加工", "精煉", "提煉", "精製"
        ],
        "Topic 3: 乾燥與脫水加工": [
            "乾燥", "脫水", "噴霧乾燥", "Spray drying", "滾筒乾燥", "熱風乾燥", "流體化床", "水分活性控制", "乾燥曲線", "恆率乾燥", "減率乾燥"
        ],
        "Topic 2: 低溫保藏與加工": [
            "低溫", "冷凍", "冷藏", "凍結", "凍結速度", "重結晶", "凍結乾燥", "Freeze drying", "解凍", "T.T.T.", "玻璃轉移"
        ],
        "Topic 5: 新興加工技術": [
            "新興加工", "HPP", "超高壓", "PEF", "脈衝電場", "超音波", "輻射照射", "照法", "微波", "紅外線加熱", "擠壓加工", "Extrusion", "氣調包裝", "MAP"
        ],
        "Topic 4: 發酵與醃漬加工": [
            "發酵加工", "醃漬", "醬油加工", "酒類加工", "釀造", "製麴", "醋加工", "醃牛肉", "硝酸鹽醃漬", "減鹽", "水分活度降低"
        ]
    },
    "生物統計學": {
        "Topic 2: 假設檢定": [
            "假設檢定", "虛無假設", "對立假設", "H0", "H1", "單尾", "雙尾", "一型錯誤", "二型錯誤", "Type I", "Type II", 
            "檢定力", "Power", "t檢定", "Z檢定", "卡方檢定", "Chi-square", "p值", "顯著性"
        ],
        "Topic 3: 變異數分析": [
            "變異數分析", "ANOVA", "單因子", "雙因子", "F檢定", "事後比較", "多重比較", "LSD", "Tukey", "DMRT", "交互作用", "Interaction"
        ],
        "Topic 6: 試驗設計與取樣方法": [
            "試驗設計", "實驗設計", "完全隨機", "CRD", "隨機區組", "RCBD", "拉丁方", "複因子", "樣本數估算", "取樣法", "抽樣"
        ],
        "Topic 4: 相關與迴歸分析": [
            "相關分析", "皮爾森", "Pearson", "相關係數", "迴歸", "Regression", "最小平方法", "決定係數", "R-square", "R2", "自變數", "應變數", "殘差"
        ],
        "Topic 1: 敘述統計與機率分佈": [
            "敘述統計", "平均值", "中位數", "眾數", "標準差", "變異數", "標準誤", "常態分佈", "二項分佈", "卜瓦松分佈", "機率", "顯著水準"
        ],
        "Topic 5: 無母數統計檢定": [
            "無母數", "Non-parametric", "曼-惠特尼", "Mann-Whitney", "Wilcoxon", "威爾科克森", "Kruskal-Wallis", "庫斯卡", "符號檢定", "秩檢定"
        ]
    }
}

# Official MOEX Syllabus Reference Items for Contextual Enrichment
SYLLABUS_INFO = {
    "食品微生物學": {
        "Topic 1: 食品指標微生物": "指標微生物之定義、檢測原理及食品安全限量標準評估（如生菌數、大腸桿菌群等）。",
        "Topic 2: 食品病原菌與食物中毒": "各類食品致病菌之生化特性、致病機制、毒素形成及防治措施（如李斯特菌、沙門氏菌等）。",
        "Topic 3: 黴菌、真菌與黴菌毒素": "真菌危害、黴菌產毒條件與黃麴毒素、赭麴毒素等毒素之化學安定性與限制標準。",
        "Topic 4: 食品發酵與有益微生物": "發酵菌種、乳酸發酵原理及益生菌對人體腸道與保存期之功能作用。",
        "Topic 5: 微生物生長因子與控制": "控制微生物生長之物理/化學因子（Aw、pH、溫度、D/z/F值）及商業殺菌學理基礎。",
        "Topic 6: 快速檢測與新型技術": "快速篩檢技術之免疫分析（ELISA）與分子生物學技術（PCR、基因晶片、定序技術）。"
    },
    "食品安全與衛生法規": {
        "Topic 1: 食品安全衛生管理法與相關法規": "食安法主體架構、標示規範、追溯登錄制與行政處罰與刑事罰則實務。",
        "Topic 2: 食品良好衛生規範準則與危害分析重要管制點": "GHP 八大管理面向、HACCP 七大核心原則與管制界限之訂定與驗效流程。",
        "Topic 3: 食物中毒與天然毒素": "動植物天然毒素（如茄鹼、河豚毒、組織胺）的來源、毒理與預防。",
        "Topic 4: 食品添加物與安全評估": "添加物分類管制原則、每日安全攝取量（ADI）評估學理與毒理測試基準。",
        "Topic 5: 攙偽假冒與食品摻假事件": "重大摻假事件分析（塑化劑、蘇丹紅）、重金屬及戴奧辛等環境毒素管制。",
        "Topic 6: 風險評估與食品安全管理": "風險評估四部曲（危害辨識、暴露評估等）與邊境輸入食品檢驗規範。"
    },
    "食品化學": {
        "Topic 1: 水分與水分活性": "自由水與結合水、吸濕等溫線（BET方程式）與食品安定性之相關性。",
        "Topic 2: 醣類/碳水化合物": "醣類之化學結構、澱粉糊化與老化機制、非酵素性褐變（梅納反應與焦糖化）。",
        "Topic 3: 脂質/脂肪": "脂肪酸降解、自動氧化機制、過氧化值（POV）測定學理與防敗措施。",
        "Topic 4: 蛋白質與酵素": "蛋白質變性學理、等電點沉澱、酵素促褐變機制與多酚氧化酶（PPO）活性控制。",
        "Topic 5: 色素與風味物質": "天然色素（葉綠素、花青素等）結構安定性與食品香氣/呈味化學特性。",
        "Topic 6: 食品添加物與維生素化學": "水溶性/脂溶性維生素之熱安定性、降解產物與功能性添加物之化學作用。"
    },
    "食品分析與檢驗": {
        "Topic 1: 取樣與樣品前處理": "代表性取樣法、固相萃取（SPE）與 QuEChERS 快速前處理法之應用。",
        "Topic 2: 一般成分分析": "水分、灰分、粗蛋白（凱氏定氮法步驟與換算因子）、粗脂肪（索氏萃取）測定學理。",
        "Topic 3: 層析技術": "HPLC與GC分離原理、移動相與固定相選擇、檢測器特性與質譜串聯（MS/MS）定性定量。",
        "Topic 4: 光譜與質譜技術": "UV-Vis光譜原理、原子吸收光譜（AAS）與感應耦合電漿質譜（ICP-MS）測定重金屬學理。",
        "Topic 5: 實驗室品質與方法驗證": "LOD/LOQ定義、精密度/準確度計算、ISO 17025實驗室品質管理規範。",
        "Topic 6: 免疫與分子檢驗技術": "ELISA抗原抗體結合反應、PCR定性/定量增幅步驟與膠體金快速試紙分析學理。"
    },
    "食品加工學": {
        "Topic 1: 熱處理與加工": "巴氏殺菌與商業無菌學理、罐頭加工製程、殺菌值（F0值）計算與罐頭熱穿透測定。",
        "Topic 2: 低溫保藏與加工": "冷藏/冷凍保藏原理、凍結速度與冰晶生成、凍結乾燥與玻璃轉移溫度之應用。",
        "Topic 3: 乾燥與脫水加工": "水分遷移學理、乾燥曲線（恆率與減率乾燥階段）、噴霧乾燥與熱風乾燥設備與應用。",
        "Topic 4: 發酵與醃漬加工": "發酵菌種特性、醬油與釀造酒製程、醃漬減鹽與抑菌化學變化原理。",
        "Topic 5: 新興加工技術": "超高壓（HPP）、脈衝電場（PEF）、氣調包裝（MAP）等非熱處理加工學理與效果。",
        "Topic 6: 各類食品加工製程": "肉類製品（香腸乳化與亞硝酸鹽作用）、乳製品與穀物/油脂精煉製程特點。"
    },
    "生物統計學": {
        "Topic 1: 敘述統計與機率分佈": "平均值/標準差計算、常態分佈/二項分佈特性與顯著水準之統計意涵。",
        "Topic 2: 假設檢定": "虛無假設與對立假設、第一型與第二型錯誤、t檢定/卡方檢定適用條件與P值判讀。",
        "Topic 3: 變異數分析": "單因子/雙因子ANOVA變異來源拆解、F檢定學理與事後多重比較（Tukey/LSD）應用。",
        "Topic 4: 相關與迴歸分析": "相關係數計算、一元一次線性迴歸方程式、決定係數（R-squared）統計意義。",
        "Topic 5: 無母數統計檢定": "資料不符常態分佈時之替代檢定法（如 Mann-Whitney 秩和檢定、Wilcoxon 符號秩檢定）。",
        "Topic 6: 試驗設計與取樣方法": "完全隨機設計（CRD）、隨機區組設計（RCBD）、拉丁方設計之變異數拆解與抽樣估算。"
    }
}

def map_subject_name(raw_subject):
    s = raw_subject.replace("概要", "").strip()
    if "食品微生物學" in s:
        return "食品微生物學"
    elif "食品安全與衛生法規" in s:
        return "食品安全與衛生法規"
    elif "食品化學" in s:
        return "食品化學"
    elif "食品分析與檢驗" in s:
        return "食品分析與檢驗"
    elif "食品加工學" in s or "食品化學及加工學" in s or "食品檢驗分析與化學" in s:
        return "食品加工學"
    elif "生物統計學" in s:
        return "生物統計學"
    return None

def classify_question(subject_group, text):
    if subject_group not in TAXONOMY:
        return "其他綜合性考題"
        
    best_topic = "其他綜合性考題"
    max_score = 0
    
    for topic, keywords in TAXONOMY[subject_group].items():
        score = 0
        for kw in keywords:
            count = text.lower().count(kw.lower())
            score += count
        if score > max_score:
            max_score = score
            best_topic = topic
            
    if max_score == 0:
        best_topic = "其他綜合性考題"
        
    return best_topic

def main():
    json_path = "all_questions.json"
    if not os.path.exists(json_path):
        # Check alternative paths
        json_path = "food-hygiene-exam/all_questions.json"
        if not os.path.exists(json_path):
            print("Error: all_questions.json not found!")
            return
        
    with open(json_path, "r", encoding="utf-8") as f:
        questions = json.load(f)
        
    # Group questions by Standard Subject and Classified Topic
    grouped_data = {}
    for subj in TAXONOMY.keys():
        grouped_data[subj] = {}
        for topic in TAXONOMY[subj].keys():
            grouped_data[subj][topic] = []
        grouped_data[subj]["其他綜合性考題"] = []
        
    for q in questions:
        subj_group = map_subject_name(q["subject"])
        if not subj_group:
            continue
        topic = classify_question(subj_group, q["text"])
        grouped_data[subj_group][topic].append(q)
        
    # Generate Prioritized Roadmap Markdown
    roadmap_path = "study_roadmap_prioritized.md"
    
    # Calculate global frequency rankings for summary stats
    all_topic_counts = []
    for subj, topics in grouped_data.items():
        for topic, q_list in topics.items():
            if "其他" not in topic:
                all_topic_counts.append({
                    "subject": subj,
                    "topic": topic,
                    "count": len(q_list)
                })
    all_topic_counts = sorted(all_topic_counts, key=lambda x: x["count"], reverse=True)
    
    md_lines = [
        "# 🎯 歷屆國考主題優先級學習地圖與 AI 深度研究指南",
        "",
        "本文件根據 **2012 - 2026 年歷屆考題之主題出題頻率**，動態排序並規劃學習順序。出題次數最高的學門主題代表國考最重要的核心考點，建議考生依此地圖，結合 AI 進行 **「宏觀主題研究」** 與 **「微觀考題精析」**。",
        "",
        "---",
        "",
        "## 📊 全科目高頻考點 TOP 10 優先級排行榜",
        "以下為全科目的主題依據**歷年出題累計次數**的最高前 10 名，是考生奪取基本分數與決定錄取的關鍵戰場：",
        "",
        "| 排名 | 考試科目 | 核心主題項目 | 累計出題數 | 優先學習建議 |",
    ]
    
    for idx, item in enumerate(all_topic_counts[:10], 1):
        md_lines.append(f"| **No.{idx}** | {item['subject']} | {item['topic']} | {item['count']} 題 | 🏆 必備核心，建議優先精讀並執行 AI 深度合成研究 |")
        
    md_lines.append("")
    md_lines.append("---")
    md_lines.append("")
    md_lines.append("## 🗺️ 各科目主題優先級地圖與 AI 深度研究指引")
    md_lines.append("")
    md_lines.append("這部分將各科目項下的學習主題依照**出題頻率高低**進行遞減排序。考生可直接點選各主題下的「AI 深度主題研究提示詞」，交由大模型為該主題進行宏觀知識梳理。")
    md_lines.append("")
    
    for subj, topics in grouped_data.items():
        md_lines.append(f"### 📚 考科：{subj}")
        md_lines.append("")
        
        # Sort topics under this subject by question count descending
        sorted_topics = []
        for t, q_list in topics.items():
            sorted_topics.append((t, q_list))
        # Keep '其他綜合性考題' at the very end
        sorted_topics = sorted(sorted_topics, key=lambda x: (-999 if "其他" in x[0] else len(x[1])), reverse=True)
        
        total_subj_questions = sum(len(q_list) for q_list in topics.values())
        
        for topic, q_list in sorted_topics:
            freq_percent = (len(q_list) / total_subj_questions * 100) if total_subj_questions > 0 else 0
            
            # Icon styling depending on priority
            priority_icon = "🔴 [高頻核心]" if freq_percent >= 20 else ("🟡 [中頻重點]" if freq_percent >= 10 else "🟢 [低頻常識]")
            if "其他" in topic:
                priority_icon = "⚪ [綜合分流]"
                
            md_lines.append(f"#### {priority_icon} {topic} (歷屆出題：{len(q_list)} 題，佔科目比重：{freq_percent:.1f}%)")
            
            # Map syllabus details
            syllabus_detail = SYLLABUS_INFO.get(subj, {}).get(topic, "官方命題大綱核心知識點與混合題型解析。")
            md_lines.append(f"* **官方大綱範圍**：{syllabus_detail}")
            
            if q_list:
                years_examined = sorted(list(set(q["year"] for q in q_list)), key=lambda x: int(x.replace("年","").strip()) if x.replace("年","").strip().isdigit() else 0)
                md_lines.append(f"* **歷年出題年份**：{', '.join(years_examined)}")
            
            md_lines.append("")
            
            # Add AI macro synthesis prompt
            macro_prompt = f"""請幫我針對「{subj}」的「{topic}」這個國考大綱學習主題，進行巨觀的主題深度研究與知識合成。
請提供：
1. 該主題的命題趨勢分析與高頻核心關鍵詞。
2. 重點知識架構梳理（如重要公式、化學反應機制、法規體系或生化機制）。
3. 經典題型破解策略與擬答寫作框架。
4. 常考的考點易錯陷阱與混淆概念對照表。
【官方大綱範圍】
{syllabus_detail}"""
            
            # Render macro study section
            md_lines.append("##### 🤖 步驟 1：本主題 AI 巨觀深度合成研究")
            md_lines.append("請複製以下提示詞發送給大模型，以產出此主題的專屬複習卡：")
            md_lines.append("```text")
            md_lines.append(macro_prompt.strip())
            md_lines.append("```")
            md_lines.append("")
            
            md_lines.append("##### 📝 步驟 2：本主題歷屆考題列表（點選考題以進行專一性微觀學習）")
            if not q_list:
                md_lines.append("*目前此主題尚無對應考題。*")
            else:
                for idx, q in enumerate(q_list, 1):
                    # Shorten question text for preview
                    preview_text = q["text"].replace("\n", " ").strip()
                    if len(preview_text) > 40:
                        preview_text = preview_text[:40] + "..."
                    
                    md_lines.append(f"<details>")
                    md_lines.append(f"<summary><b>考題 {idx}</b> ({q['year']} / {q['level']} / {q['number']}) - {preview_text}</summary>")
                    md_lines.append("")
                    md_lines.append("```text")
                    md_lines.append(q["text"])
                    md_lines.append("```")
                    md_lines.append("")
                    
                    # Micro-level solving prompt
                    micro_prompt = f"""你是一位「{subj}」國家考試的改卷專家。請為我解答這道題目，並提供引用來源和答案。
【考題資訊】
年度：{q['year']} / 等級：{q['level']} / 題號：{q['number']}
【考題內容】
{q['text']}"""
                    md_lines.append("###### 💡 針對本題進行 AI 專一性深度學習提示詞：")
                    md_lines.append("```text")
                    md_lines.append(micro_prompt.strip())
                    md_lines.append("```")
                    md_lines.append("</details>")
                    md_lines.append("")
                    
            md_lines.append("---")
            md_lines.append("")
            
    with open(roadmap_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
        
    print(f"Successfully generated prioritized study roadmap: {roadmap_path}")

if __name__ == "__main__":
    main()
