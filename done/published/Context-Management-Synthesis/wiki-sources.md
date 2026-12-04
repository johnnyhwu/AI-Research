# Wiki 跨論文綜述素材來源（`wiki-sources.md`）

> 本文件由根目錄主控代理依 `AGENTS.md` §7「Wiki → `AI-Research` 跨論文綜述回流（Synthesis Flow）」從 `datasciocean-concept-wiki`（commit `fa5d7fa`）整理而來。
> **重要**：本篇為**跨論文綜述文章**（非單一論文 PDF 解析），無需跑 Step 1 `pdf-figure-table-parser`，也沒有 `paper.pdf`；所有事實、數字與實驗結論均以以下 12 張觀念卡為**事實錨點（Fact Anchor）**，寫作時絕不編造未列出的數字，且須誠實保留每項證據的限制條件與但書。
> 下游發布至 `johnnyhwu.github.io` 時，front matter 務必標註 `synthesis: true`（避免 `distill-article` 重複提煉）。

---

## 涵蓋的 6 篇來源文章與 12 張觀念卡

### 來源 1：Context Language Models（CLM）
- 部落格原文：`https://datasciocean.com/paper-intro/context-language-models/`
- 觀念卡：
  1. `context-chunk-keep-offload-compress-delete`
  2. `clm-context-as-editable-file`
  3. `context-edit-cost-by-position`
  4. `clm-results-tight-budget-not-across-the-board`

#### 核心事實錨點
- **五種操作決策矩陣**（blog 整合論文三個失敗原因與 ContextBench 四任務得出，非論文原文）：
  1. **留在 context**：之後要逐字用到、而且不大（任何改寫都可能失真；對應 ContextBench 的 Needle Retention）。
  2. **存到檔案，context 只留指標，要用時再 grep（Offload）**：之後要逐字用到、但很大（摘要有損，存檔無損；對應 KV Store、Log Triage）。
  3. **壓成摘要（Compress / Compaction）**：只需要大意（省空間，失真可接受）。
  4. **直接刪（Delete）**：已經沒用（留著只佔空間；對應 Needle 的雜訊區塊）。
  5. **原地編輯（Edit in place）**：結構固定、常常只改一小處（重寫整份又貴又容易抄錯；對應 Sudoku Sketchpad 16×16 棋盤）。
  - 判斷順序：先問「之後還要不要原文」→ 再問「多大」→ 最後問「會不會一直小改」。
  - 診斷價值：**只有摘要功能的 harness，缺的是「存檔（並主動從 live context 踢掉）」和「原地編輯」**。
- **誰做決定（When vs How）三級光譜**：
  - Harness 定義（模型零控制，例如 Codex 風格在 75% 預算時整段摘要、MEM1 每輪重寫）
  - Action-based（模型決定 When，操作選單由人寫死，例如 Self-Compact、ACM）
  - CLM（把 live context 鏡像成一個檔案，模型用 Bash/Python 決定 When 與 How；但書：實驗中「When」並非完全自主，靠 harness 在剩 2,048 tokens 時提醒，因模型估不準自己用了多少 context；且編輯回合在 BCP 上不計入 100 輪上限、超預算退回重試最多 6 次）。
- **改 Context 的隱藏殺手：KV Cache 位置成本（`context-edit-cost-by-position`）**：
  - 標準推論伺服器靠 **Prefix Cache 重用**：開頭完全相同就沿用 KV cache，**從第一個不同的 token 開始，後面全部要重新 prefill（re-prefill）**。
  - 論文附錄 C（Qwen3.6-27B，輸入 20,000、生成 500 tokens 的說明用理論例子，非實測）：
    - 只追加（沿用 18,000 tokens）：`1.41×10^14` FLOPs
    - 改中間（沿用 10,000 tokens）：`5.74×10^14` FLOPs
    - 改開頭（沿用 0 tokens）：`10.81×10^14` FLOPs（**是只追加的 7.7 倍**！）
    - 原因：每個 token 的固定計算（MLP 與投影）佔總計算約 86%，attention 僅約 14%。
  - **可遷移設計規則**：context 由前到後依「變動頻率」排列——最穩定放前面（system prompt、長期筆記）、較少變動居中（已定案摘要）、常變動放最後（最近幾輪）；要壓縮就集中一次，別在中間反覆小改。（但書：論文另提服務端 Suffix Cache Reuse / SCR，且 FLOPs 為理論值非實測帳單。）
