# 跨論文綜述寫作素材與骨架：Agent 自我演化與盲測驗收閘門

> **給 `AI-Research` `blog-writer` 的強制要求（契約 3）**：
> 1. 產出的 `article.md` **第 1 行必須寫入精確字串**：
>    `<!-- SYNTHESIS-ARTICLE: no PDF figures; generated from concept-wiki synthesis -->`
> 2. 所有實驗數字、論文歸因、模型名稱與限定條件**必須 100% 來自同目錄 `wiki-sources.md`**，絕不可自行補造未出現的數據。
> 3. 請產出 **desktop + mobile 雙版 SVG 架構比較圖**（因無 PDF 原圖，依 `verify_article.py` 跨論文綜述規範處理視覺圖表，並附上完整來源文章超連結）。

---

## 1. 讀者痛點破題（為什麼需要這篇綜述？）

工程團隊開始讓 AI Agent 自己改 prompt、修 skill、補知識庫、甚至微調外殼（harness），卻很快踩到同一個坑：**「改完這個 bug，原本會對的題目卻退步了」**——或者優化器在訓練軌跡上把分數衝到極高，一上線卻表現崩盤。

我們近期深度拆解了 6 篇橫跨不同路線的論文與工程實戰——**Procedural Graphs**、**SkillOpt**、**EvoOntology**、**Context Language Models (CLM)**、**HARNESS²** 與 **Subagent Fold**——它們各自針對圖、技能檔、本體論、上下文策略與外殼做自我演化，表面方法截然不同，但剝開外衣後，全部指向同一條不可省略的工程鐵律：

> **文字空間的自我演化，成敗不在於「LLM 提議改得多聰明」，而在於「有沒有一道與優化器徹底隔離的盲測驗收閘門（Blind Acceptance Gate）」。**

---

## 2. 跨論文核心架構對比主軸（涵蓋 6 篇來源文章）

| 系統／文章 | 演化對象（文字資產） | 診斷與提案機制 | 驗收閘門設計 | 核心防呆紀律 |
|---|---|---|---|---|
| **Procedural Graphs** | 可編輯有向流程圖（推廣至任意文字資產） | 提案 + 被拒記錄回灌（propose-validate-reject） | 獨立驗證集量化，沒變差才採用 | 提防爬山法卡局、驗證集太小收雜訊、約束只寫在 prompt |
| **SkillOpt** | 凍結模型的文字技能檔（Skill） | 40 題大批次收軌跡 → 8 題 minibatch 平行診斷 → 遞減編輯預算 $L_t$ 限流 | 嚴格資料隔離：優化器只看 $D_{tr}$，候選須在盲測 $D_{sel}$ **嚴格大於**現狀（平手也丟） | 不讓同一方既當球員又當裁判；修失敗優先於強化成功 |
| **EvoOntology** | 三層領域本體論（Schema/Content/Tool） | 四步循環：diagnose → attribute → patch（一次只動一層）→ gate | 配對驗證（候選與父版本同條件比較） | **Gate-first**：四步裡閘門最不能省，先建閘門再細化診斷 |
| **CLM** | 控制 context 行為的文字指令（Skill） | 另一模型看成敗軌跡自動改寫文字（不動權重與 harness） | dev 集挑 skill、獨立測試集報成績 | dev 分數不能拿來報成績；誠實區分「有 skill vs 無 skill」 |
| **HARNESS²** | 任務外殼（Task Harness）與改殼外殼（Meta Harness） | 兩層遞迴：每題從乾淨外殼重來，跨任務只累積實證經驗；INV / DOM 分軌診斷 | 沒軌跡證據維持原外殼（KEEP_BASE）；多處同時改標 `confounded` | 絕不把假因果寫進團隊知識庫 |
| **Subagent Fold** | 多 subagent 折疊為單一 loop 的架構遷移 | 一次只改一件事 | 逐題看翻轉（flip）、每題多跑幾次，不只看總分 | 要不要折由 eval 分數決定，不由直覺決定 |

---

## 3. 建議章節骨架

1. **開場痛點：為什麼「讓 Agent 自己改 Prompt / Skill」常常越改越爛？**
   - 點出三個真實災難現場：單一失敗過度擬合（過修）、既當球員又當裁判（驗證集洩漏）、一次改太多處無法歸因（假因果）。
2. **第一道防線：別對單一失敗反應——成批證據與歸因分軌**
   - 結合 `SkillOpt` 的 minibatch 橫向比較、`EvoOntology` 的 diagnose → attribute → patch（一次只動一層）、`HARNESS²` 的 INV vs DOM 分軌與 `KEEP_BASE`。
3. **第二道防線：改多快才不會震盪？——文字空間的「學習率」與歷史教訓**
   - 結合 `SkillOpt` 的遞減編輯預算 $L_t$、`Procedural Graphs` 的被拒記錄回灌、`HARNESS²` 的兩層遞迴（避免任務特例污染通用外殼）。
4. **最核心的一步（Gate-First）：盲測驗收閘門怎麼設計才算及格？**
   - 拆解四個必備條件：
     1. **資料隔離**：優化器絕對看不到選拔集（`SkillOpt` $D_{tr}$ vs $D_{sel}$、`CLM` dev vs test）。
     2. **嚴格大於而非平手**：平手即丟棄，避免無效膨脹（`SkillOpt`）。
     3. **配對同條件與逐題翻轉**：不能只看總分平均，要看哪些題原本會對卻變錯、每題多跑幾次控變異（`EvoOntology`、`Subagent Fold`）。
     4. **誠實標記混淆**：一次動多處沒法拆功勞就標 `confounded`（`HARNESS²`）。
5. **實務落地路線圖：如果今天你要在團隊建一套 Agent 自我優化管線，順序是什麼？**
   - 呼應 `EvoOntology` 的 gate-first 優先序：Step 1 先建可重跑的盲測 eval + 逐題翻轉報告 → Step 2 鎖定單一文字資產（Skill / Prompt）與小步編輯預算 → Step 3 才接入自動診斷與被拒記錄回灌。
6. **這套方法論的真實邊界與未解難題**
   - 誠實交代 `Procedural Graphs` 指出的爬山法局部最優、小驗證集雜訊、`CLM` 證據邊界，以及何時應該改程式碼而不是演化文字。
7. **延伸閱讀（完整列出 6 篇來源文章連結）**
