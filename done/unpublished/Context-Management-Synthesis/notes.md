# 跨論文綜述筆記：Context 爆了怎麼辦？保留、外移檔案、壓縮還是直接刪？

## 文章定位與目標讀者
- **定位**：這是一篇 **DataSci Ocean 跨論文綜述文章（Synthesis Article）**，串聯 6 篇站內已解讀的論文與工程實戰文（`Context Language Models`、`SKILL.state`、`Is Bash All You Need?`、`SkillZip`、`Claude Code`、`Subagent Fold`），給正在寫或調校 AI Agent 的工程師一套**「一眼就能做決策的 Context 記憶管理實戰指南」**。
- **痛點破題（Top Priority）**：別再寫成「今天介紹 5 篇論文」。開場要直接戳中每個開發 AI Agent 的工程師都遇過的噩夢——Agent 跑了 30 輪，Context 爆表、帳單飆漲、前面說過的規則開始失憶、自動 Compaction 完卻把關鍵欄位搞丟。你面前只有五個按鈕：**保留、外移檔案（Offload）、壓縮（Compact）、直接刪（狀態取代歷史）、切給 Subagent**——到底哪時候該按哪一顆？按錯會付出什麼代價？

## 建議文章脈絡（供 `blog-writer` 參考與深化）
1. **痛點開場：為什麼 Context 總是爆得比你想得快？**
   - 拆解無狀態 LLM 的複利帳單（`Is Bash All You Need?` 的「大小 × 剩餘輪數」+ 500 筆 issue 19 倍試算 + `SKILL.state` 的 $O(T^2)$ vs $O(T)$ + Gemini-3-Flash 在 $T=200$ 的 lost-in-the-middle 退化）。
   - 引出核心框架：與其被動等爆掉，先建立一張**五選一決策樹**（改寫自 `context-chunk-keep-offload-compress-delete`）。
2. **第一道防線：別讓垃圾進門（Offload & 留在模型之外）**
   - `Is Bash All You Need?`（Bash pipe / PTC 讓中間資料留在外部，只回傳 20 行）+ `CLM`（存檔只留指標，要用再 grep）+ `Claude Code`（Skills 漸進式揭露）。
3. **第二道防線：壓縮（Compaction）不是免費午餐**
   - 先分清楚 **Relevance vs Redundancy**（`SkillZip`）：有明確當下查詢才能按相關性砍，長駐規則／Skill 只能合併重複，否則明天就爆。
   - 揭露壓縮的真實代價：`SkillZip` 9 個設定有 4 個退步（最差 -3.2%）；`SKILL.state` 實驗中 Memory(Summary) 在 τ-Bench 零售慘崩到 29.9%；CLM 指出只有摘要的 harness 缺了「存檔」與「原地編輯」。
4. **極端路線：乾脆全部刪掉，只留結構化狀態？（SKILL.state vs ReAct）**
   - 省 41 倍 token 的誘惑 vs 生死賭注（`discard-history-relevance-at-the-time`：當下能不能正確判斷相關性？）。
   - 軟體版本庫 $T=25$ 的真實反例（關聯密集時輸給保留歷史 6 pp）、三種必然失效情境、小模型 Gemma-4-31B 暴跌、以及「狀態 + 近期滾動歷史」務實折衷。
5. **兩個最常被忽略的工程陷阱**
   - **陷阱一：改 Context 改錯位置，KV Cache 全毀、算力貴 7.7 倍**（`CLM` prefix-reuse FLOPs 理論算例 + 「穩定的放前面、常變動的放最後」排列鐵律）。
   - **陷阱二：把 Context 切給 Subagent，結果關鍵細節在邊界蒸發**（`Claude Code` 的鋸齒狀折疊 vs `Subagent Fold` 的退貨／發票有損交接例子）。
   - 順帶點出 **模型自主編輯（CLM）的現實邊界**：緊預算（32K）有效，128K 準確率優勢消失；模型其實估不準自己用了多少 token（仍須 harness 外部讀數提醒）；且可寫又讀回的區域都是提示注入持久化通道。
6. **總結：一張給 Agent 工程師的 Context 管理檢查清單（Actionable Playbook）**
   - 給出「從低風險到高風險」的工程導入順序，並附上站內 6 篇深度原文的延伸閱讀連結，讓想看單篇實驗細節的讀者可以往下挖。

## 寫作紅線與紀律
- **所有數據、數字、實驗設定、但書必須嚴格忠於 `wiki-sources.md`**，不可自行捏造未列出的數字或誇大論文結論（例如必須註明 CLM 的 7.7 倍與 FLOPs 是理論公式推導非實測帳單、SKILL.state 41 倍來自合成倉儲環境、自編試算例要標明是舉例）。
- **文字風格**：清晰、流暢、切中工程師痛點，避免把文章寫成六篇論文摘要的生硬拼貼；要以「工程問題與決策取捨」為主軸，把論文當成支持或反駁各方案的硬證據自然織入。
- **目錄流轉**：完成 `article.md` 後，依 `AI-Research` 規範將整個資料夾移至 `done/unpublished/Context-Management-Synthesis/`（本題無 PDF 圖表，故無須 manifest）。
