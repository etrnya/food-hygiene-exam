import json
import os
import sys

# Ensure stdout uses UTF-8
sys.stdout.reconfigure(encoding='utf-8')

# Define taxonomy and keywords for classification
TAXONOMY = {
    "食品微生物學": {
        "Topic 1: 食品指標微生物": [
            "指標", "生菌數", "大腸桿菌", "腸桿菌", "Coliform", "E. coli", "Enterobacteriaceae", "菌落數", "標準", "限量"
        ],
        "Topic 2: 食品病原菌與食物中毒": [
            "食物中毒", "致病菌", "病原菌", "李斯特菌", "Listeria", "沙門氏菌", "Salmonella", "金黃色葡萄球菌", "Staphylococcus", 
            "肉肉毒", "肉毒桿菌", "Clostridium botulinum", "腸炎弧菌", "Vibrio parahaemolyticus", "仙人掌桿菌", "Bacillus cereus", 
            "大腸桿菌O157", "O157", "Campylobacter", "曲狀桿菌", "志賀氏菌", "Shigella", "耶爾辛氏菌", "Yersinia", "毒素"
        ],
        "Topic 3: 黴菌、真菌與黴菌毒素": [
            "黴菌", "真菌", "黴菌毒素", "Mycotoxin", "黃麴毒素", "Aflatoxin", "赭麴毒素", "Ochratoxin", "棒麴毒素", "展青黴素", 
            "Patulin", "橘黴素", "Citrinin", "鐮刀菌毒素", "Penicillium", "Aspergillus", "Fusarium", "酵母菌", "Yeast"
        ],
        "Topic 4: 食品發酵與有益微生物": [
            "發酵", "乳酸菌", "Lactic acid bacteria", "酵母", "Saccharomyces", "納豆菌", "Bacillus natto", "醋酸菌", "Acetobacter", 
            "益生菌", "Probiotics", "克弗爾", "kefir", "麴菌", "Aspergillus oryzae", "單細胞蛋白", "發酵機制"
        ],
        "Topic 5: 微生物生長因子與控制": [
            "水分活性", "Aw", "pH", "生長溫度", "D值", "z值", "F值", "殺菌", "商業無菌", "HPP", "高壓加工", "輻射", "照射", 
            "防腐劑", "抑菌", "柵欄技術", "Hurdle", "芽孢", "Spore"
        ],
        "Topic 6: 快速檢測與新型技術": [
            "快速檢測", "PCR", "聚合酶", "ELISA", "免疫", "ATP", "冷光", "基因定序", "NGS", "生化鑑定", "快速試紙", "Monoclonal"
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
        "Topic 3: 食物中毒與天然毒素": [
            "食物中毒", "天然毒素", "河豚毒", "蕈菇", "貝類毒素", "麻痺性", "腹瀉性", "組織胺", "Histamine", "發芽馬鈴薯", "茄鹼", "Solanine", 
            "氰酸", "Cyanide", "黃樟素", "Safrole", "棉酚", "Gossypol"
        ],
        "Topic 4: 食品添加物與安全評估": [
            "食品添加物", "添加物", "防腐劑", "漂白劑", "抗氧化劑", "著色劑", "色素", "香料", "煤焦油", "ADI", "每日安全攝食量", 
            "LD50", "半致死量", "NOAEL", "無可觀察危害效應劑量", "毒性評估", "安全性評估"
        ],
        "Topic 5: 攙偽假冒與食品摻假事件": [
            "攙偽", "假冒", "摻假", "塑化劑", "地溝油", "餿水油", "蘇丹紅", "Sudan", "重金屬", "鉛", "鎘", "汞", "砷", 
            "三聚氰胺", "Melamine", "黃麴毒素污染", "微塑膠", "戴奧辛", "Dioxin", "多氯聯苯", "PCB"
        ],
        "Topic 6: 風險評估與食品安全管理": [
            "風險評估", "Risk Assessment", "危害辨識", "危害特徵", "暴露評估", "風險特徵", "風險溝通", "風險管理", 
            "邊境", "輸入食品", "食品防禦", "Food Defense", "溯源"
        ]
    },
    "食品化學": {
        "Topic 1: 水分與水分活性": [
            "水分", "水分活性", "Aw", "自由水", "結合水", "單分子層水分", "吸濕等溫線", "BET", "水分吸附", "遲滯現象", "Hysteresis"
        ],
        "Topic 2: 醣類/碳水化合物": [
            "醣", "碳水化合物", "單醣", "雙醣", "澱粉", "直鏈澱粉", "支鏈澱粉", "糊化", "老化", "回凝", "Retrogradation", 
            "梅納反應", "Maillard", "焦糖化", "褐變", "非酵素性褐變", "果膠", "纖維素", "膳食纖維", "親水膠體"
        ],
        "Topic 3: 脂質/脂肪": [
            "脂質", "脂肪", "脂肪酸", "甘油三酯", "飽和", "不飽和", "酸敗", "Rancidity", "脂質氧化", "自動氧化", 
            "過氧化物", "POV", "TBA", "過氧化值", "抗氧化劑", "反式脂肪", "發煙點", "碘價", "皂化價"
        ],
        "Topic 4: 蛋白質與酵素": [
            "蛋白質", "胺基酸", "變性", "Denaturation", "等電點", "pI", "膠體", "凝膠", "酵素", "酶", "酵素性褐變", 
            "多酚氧化酶", "PPO", "梅納", "功能性質", "乳化性", "起泡性"
        ],
        "Topic 5: 色素與風味物質": [
            "色素", "葉綠素", "類胡蘿蔔素", "花青素", "葉黃素", "肌紅蛋白", "血紅素", "風味", "香氣", "呈味", "酸味", 
            "甜味", "苦味", "辣味", "Umami", "鮮味"
        ],
        "Topic 6: 食品添加物與維生素化學": [
            "維生素", "Vitamin", "維他命", "礦物質", "降解", "流失", "防腐劑化學", "乳化劑化學", "增稠劑", "化學結構"
        ]
    },
    "食品分析與檢驗": {
        "Topic 1: 取樣與樣品前處理": [
            "取樣", "採樣", "樣品前處理", "前處理", "萃取", "SPE", "固相萃取", "QuEChERS", "灰化", "濕式消化", "乾燥法", "衍生化"
        ],
        "Topic 2: 一般成分分析": [
            "一般成分", "粗蛋白", "凱氏定氮", "Kjeldahl", "粗脂肪", "Soxhlet", "索氏萃取", "水分測定", "灰分", "粗纖維", "膳食纖維測定"
        ],
        "Topic 3: 層析技術": [
            "層析", "Chromatography", "HPLC", "高效液相層析", "GC", "氣相層析", "LC-MS", "GC-MS", "質譜", "串聯質譜", "管柱", 
            "移動相", "固定相", "波長", "偵測器", "FID", "ECD", "DAD", "UV detector"
        ],
        "Topic 4: 光譜與質譜技術": [
            "光譜", "UV-Vis", "紫外", "可見光", "原子吸收光譜", "AAS", "ICP-MS", "感應耦合電漿", "螢光光譜", "紅外線光譜", "FTIR", "質譜儀", "MS"
        ],
        "Topic 5: 實驗室品質與方法驗證": [
            "方法驗證", "LOD", "偵測極限", "LOQ", "定量極限", "精密度", "Precision", "準確度", "Accuracy", "特異性", "Specificity", 
            "線性", "回收率", "實驗室品質", "ISO 17025", "認證", "空白樣品"
        ],
        "Topic 6: 免疫與分子檢驗技術": [
            "ELISA", "免疫分析", "抗體", "抗原", "PCR", "聚合酶連鎖反應", "引物", "Primer", "快速檢驗", "試紙", "膠體金", "生物晶片"
        ]
    },
    "食品加工學": {
        "Topic 1: 熱處理與加工": [
            "熱處理", "殺菌", "滅菌", "巴氏殺菌", "商業無菌", "罐頭", "殺菌值", "F0", "熱傳導", "熱對流", "無菌包裝", "蒸發", "濃縮"
        ],
        "Topic 2: 低溫保藏與加工": [
            "低溫", "冷凍", "冷藏", "凍結", "凍結速度", "重結晶", "凍結乾燥", "Freeze drying", "解凍", "T.T.T.", "玻璃轉移"
        ],
        "Topic 3: 乾燥與脫水加工": [
            "乾燥", "脫水", "噴霧乾燥", "Spray drying", "滾筒乾燥", "熱風乾燥", "流體化床", "水分活性控制", "乾燥曲線", "恆率乾燥", "減率乾燥"
        ],
        "Topic 4: 發酵與醃漬加工": [
            "發酵加工", "醃漬", "醬油加工", "酒類加工", "釀造", "製麴", "醋加工", "醃牛肉", "硝酸鹽醃漬", "減鹽", "水分活度降低"
        ],
        "Topic 5: 新興加工技術": [
            "新興加工", "HPP", "超高壓", "PEF", "脈衝電場", "超音波", "輻射照射", "照法", "微波", "紅外線加熱", "擠壓加工", "Extrusion", "氣調包裝", "MAP"
        ],
        "Topic 6: 各類食品加工製程": [
            "肉製品", "香腸", "貢丸", "火腿", "乳製品", "煉乳", "起司", "烘焙", "麵包", "麵條", "穀物加工", "碾米", "油脂加工", "精煉", "提煉", "精製"
        ]
    },
    "生物統計學": {
        "Topic 1: 敘述統計與機率分佈": [
            "敘述統計", "平均值", "中位數", "眾數", "標準差", "變異數", "標準誤", "常態分佈", "二項分佈", "卜瓦松分佈", "機率", "顯著水準"
        ],
        "Topic 2: 假設檢定": [
            "假設檢定", "虛無假設", "對立假設", "H0", "H1", "單尾", "雙尾", "一型錯誤", "二型錯誤", "Type I", "Type II", 
            "檢定力", "Power", "t檢定", "Z檢定", "卡方檢定", "Chi-square", "p值", "顯著性"
        ],
        "Topic 3: 變異數分析": [
            "變異數分析", "ANOVA", "單因子", "雙因子", "F檢定", "事後比較", "多重比較", "LSD", "Tukey", "DMRT", "交互作用", "Interaction"
        ],
        "Topic 4: 相關與迴歸分析": [
            "相關分析", "皮爾森", "Pearson", "相關係數", "迴歸", "Regression", "最小平方法", "決定係數", "R-square", "R2", "自變數", "應變數", "殘差"
        ],
        "Topic 5: 無母數統計檢定": [
            "無母數", "Non-parametric", "曼-惠特尼", "Mann-Whitney", "Wilcoxon", "威爾科克森", "Kruskal-Wallis", "庫斯卡", "符號檢定", "秩檢定"
        ],
        "Topic 6: 試驗設計與取樣方法": [
            "試驗設計", "實驗設計", "完全隨機", "CRD", "隨機區組", "RCBD", "拉丁方", "複因子", "樣本數估算", "取樣法", "抽樣"
        ]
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
    
    # Calculate keyword match score for each topic
    for topic, keywords in TAXONOMY[subject_group].items():
        score = 0
        for kw in keywords:
            # Case insensitive match, and handle basic Chinese variations
            count = text.lower().count(kw.lower())
            score += count
        if score > max_score:
            max_score = score
            best_topic = topic
            
    # Default to first topic or general if score is 0
    if max_score == 0:
        # Let's do some default logic or fallback
        best_topic = "其他綜合性考題"
        
    return best_topic

def main():
    json_path = "food-hygiene-exam/all_questions.json"
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found!")
        return
        
    with open(json_path, "r", encoding="utf-8") as f:
        questions = json.load(f)
        
    categorized = {}
    
    # Initialize dictionary
    for subj in TAXONOMY.keys():
        categorized[subj] = {}
        for topic in TAXONOMY[subj].keys():
            categorized[subj][topic] = []
        categorized[subj]["其他綜合性考題"] = []
        
    uncategorized_count = 0
    categorized_count = 0
    
    for q in questions:
        subj_group = map_subject_name(q["subject"])
        if not subj_group:
            uncategorized_count += 1
            continue
            
        topic = classify_question(subj_group, q["text"])
        categorized[subj_group][topic].append(q)
        categorized_count += 1
        
    print(f"Total parsed: {len(questions)}")
    print(f"Categorized: {categorized_count}")
    print(f"Excluded/Uncategorized (General subjects/other): {uncategorized_count}")
    
    # Output JSON
    out_json_path = "food-hygiene-exam/categorized_questions.json"
    with open(out_json_path, "w", encoding="utf-8") as f:
        json.dump(categorized, f, ensure_ascii=False, indent=2)
    print(f"Saved categorized questions to {out_json_path}")
    
    # Generate study guide Markdown
    md_lines = [
        "# 食品衛生檢驗 歷屆國考分科分類主題學習指南 (2012 - 2026)",
        "本指南將歷屆考題依照**命題大綱核心主題**進行歸納整理，方便考生針對特定主題進行深入學習與AI解題。",
        "",
        "[TOC]",
        ""
    ]
    
    for subj, topics in categorized.items():
        md_lines.append(f"## 📚 科目：{subj}")
        md_lines.append("")
        
        # Sort topics so "其他綜合性考題" is at the end
        sorted_topics = sorted(topics.keys(), key=lambda x: "ZZZ" if "其他" in x else x)
        
        for topic in sorted_topics:
            q_list = topics[topic]
            md_lines.append(f"### 🔍 {topic} (共 {len(q_list)} 題)")
            md_lines.append("")
            if not q_list:
                md_lines.append("*目前此主題尚無對應考題。*")
                md_lines.append("")
                continue
                
            # Group by year to show when it was examined
            years_examined = sorted(list(set(q["year"] for q in q_list)), key=lambda x: int(x.replace("年","").strip()))
            years_str = ", ".join(years_examined)
            md_lines.append(f"> **歷年考點年份**：{years_str}")
            md_lines.append("")
            
            for idx, q in enumerate(q_list, 1):
                # Clean up the question text (indent properly)
                q_text_indented = "\n".join("    " + line for line in q["text"].split("\n"))
                md_lines.append(f"#### 📝 考題 {idx} ({q['year']} / {q['level']} / {q['number']})")
                md_lines.append("```text")
                md_lines.append(q["text"])
                md_lines.append("```")
                md_lines.append("")
            md_lines.append("---")
            md_lines.append("")
            
    out_md_path = "food-hygiene-exam/study_guide_draft.md"
    with open(out_md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines))
    print(f"Saved study guide draft to {out_md_path}")

if __name__ == "__main__":
    main()