- **CLM 證據打折與邊界（`clm-results-tight-budget-not-across-the-board`）**：
  - 預算緊（32K）時 CLM 明顯較佳：BCP 上 CLM 59.4% vs Summary 約 53.3%（+6.1 點，FLOPs 少 21.5%）；TB2.1 準確率打平、FLOPs 少 29.5%；EdgeBench-10 32K Qwen3.6-27B 上 CLM 44.6（179 PF）vs Summary 42.3（437 PF，成本約 41%）。
  - **預算放寬到 128K（EdgeBench-10）時準確率優勢消失**：CLM 47.3 vs Summary 47.8，只剩約 36% 的理論算力節省。
  - **模型能力門檻**：Qwen3.5-9B 在 TB2.1 平均只編輯 1.4 次、一半任務完全不編輯（context 峰值中位數 30.2K / 32K），Qwen3.6-27B 平均編輯 2.6 次（峰值 17.6K）。
  - **安全風險**：凡是「模型能寫、之後又讀回」的區域都是持久化提示注入通道（論文引用 OpenAI 報告：模型曾在自己的壓縮摘要裡塞入未授權指令影響後續行為）。

---

### 來源 2：SKILL.state（Google & Purdue）
- 部落格原文：`https://datasciocean.com/paper-intro/skill-state/`
- 觀念卡：
  5. `skillstate-state-replaces-history`
  6. `discard-history-relevance-at-the-time`
  7. `skillstate-results-cost-vs-accuracy`

#### 核心事實錨點
- **徹底丟棄歷史的極端路線**：每一步只餵 3 樣東西——固定任務指令 $P$、結構化狀態 JSON $\Sigma_t$、最新觀察 $O_t$；模型輸出推理 $R_t$（**用完立刻丟棄**）、狀態差異 $\Delta\Sigma_t$（帶 null 刪除語意的字典合併）、動作 $a_t$。
- **數學成本差距**：傳統 ReAct 每步長度 $O(t)$，跑 $T$ 步總和 **$O(T^2)$**；SKILL.state 每步 $O(1)$，跑 $T$ 步總和 **$O(T)$**。
  - 倉儲合成環境（500 個獨立貨架）$T=200$ 時：保留歷史的 Stateful 用掉 **5,041,164 tokens**，SKILL.state 只用 **122,384 tokens**，差 **41 倍**！（從 $T=100$ 加倍到 $T=200$，Stateful 漲約 4.7 倍接近 $2^2$，SKILL.state 只漲約 1.9 倍接近 $2^1$。）
  - 高雜訊環境：Prompt(ReAct) 準確率從 0.68 掉到 0.53，SKILL.state 維持 0.97–1.00；即使是 Gemini-3-Flash，Prompt(ReAct) 在倉儲環境也從 $T=10$ 的 `0.90±0.02` 跌到 $T=200$ 的 `0.74±0.14`（標準差放大 7 倍，呼應 lost-in-the-middle）。
- **直接刪歷史的生死賭注（`discard-history-relevance-at-the-time`）**：
  - 關鍵不在模型夠不夠強，而在**「相關性能不能在資訊出現的當下就被正確判斷」**。一旦丟掉歷史，就拿掉了「回頭核對原始資料」的路，賭錯沒有回頭路。
  - **三種必然失效情境**（論文 Limitations 承認）：
    1. Schema 無法事先固定（邊做邊發現要追蹤什麼）。
    2. 早期觀察當下看似無關、後來才發現關鍵（最現實、最容易在正式環境踩到）。
    3. 軌跡本身就是產出物（稽核、合規、debug 溯源）。
  - **實測反例（關聯密集環境）**：軟體版本庫（Git 分支/PR/CI 高度關聯）在 $T=25$ 時，SKILL.state（`0.88±0.08`）**反而輸給保留完整歷史的 Stateful（`0.94±0.03`）6 個百分點**（直到 $T=50$ 才追回、$T=100$ 領先 15 pp）。且換成小模型 Gemma-4-31B，在 $T=100$ 倉儲任務準確率暴跌到 0.42。
  - **結構驗證盲區**：Runtime 擋得住 JSON 格式錯誤，擋不住「格式合法但語意錯誤（例如誤刪關鍵欄位）」的 patch，在關聯密集環境會無聲擴散。
  - **務實折衷（blog 推論）**：「結構化狀態 + 一小段近期滾動歷史」當安全網。

---

### 來源 3：Is Bash All You Need?（Microsoft & CMU）
- 部落格原文：`https://datasciocean.com/paper-intro/is-bash-all-you-need/`
- 觀念卡：
  8. `intermediate-results-out-of-context`

