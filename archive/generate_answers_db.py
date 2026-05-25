import json

def main():
    # Define a dictionary of key questions and their comprehensive AI answers
    answers = {
        # 1. 納豆菌發酵 (114年高考食品微生物學第4題)
        "一、請以納豆製作為例，說明納豆菌（Bacillus natto）的發酵作用機制及其對風味、質地與保存性的貢獻。": {
            "title": "納豆菌發酵機制與食品特質貢獻",
            "key_terms": ["納豆菌 (Bacillus subtilis var. natto)", "聚麩胺酸 (Poly-gamma-glutamic acid, γ-PGA)", "納豆激酶 (Nattokinase)", "吡啶二羧酸 (Dipicolinic acid)"],
            "model_answer": (
                "### 1. 納豆菌發酵作用機制\n"
                "* **原料準備與接種**：大豆經蒸煮後，接種納豆芽孢桿菌（*Bacillus subtilis* var. *natto*），在約 40°C 下進行發酵 12-20 小時。\n"
                "* **大分子分解**：納豆菌分泌強烈的蛋白酶（Proteases）與澱粉酶（Amylases），將大豆中的蛋白質分解為多肽、胺基酸，及糖類分解為單糖。\n"
                "* **黏性物質合成**：納豆菌利用大豆中的麩胺酸（Glutamic acid）合成**聚麩胺酸（γ-PGA）**，並與果聚糖（Fructan）結合形成拉絲狀的黏稠物質。\n\n"
                "### 2. 對食品特質的貢獻\n"
                "* **風味（Flavor）**：蛋白質水解產生大量麩胺酸，賦予納豆強烈的鮮味（Umami）。此外，發酵產生微量揮發性有機酸、吡嗪類化合物（Pyrazines）及氨氣，形成納豆特有的強烈發酵氣味。\n"
                "* **質地（Texture）**：γ-PGA 具有極強的吸水與保水力，賦予納豆獨特的「拉絲」質地與滑黏口感。\n"
                "* **保存性（Preservation）**：\n"
                "  1. **優勢菌群抑制**：發酵過程中納豆菌迅速增殖成為優勢菌，抑制其他雜菌生長。\n"
                "  2. **抗菌物質產生**：納豆菌能產生**吡啶二羧酸（Dipicolinic acid）**及枯草桿菌素（Subtilin）等天然抑菌成分，能有效抑制金黃色葡萄球菌及李斯特菌等病原菌，延長保存期限。\n"
                "  3. **水分活性降低**：黏性多醣體結合水分，降低了游離水分活性。"
            )
        },
        # 2. HPP 高壓加工原理 (114年高考食品微生物學第2題)
        "二、請說明高壓加工技術（High Pressure Processing, HPP）原理與其適用於那些食品。": {
            "title": "高壓加工技術 (HPP) 原理與應用",
            "key_terms": ["帕斯卡原理 (Pascal's Principle)", "準靜態原理 (Le Chatelier's Principle)", "非熱加工 (Non-thermal processing)", "共價鍵與非共價鍵"],
            "model_answer": (
                "### 1. 高壓加工技術 (HPP) 原理\n"
                "高壓加工技術（又稱超高壓加工 UHP）是將食品密封於彈性包裝中，置於壓力容器中，以水為傳壓介質，施加 100 至 600 MPa 以上的極高壓力。其核心物理化學原理包括：\n"
                "* **帕斯卡原理（Pascal's Principle）**：壓力傳遞是瞬時且均勻的，不論食品的形狀或大小，各部位受壓完全一致，因此無溫差不均問題。\n"
                "* **勒沙特列原理（Le Chatelier's Principle）**：施壓會使系統體積縮小，促進體積減小的化學反應或相轉變。\n"
                "* **分子鍵選擇性破壞**：高壓僅破壞非共價鍵（氫鍵、疏水鍵、離子鍵），**不破壞共價鍵**。因此，小分子的營養素（如維生素、風味物質）保存完好，但大分子物質（如微生物蛋白質、酶）的空間結構被破壞，導致微生物失活或酵素變性，達到殺菌與鈍化酶的效果。\n\n"
                "### 2. 適用之食品種類\n"
                "HPP 屬於非熱加工，特別適用於熱敏感性高、水分含量高的包裝食品：\n"
                "1. **果汁與飲料**：如冷壓生鮮果汁、椰子水。能保留新鮮果汁的香氣、色澤與維生素 C，並延長貨架壽命。\n"
                "2. **肉製品與海鮮**：\n"
                "   * 熟肉製品（如火腿、培根）：可殺滅李斯特菌等致病菌。\n"
                "   * 生鮮甲殼類（如龍蝦、生蠔）：高壓可使蚌殼肌腱變性，達到自動去殼效果，並殺滅海洋弧菌。\n"
                "3. **醬料與蔬果製品**：如酪梨醬（Guacamole）、莎莎醬、果醬。能防止褐變，維持鮮綠色澤與新鮮風味。\n"
                "4. **濕式點心與即食餐（MRE）**：延長無添加防腐劑食品的常溫或冷藏壽命。"
            )
        },
        # 3. HACCP 七大原則 (108年高考食品安全與衛生法規第2題)
        "二、試說明危害分析重要管制點（HACCP）系統之七大步驟（或稱七大原則）。": {
            "title": "HACCP 危害分析重要管制點七大原則",
            "key_terms": ["危害分析 (Hazard Analysis)", "重要管制點 (CCP)", "管制界限 (Critical Limit)", "監控程序 (Monitoring)", "矯正措施 (Corrective Action)"],
            "model_answer": (
                "危害分析重要管制點（HACCP）系統是國際公認預防性的食品安全自主管理系統，其核心包含以下七大原則：\n\n"
                "1. **原則一：進行危害分析（Conduct a Hazard Analysis）**\n"
                "   * 識別並評估加工製程中所有潛在的物理性、化學性及生物性危害，並制定對應的預防管制措施。\n"
                "2. **原則二：確定重要管制點（Determine Critical Control Points, CCPs）**\n"
                "   * 利用判定樹（Decision Tree）分析製程步驟，找出能被有效控制、預防、消除或降低食品安全危害至可接受水準的關鍵步驟。\n"
                "3. **原則三：建立管制界限（Establish Critical Limits）**\n"
                "   * 為每個 CCP 訂定具體、可測量的標準值（如溫度、時間、pH值、水分活性），以區分製程是安全還是失控。\n"
                "4. **原則四：建立監控程序（Establish Monitoring Procedures）**\n"
                "   * 訂定有計畫的觀測或量測程序（包括監控對象、方法、頻率及監控人員），以確保 CCP 持續在管制界限內運作。\n"
                "5. **原則五：建立矯正措施（Establish Corrective Actions）**\n"
                "   * 當監控顯示 CCP 偏離管制界限時，應執行預先擬定的矯正步驟，包括處置受影響的產品、排除偏離原因並恢復製程管制。\n"
                "6. **原則六：建立驗效與確認程序（Establish Verification Procedures）**\n"
                "   * 建立確認程序（如儀器校正、微生物檢驗、紀錄審查）以證明 HACCP 計畫是否有效運作且符合安全目標。\n"
                "7. **原則七：建立紀錄保存與文件化系統（Establish Record-Keeping Procedures）**\n"
                "   * 妥善保存危害分析、CCP 監控、矯正措施、教育訓練等所有相關文件與執行紀錄，作為符合法規與自我審查之憑證。"
            )
        },
        # 4. 梅納反應 (112年高考食品化學第2題)
        "二、請詳細敘述非酵素性褐變中梅納反應（Maillard reaction）的反應歷程、產物，以及影響反應速率之因子。": {
            "title": "梅納反應反應歷程與影響因子",
            "key_terms": ["還原糖 (Reducing sugar)", "胺基化合物 (Amino compounds)", "阿馬多里重排 (Amadori rearrangement)", "類黑素 (Melanoidins)", "丙烯醯胺 (Acrylamide)"],
            "model_answer": (
                "### 1. 梅納反應之反應歷程\n"
                "梅納反應是還原糖與胺基化合物（蛋白質、胺基酸）在常溫或加熱時發生的複雜反應，可分為三個階段：\n"
                "* **初期（Early Stage）**：\n"
                "  1. 還原糖的羰基與蛋白質的游離胺基縮合，形成不穩定的席夫鹼（Schiff base）。\n"
                "  2. 席夫鹼經環化與**阿馬多里重排（Amadori Rearrangement，若為醛糖）**或黑恩斯重排（Heyns Rearrangement，若為酮糖），產生穩定的去氧糖胺（Deoxyosamine）。此階段無色，亦無風味產生。\n"
                "* **中期（Intermediate Stage）**：\n"
                "  去氧糖胺進行脫水、裂解，形成多種中間產物（如羥甲基糠醛 HMF、二羰基化合物）。此時伴隨 **斯特雷克降解（Strecker Degradation）**，胺基酸脫羧脫胺產生揮發性醛類與二氧化碳，是形成烤麵包香氣、咖啡香氣的核心步驟。\n"
                "* **末期（Final Stage）**：\n"
                "  中間產物進行縮合、聚合反應（Aldol Condensation），形成高分子量的紅褐色或深褐色色素——**類黑素（Melanoidins）**。\n\n"
                "### 2. 影響反應速率之因子\n"
                "1. **基質種類**：\n"
                "   * 糖類：五碳糖（核糖 > 木糖） > 六碳糖（半乳糖 > 葡萄糖 > 果糖） > 雙糖（麥芽糖 > 乳糖）。非還原糖（如蔗糖）必須先水解才可反應。\n"
                "   * 胺基酸：鹼性胺基酸（如離胺酸 Lysine，因具雙胺基）反應速率最快。\n"
                "2. **溫度**：溫度每升高 10°C，反應速率增加 3 至 5 倍。高溫下反應極為迅速。\n"
                "3. **水分活性（Aw）**：在 **Aw 0.6 至 0.8** 之間（中度水分活性）反應速率最大。太乾（分子無法擴散）或太濕（基質被稀釋且水分抑制脫水步驟）都會抑制反應。\n"
                "4. **pH 值**：偏鹼性（pH > 7）會促進胺基去質子化，呈親核性，使反應加快。偏酸性（pH < 6）會抑制反應。\n"
                "5. **金屬離子**：過渡金屬（如銅、鐵）能催化氧化步驟，加速反應。"
            )
        },
        # 5. 凱氏定氮法 (110年高考食品分析與檢驗第1題)
        "一、請說明凱氏定氮法（Kjeldahl method）測定食品粗蛋白質含量之原理、三個主要步驟及其化學反應方程式。": {
            "title": "凱氏定氮法定量粗蛋白之原理與步驟",
            "key_terms": ["粗蛋白質 (Crude Protein)", "硫酸銨 (Ammonium sulfate)", "硼酸吸收 (Boric acid absorption)", "指示劑 (Indicator)", "氮換算係數 (6.25)"],
            "model_answer": (
                "### 1. 測定原理\n"
                "凱氏定氮法是將有機樣品與濃硫酸共熱消化，使蛋白質中的有機氮轉化為無機硫酸銨。隨後加鹼蒸餾釋放出氨氣，以酸液吸收後進行滴定，求得總氮量。因食品中亦含有微量非蛋白質氮，故所得結果稱為**粗蛋白質（Crude Protein）**。一般食品蛋白質平均含氮量為 16%，故氮量乘以 **6.25**（氮換算係數）即為粗蛋白含量。\n\n"
                "### 2. 三大主要步驟與化學反應式\n\n"
                "#### 步驟一：消化（Digestion）\n"
                "* **操作**：樣品加入濃硫酸及催化劑（如硫酸銅/硫酸鉀），加熱沸騰。有機物被碳化氧化，氮轉為硫酸銨，溶液由黑變清澈藍綠色。\n"
                "* **反應式**：\n"
                "  $$\\text{Organic N} + \\text{H}_2\\text{SO}_4 \\xrightarrow{\\Delta, \\text{ Catalyst}} (\\text{NH}_4)_2\\text{SO}_4 + \\text{CO}_2 + \\text{H}_2\\text{O} + \\text{SO}_2$$\n\n"
                "#### 步驟二：蒸餾（Distillation）\n"
                "* **操作**：冷卻消化液並稀釋，加入過量氫氧化鈉（NaOH）使溶液呈強鹼性。加熱蒸餾，將釋放出的氨氣（NH3）導入硼酸吸收液（H3BO3）中。\n"
                "* **反應式**：\n"
                "  $$(\\text{NH}_4)_2\\text{SO}_4 + 2\\text{NaOH} \\rightarrow \\text{Na}_2\\text{SO}_4 + 2\\text{H}_2\\text{O} + 2\\text{NH}_3\\uparrow$$\n"
                "  $$\\text{NH}_3 + \\text{H}_3\\text{BO}_3 \\rightarrow \\text{NH}_4^+ + \\text{H}_2\\text{BO}_3^- \\quad (\\text{硼酸銨鹽，呈綠色})$$\n\n"
                "#### 步驟三：滴定（Titration）\n"
                "* **操作**：使用標準鹽酸（HCl）滴定吸收液中的硼酸根離子，至指示劑（如甲基紅-溴甲酚綠）由綠色變為暗紅色（終點）。根據消耗的鹽酸體積計算總氮量。\n"
                "* **反應式**：\n"
                "  $$\\text{H}_2\\text{BO}_3^- + \\text{HCl} \\rightarrow \\text{H}_3\\text{BO}_3 + \\text{Cl}^-$$"
            )
        }
    }
    
    # Save as answers_db.js
    with open("food-hygiene-exam/answers_db.js", "w", encoding="utf-8") as f:
        f.write("// Pre-generated model answers for core exam questions\n")
        f.write("window.ANSWERS_DB = ")
        json.dump(answers, f, ensure_ascii=False, indent=2)
        f.write(";\n")
        
    print("Successfully generated answers_db.js")

if __name__ == "__main__":
    main()