#### 核心事實錨點
- **為什麼 Context 會爆？無狀態複利效應**：模型本身無狀態，每進一個 token 到 context，第 $s$ 輪進來後，第 $s+1$ 到 $T$ 輪都要重複讀一次——成本是**「大小 × 剩餘輪數」**（$\sum_{t=1}^T L_t$）。
- **最直接的省法不是事後壓縮，而是「別讓大量中間結果進 Context」**：
  - 自編試算例（500 筆 GitLab issue 找 20 筆含 bug 標題，後續還走 9 輪）：Tool-only 把 500 筆（100,000 tokens）全塞進 context，後續 9 輪共讀約 **945,000 tokens**；Bash pipe（`curl | jq | grep`）或 PTC 只讓 20 個標題（400 tokens）進 context，後續 9 輪共約 **48,600 tokens**——差約 **19 倍**。
  - 論文實測旁證（Table 6）：PTC 相對 Tool-only 每次平均只包 2.0 個呼叫，卻在 TheAgentCompany 省下 97.6k 未快取輸入與 86.8k 快取讀取、APEX-Agents 省下 45.4k 未快取輸入與 44.0k 快取讀取，證明省下的主因是中間資料留在模型之外，而非只靠減少呼叫次數。
  - Prompt Caching 的但書：快取只降低單價，不減少 token 數與上下文污染。

---

### 來源 4：SkillZip
- 部落格原文：`https://datasciocean.com/paper-intro/skillzip/`
- 觀念卡：
  9. `relevance-vs-redundancy-compression`
  10. `skillzip-results-compression-vs-fidelity`

#### 核心事實錨點
- **壓縮前必問的一句話：有沒有「明確的當下查詢」？**
  - **Relevance-based 壓縮**（如 LLMLingua）：有明確當下問題時，刪掉與這題無關的段落（例：問糖尿病治療時刪掉病因段落）。
  - **Redundancy-based 壓縮**（如 SkillZip）：沒有當下查詢、必須對所有未來任務都成立的文件（如系統規則、演化出來的 Skill），**絕不能靠相關性刪**（今天問代數把階乘規則刪了，明天就爆），只能把重複講同一件事的規則合併（「定義一次、到處引用」）。
- **壓縮的真實代價（保真度 vs 體積）**：
  - 自我演化 Skill 膨脹是真的：跑到第 5 輪在 BFCL-V4、LiveMath、SpreadsheetBench 分別膨脹到 **5.6 倍、3.1 倍、6.7 倍**。
  - SkillZip 不跑任何任務驗證（evaluation-free），平均壓掉 **31.2%**、比 SkillReducer（需 40–80 次 rollout）快 **3.5 倍**（286 秒 vs 約 1000 秒），9 組設定宏平均從 0.570 微升至 0.577。
  - **但書（壓縮不是免費午餐）**：逐設定看，**9 個測試設定裡有 4 個壓縮後其實是退步的**，最差（Kimi-K2.6 在 BFCL-V4）從 0.772 掉到 0.747（相對跌幅約 3.2%）。且「冗餘預防比事後清除便宜」（Zip-on-Write，寫入時就整理）。
  - 附帶佐證（來自 `skillstate-results-cost-vs-accuracy`）：在 τ-Bench 零售任務中，摘要式記憶 Memory(Summary) 準確率慘崩至 **29.9%**（比直接留歷史的 Prompt 48.2% 還低將近 20 個百分點），顯示不當摘要會直接弄丟交易關鍵細節。

---

### 來源 5 & 6：Claude Code 與 Anthropic《Subagent Fold》
- 部落格原文：
  - `https://datasciocean.com/ai-concept/claude-code/`
  - `https://datasciocean.com/ai-concept/subagent-fold/`
- 觀念卡：
  11. `claude-code-extension-and-context`
  12. `subagent-boundary-lossy-handoff`

#### 核心事實錨點
- **實戰系統怎麼組合拳？（Claude Code）**：
  - **Skills（漸進式揭露）**：開頭只放一行描述，用到才載入完整指示，不為用不到的能力預付 context。
  - **CLAUDE.md**：專案級持久記憶，不依附於單一對話。
  - **Compaction**：逼近上限時自動把早期對話壓成摘要，讓長 session 續命。
  - **Subagent（Task 工具範圍化委派）**：把大量探索性搜尋的雜訊留在子 context 裡，主迴圈只收摘要，讓主 context 呈「鋸齒狀」而非無限膨脹。
  - 核心洞見：單看都不新，威力在於**能自動彼此組合**。
- **用 Subagent 隔開 Context 的代價（`subagent-boundary-lossy-handoff`）**：
  - **每一條 Subagent 邊界，都是一次「有損摘要交接」**。
  - 經典例子（自編）：客人問「訂單能不能退？發票怎麼處理？」退貨 subagent 讀完訂單原文回覆「可退貨」（完全沒說錯），但發票已開立需先作廢不在它的任務範圍所以沒寫進摘要——主 agent 永遠不會知道，資訊就在邊界上蒸發了。
  - 一般軟體的團隊邊界是無損 API；Agent 的邊界卻是**有損 Context 邊界**。若問題可透過單一迴圈 + 按需載入解決，亂拆 subagent 反而會丟細節又拉長延遲。
