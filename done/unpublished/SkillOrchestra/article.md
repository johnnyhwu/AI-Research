# 不靠 RL 也能學會派工：SkillOrchestra 用一本「技能手冊」治好多 Agent 路由崩潰

**來源**：[SkillOrchestra: Learning to Route Agents via Skill Transfer](https://arxiv.org/abs/2602.19672)（Jiayu Wang 等人，UW-Madison 與 Salesforce AI Research，2026 年 2 月；程式碼：[github.com/jiayuww/SkillOrchestra](https://github.com/jiayuww/SkillOrchestra)）

## 前言

做過多 Agent 系統的人大概都遇過這種場面：一個研究型任務要先上網查資料、再寫一段 Python 算數字、最後整理成答案，而你手上有好幾個價位、專長都不同的模型可以用。每一步該叫誰？叫最強的 GPT-5 最保險，但帳單會很好看；叫便宜的開源模型省錢，卻可能在關鍵步驟翻車。負責做這個決定的元件叫**編排器（Orchestrator）**，它同時決定了整個**複合式 AI 系統（Compound AI System）**的準確率上限與推論成本。

現有兩條路線在多輪場景都卡關。靜態的模型路由器只看第一句提問就一次決定用哪個模型，完全跟不上多步驟過程中不斷變化的需求；用強化學習（RL）訓練的編排器雖然能逐步決策，卻訓練昂貴、知識綁死在權重裡（換模型池就得重練），還很容易發生**路由崩潰（Routing Collapse）**：不管題目難易，幾乎每次都叫池子裡最貴的那個模型。

SkillOrchestra 換了一條路：不去動編排器的參數，而是從少量真實的成功與失敗軌跡中，離線整理出一本結構化、人讀得懂的**技能手冊（Skill Handbook）**，把「這一步需要什麼能力」和「誰最擅長又最划算」拆開記錄。上線時編排器只要查這本手冊就能派工，而且同一本手冊可以直接搬到別的編排器上用，不必重新訓練。本文先拆解問題與路由崩潰的實證，再依序走過手冊的結構、離線怎麼學出來、線上怎麼用，最後檢視實驗數字、限制，以及可以直接帶回自己系統的工程原則。

先看論文最亮眼的幾個數字（細節與計算口徑在實驗與限制章節逐一檢視）：

| 指標 | 數字 | 說明 |
| --- | --- | --- |
| 數學推理相對 Router-R1 的最高準確率提升 | +22.5 個百分點 | 論文宣稱的數字，推論花費約為一半；和表中 MATH／AMC23 的差值對不上，見〈主實驗：又準又省〉 |
| 宣稱的離線學習成本降幅 | 700 倍／300 倍 | 分別相對 Router-R1 與 ToolOrchestra（計算口徑論文沒交代） |
| FRAMES 基準表現 | 84.3%／72.7 美元 | 準確率最高、總花費最低，贏過 ToolOrchestra（76.3%／92.7 美元）以及 GPT-5、Claude Opus 4.5、Gemini 3 Pro |
| 跨編排器、不重訓的遷移增益 | +14.8 到 +24.3 個百分點 | 用 Qwen2.5-3B 學出的手冊直接套到 7B、8B 與 Mixtral 編排器 |

## 多輪派工為什麼難：模式、Agent 與路由崩潰

### 編排器每一步其實做兩個決定

先把問題講精確。使用者丟進來一個指令 $q$，系統會跑出一段最多 $T$ 輪的互動軌跡 $\tau = (s_0, a_0, z_0, o_0, \ldots, s_T)$。在第 $t$ 步，狀態 $s_t$ 包含原始題目和到目前為止累積的互動歷史。編排器要做的動作 $a_t$，如果在「所有模型 × 所有工具」的組合裡硬挑，搜尋空間會大到失控，所以論文把它拆成兩層 $a_t = (\psi_t, A_t)$：

1. **決定做什麼：選操作模式（$\pi_{\text{mode}}$）。** 編排器根據 $s_t$，從抽象的能力層級中挑一個**操作模式（Operational Mode）** $\psi_t \in \Psi$，例如現在該去檢索資訊（search）、寫程式運算（code），還是彙整作答（answer）。
2. **決定派誰做：選 Agent（$\pi_{\text{route}}$）。** 論文裡的 **Agent** 是「骨幹模型＋工具子集」的配對 $A = (m, T_A)$。選好模式 $\psi_t$ 之後，編排器從這個模式合法的 Agent 集合 $\mathcal{A}_{\psi_t}$ 裡挑出執行者，對方產出執行軌跡 $z_t$，系統再收到環境觀測 $o_t$。

### 為什麼不直接選 Agent，還要多一層模式

多一層看起來像多此一舉，其實背後有三個很實際的工程理由：

- **一次鎖定工具、模型池與技能清單，搜尋空間大幅縮小。** 選定模式後，這個模式能用的工具組 $T_\psi$、候選模型池 $M_\psi$，以及手冊中要查的技能子集 $\Sigma_\psi$ 都同時收斂。例如切進 code 模式就只看寫程式相關的技能，檢索技能完全不必考慮，編排器推理時的雜訊少很多。
- **同一個模型在不同模式下的表現與成本差很多。** SkillOrchestra 的 Agent 檔案是「依模式分開建檔」的。GPT-5 在 search 模式下又貴又不見得比開源模型準，但在 answer 模式下卻是解高難度推理的主力；有了模式這一層，才能分別估出每個模型在各階段真正的勝率與花費。
- **讓「什麼時候該換階段」有地方記。** 多輪任務的很多失敗不是選錯模型，而是該換階段的時候沒換。有了明確的模式層級，「遇到多步驟計算或多個日期差，應該立刻切到 code，不要繼續 search」這種跨階段的經驗，就能獨立記錄下來。

### 兩組實驗裡的「search」不是同一件事

論文在兩個很不一樣的設定下驗證同一套方法，初讀最容易被搞混的是：純模型路由的實驗明明沒有搜尋引擎，為什麼也有 search 模式？答案是為了對齊基準方法 Router-R1 沿用的標籤，在那裡 search 的實際意思是「去請教外部模型池」，不是上網搜尋。

| 實驗場景 | search 模式 | code 模式 | answer 模式 |
| --- | --- | --- | --- |
| 實驗一：多輪模型路由（無外部工具，對齊 Router-R1；編排器 Qwen2.5-3B，最多 4 輪） | **不是上網搜尋**，而是呼叫模型池中的外部 LLM（Qwen2.5-7B、Llama-3.1-8B／70B、Mistral-7B、Mixtral-8x22B、Gemma-2-27B）幫忙解子任務或提供知識 | 無此模式 | 編排器自己彙整前面的結果輸出答案；題目夠簡單時甚至可以**完全跳過 search，零外部呼叫直接作答** |
| 實驗二：完整 Agent 編排（FRAMES 基準，對齊 ToolOrchestra；編排器 Qwen3-8B，最多 50 輪） | 工具：WebSearch（Tavily）、LocalSearch（FAISS＋Qwen3-Embedding-8B）；模型池：GPT-5、GPT-5-mini、Qwen3-32B | 工具：PythonExec 沙盒；模型池：GPT-5、GPT-5-mini、Qwen2.5-Coder-32B | 無外部工具；模型池：GPT-5、GPT-5-mini、Llama-3.3-70B、Qwen3-32B、Qwen2.5-Math-72B、Qwen2.5-Math-7B |

### 現有兩條路線卡在哪裡

在 SkillOrchestra 之前，主流做法可以分成兩類，各有結構性的缺陷。

**傳統靜態模型路由**，例如 FrugalGPT、RouteLLM、RouterDC、GraphRouter，用分類器、相似度或級聯（cascade）策略，在收到查詢 $q$ 的那一刻就做出一次性決定。這隱含一個假設：一個模型就能從頭到尾搞定整題。一旦任務變成需要交替檢索、寫程式、多步驗證的 Agentic 流程，這種查詢層級的路由就失效了。

**用強化學習端對端訓練的編排器**，例如用 14,000 筆樣本跑 PPO 的 **Router-R1**，以及用 GRPO 訓練的 **ToolOrchestra**，能處理多輪決策，代價卻很高：訓練要燒大量互動軌跡與算力，更致命的是編排知識全都隱式地綁在網路權重裡，模型池只要加一個新模型或換一個工具，就得重新訓練。再來就是前面提到的路由崩潰，而且論文給的數字相當誇張：

- **Router-R1（PPO，多輪模型路由）**：98.02% 的呼叫集中在 Llama-3.1-70B，其餘五個選項幾乎閒置，各自占比都不超過 0.92%，其中代表「編排器 Qwen2.5-3B 自己作答」的選項是 0.00%（在實驗一，編排器自己回答也算一個派工選項），Mixtral-8x22B 只有 0.04%。
- **ToolOrchestra（GRPO，完整 Agent 編排）**：search 模式 99.7% 叫 GPT-5-mini，answer 模式 97.9% 叫 GPT-5。池子裡明明有更便宜也夠用的 Qwen3-32B 和數學專才模型，策略還是退化成只依賴單一選項。

把三條路線放在一起比較：

| 編排路線 | 代表方法 | 決策粒度 | 能力怎麼建模 | 核心瓶頸或優勢 |
| --- | --- | --- | --- | --- |
| 傳統靜態路由 | FrugalGPT、RouteLLM、RouterDC、GraphRouter | 單輪，查詢一進來就決定 | 輸入特徵直接對應到模型 | 跟不上多輪狀態演變與動態工具切換 |
| RL 端對端編排 | Router-R1（PPO）、ToolOrchestra（GRPO） | 多輪，依狀態逐步決策 | 隱式綁在編排器權重裡 | 訓練很貴、難擴充新模型池、容易路由崩潰 |
| SkillOrchestra | 本論文 | 多輪，先選模式再依技能派工 | 顯式抽出成外部**技能手冊** | 能力與身分解耦、資料成本低、派工均衡、可跨骨幹遷移 |

## 核心想法：把派工知識寫成一本手冊

SkillOrchestra 的整體流程分成三個階段，可以先用下面這張全景圖建立整體印象：左邊的離線學習從執行軌跡長出全域手冊 $H^*$，中間的帕累托篩選為特定編排器挑出一份粒度剛好的基礎子集 $H_{\text{base}}^{(O)}$，右邊則是線上推論時每一輪的四步決策循環。

![SkillOrchestra 三階段全景：離線學習產出全域技能手冊，帕累托篩選挑出貼合編排器的基礎子集，線上推論每輪執行選模式、辨識技能、查表派工、執行更新四個步驟。](assets/diagrams/diagram-01-desktop.svg)
*圖 1 — SkillOrchestra 三階段系統全景：離線學習 → 帕累托篩選 → 線上四步推論循環。（來源：本文依論文內容繪製的概念圖。）*

圖裡最值得先記住的是中間那一欄：手冊不是越細越好，而是要挑一個「目標編排器剛好消化得了」的粒度。這個觀念在後面的離線篩選與消融實驗會反覆出現。

### 手冊實際長什麼樣子

技能手冊不是黑盒參數，也不是專有的二進位格式。底層它是一張圖 $G_H = (V_\Psi \cup V_\Sigma \cup V_P, E)$，三類節點分別是模式切換洞察、技能註冊表與 Agent 檔案；邊集合 $E$ 建立「模式到技能」的索引 $M: \Psi \to 2^\Sigma$，讓系統選定模式後直接鎖定該模式專屬的技能 $\Sigma_\psi := M(\psi)$，不用把整座技能庫掃一遍。到了線上推論，系統會把選出來的子圖序列化成**結構化的 Markdown 純文字**，直接放進編排器的系統 Prompt 讓它查閱。

規模方面，剛學完的全域手冊 $H^*$ 可以累積到上百條細粒度技能，論文 Figure 3 舉的例子是 search 98 條、code 43 條、answer 65 條。經過帕累托篩選瘦身後，以附錄印出的實例來看，真正進到推論 Prompt 的文字量，AMC 數學任務大約 3.5 頁，多工具的 FRAMES 任務大約 7 到 8 頁。

論文 Figure 4 把一本學好的手冊攤開來給大家看，三種元件左中右並排，先看整體再拆細節會比較好懂：

![學好的技能手冊實例：左邊是模式層級的切換洞察，中間是階層式技能註冊表，右邊是各 Agent 在不同模式下的檔案。](img-004)
*圖 2 — 一本學好的技能手冊實例，三種元件把「需要什麼能力」和「派哪個 Agent」拆開記錄。（來源：原始論文 Figure 4。）*

讀這張圖的重點是三欄之間的關係：左欄回答「現在該進哪個模式」，中欄回答「這個模式下需要哪種能力」，右欄回答「這種能力誰做得好、要花多少錢」。編排器每做一次派工決定，就是從左到右查一遍。下面依序拆開三種元件，每一種都附上論文裡的真實樣貌。

#### 元件一：模式切換洞察（Mode Selection Insights，$V_\Psi$）

這類節點記錄為 $R_\psi$，內容是各模式之間的高層次切換規律，告訴編排器「在什麼互動狀態下應該換模式」，並附上歷史證據題號與信心分數。論文 Figure 4 的實例長這樣：

```text
Insight ID: 4f49b05a | Confidence: 0.9
Usage: [✓ Coding] [✗ Search] [✗ Answer]
Rule: For multi-step calculations or multiple dates/time spans,
      switch to coding instead of search mode.
Evidence: qid_1, qid_4 ...
```

翻成白話就是：遇到多步驟計算或多個日期、時間跨度時，應該切到 code 模式，不要繼續留在 search。

#### 元件二：技能註冊表（Skill Registry，$V_\Sigma$）

這裡把各模式需要的細粒度能力整理成階層式目錄。每一條技能形式化定義為 $\sigma \equiv (D, I)$：$D$ 是自然語言的能力描述，$I$ 是語境觸發指標（關鍵字、題型的結構特徵），另外附上對應的範例題目。論文 Figure 4 的階層式實例：

```text
Skill: Coding.data_processing.symbolic_logic
Description: Implement rule-based or constraint-based reasoning
             programmatically over structured entities and relations.
Indicators:
  • Explicit logical or relational constraints (e.g., ordering, equivalence)
  • Structured inputs that can be encoded as rules, graphs, or tables
Examples: qid_3, qid_5, qid_8
```

注意技能名稱本身就是階層路徑（模式 → 類別 → 子技能），這個階層在後面篩選粒度時會派上用場。

#### 元件三：Agent 檔案（Agent Profiles，$V_P$）

Agent 檔案針對「某個 Agent $A$ 在某個模式 $\psi$ 下」記錄四項情報：

$$
P_{A,\psi} = \left(\{\phi_{A,\sigma}\},\ \hat{C}_A(\psi),\ R_{A,\psi},\ \Gamma_A\right)
$$

其中 $\phi_{A,\sigma}$ 是這個 Agent 在各技能上的預估勝率，$\hat{C}_A(\psi)$ 是它在這個模式下的預估執行成本，$R_{A,\psi}$ 是模式專屬的路由訊號或注意事項，$\Gamma_A$ 是優缺點摘要。

實際放進 Prompt 的樣子可以看附錄的片段。下面是 AMC 任務中 Mixtral-8x22B 的檔案，以及同一份 Prompt 裡的成本分級：

```text
### Mixtral-8x22B-Instruct
Overall: 20% success (4/20)
Skill scores:
- Pell-type equations: 100%
- Rational/linear manipulation: 50%
- Logarithm/exponent identities: 50%
- Constrained pairing/matching: 0%
Strengths: algebra.logs_and_exponents, general algebraic manipulation
Weaknesses: combinatorics.constrained_pairing_matching

## Cost Tiers (cheapest to most expensive)
Cheap: Qwen2.5-7B, LLAMA-3.1-8B, Mistral-7B
Medium: Gemma-2-27B
Expensive: LLAMA-3.1-70B, Mixtral-8x22B
```

FRAMES 任務的檔案則多了成本統計，四項情報都看得到：

```text
### Coder: GPT-5 (Python env.)
Skill Perf. est.:
- data_processing: 40% | symbolic_logic: 30%

Agent Routing Insights (R_A,ψ):
- Use when requiring exact time differences & multiple time spans
- Avoid when primary need is new information retrieval

Pros & Cons (Γ_A):
+ Reliable constraint verification
- Longer latency; over-structuring simple reasoning tasks

Est. Cost (Ĉ_A(ψ)):
- Avg. Completion Tokens: 2,580
- Avg. Latency: 4.2s | Total Avg Cost: 0.20 USD
```

留意 Mixtral 那份的「20%（4/20）」：整體勝率只來自 20 題樣本，細分到單一技能時樣本更少，這會在〈限制與還沒回答的問題〉回頭討論。

## 離線階段：手冊怎麼從執行軌跡裡長出來

### 為什麼不叫 GPT-5 直接列一份技能表

最直覺的做法是請強大模型憑空寫一份「數學技能清單」或「寫程式技能清單」，但實務上會踩兩個坑。第一，想像出來的技能分類往往和「模型池裡各家模型的真實能力差異」脫鉤：如果每個模型在某條技能上的勝率都差不多，這條技能對路由完全沒有鑑別力。第二，憑空生成或人工撰寫的清單很容易塞滿換句話說的同義條目，反而製造路由雜訊。所以 SkillOrchestra 堅持**從真實的「成功 vs. 失敗」執行軌跡反推技能**，再用統計數據驅動精煉與篩選。整個離線流程分三步：探索建檔、統計精煉、帕累托篩選。

### 第一步：探索與建檔

離線學習不需要大量資料，論文預設每個資料集只抽不到 50 題（$k < 50$）組成探索資料集 $D_{\text{train}} = \{(q_i, B_i)\}$。

這裡有個很關鍵的運作細節：系統不是把單題直接丟給外部模型跑一輪，而是**仍由還沒掛上手冊的基礎編排器主導跑完整條多輪軌跡**（過程中自然穿插 search、code、answer 等模式），並在特定模式下**輪流換上不同的候選 Agent 重跑**。這樣每一題都會累積出一組對照 $B_i$，裡面同時有成功軌跡 $\tau^+_\psi$ 和失敗軌跡 $\tau^-_\psi$。

正因為每條軌跡都是編排器主導的完整多輪互動，探索模組（Discoverer）可以從同一批對照軌跡裡，同時萃取兩個層次的知識：

| 產出的知識 | 比對什麼 | 怎麼分析、產出什麼 |
| --- | --- | --- |
| 細粒度技能（Fine-grained Skills） | **同一個模式內**，比較不同 Agent 的成敗差異 $D_{\text{diff}}(\tau^+_\psi \parallel \tau^-_\psi)$ | 問「大家都進了 code 模式，為什麼 Agent A 過關、Agent B 失敗？」，LLM 探索者把缺少的能力抽象成新技能（例如 `code.math.date_calculation`）加進註冊表 |
| 模式切換洞察（Mode Selection Insights） | **跨模式層級**，比較不同階段切換路徑的成敗 | 問「為什麼這條軌跡卡死在 search，另一條切去 code 就救回來？」，提煉反覆出現的切換、系統性失敗與補救規律，存進模式的中繼資料 $R_\psi$ |

**每個 Agent 的勝率怎麼估？**探索的同時，系統也在為每個 Agent 累積成績單。對於每個 Agent $A$、模式 $\psi$ 與技能 $\sigma \in \Sigma_\psi$，成功機率用 Beta 分佈建模 $\phi_{A,\sigma} \sim \text{Beta}(\alpha_{A,\sigma}, \beta_{A,\sigma})$。直覺上，$\alpha$ 就是「贏的次數」、$\beta$ 就是「輸的次數」，每看一批對照軌跡就往上加：

$$
\alpha_{A,\sigma}^{(t+1)} \leftarrow \alpha_{A,\sigma}^{(t)} + \sum_{\tau \in B_i} \mathbb{I}[A \text{ 在 } \tau \text{ 的 } \sigma \text{ 成功}]
$$

$$
\beta_{A,\sigma}^{(t+1)} \leftarrow \beta_{A,\sigma}^{(t)} + \sum_{\tau \in B_i} \mathbb{I}[A \text{ 在 } \tau \text{ 的 } \sigma \text{ 失敗}]
$$

$\mathbb{I}[\cdot]$ 是指示函數，條件成立時為 1、否則為 0。同時系統也統計每個 Agent 的平均 Token 數、延遲與花費，作為後面的成本估計。

用小數字算一次就很清楚（以下為說明用的假設例子）：探索集裡有 5 題跨越閏年的日期計算題。Agent A 贏 4 題、輸 1 題（$\alpha = 4, \beta = 1$），後驗平均勝率是 $4 / (4 + 1) = 80\%$；Agent B 贏 1 題、輸 4 題（$\alpha = 1, \beta = 4$），勝率只有 $1 / (1 + 4) = 20\%$。之後碰到日期計算的需求，手冊就會偏向派 A。

有幾個細節論文沒有交代：$(\alpha, \beta)$ 的初始先驗怎麼設、探索階段是否對池中所有 Agent 窮舉試跑、提煉模式切換洞察用的 Prompt 模板，以及 Confidence 0.9 這種信心分數的計算公式，原文都沒有公開。另外，「還沒掛手冊時，基礎編排器怎麼決定每一步的模式」論文也沒明說；對照消融實驗中 No HB（完全拿掉手冊）的設定還能正常跑完，合理推斷是基礎編排器光靠系統指令本來就能自行做多輪的模式決策。

### 第二步：統計精煉

第一步剛長出來的手冊通常很亂：有些技能定義得太籠統，有些只是換句話說的重複條目。所以系統會定期檢視 Agent 檔案裡的勝率統計，標出結構異常的候選項目，交給一個 **LLM 反思者（Reflector，論文用的是 GPT-5）**審查並改寫技能定義，同步更新對應的 $(\alpha, \beta)$，最後得到乾淨的**全域技能手冊** $H^*$。精煉有兩個方向：

- **拆分（Splitting）：抓出太粗的混合技能。** 如果同一個 Agent 在某條技能底下的題目表現**變異數很高**，代表這條技能其實混了好幾種能力。例如 geometry 底下有 10 題，Qwen2.5-7B 在其中 5 題「3D 向量內積」全對（5/5），另外 5 題「2D 圓相切」全錯（0/5），合起來看是 50%，其實是兩種完全不同的能力。系統會把它標成拆分候選，拆成兩條獨立技能。
- **合併（Merging）：消除冗餘的重複技能。** 如果兩條技能 $(\sigma_i, \sigma_j)$ 上，所有候選 Agent 的勝率分佈在**統計上沒有顯著差異**，例如各家模型在 `date_lookup` 和 `event_year` 上的勝率幾乎一模一樣，那保留兩條對路由沒有額外鑑別力，系統就把它們併成一條、統計數據也合併。

觸發拆分的「高變異數」門檻和觸發合併的統計檢定門檻，論文都沒有揭露具體數值。

### 第三步：帕累托篩選，挑出貼合編排器的粒度

先說「帕累托」指什麼：同時在乎準確率和成本兩個目標時，所謂**帕累托最佳（Pareto-optimal）**，就是「找不到另一個選項能同時更準又更省」的選擇；把所有這種選項連起來，就是**帕累托前緣（Pareto frontier）**。實作上，論文用一個權重 $\lambda$ 把兩個目標合成一個分數來挑，下面會看到公式。

這一步背後是全文最有啟發性的發現：**技能不是越細越好，最佳粒度取決於目標編排器的推理能力。**

細粒度的技能分解，前提是編排器能準確判斷「現在的狀況屬於哪一條子技能」。以 code 模式底下的 `symbolic_logic`（符號邏輯）和 `numerical_approximation`（數值逼近）為例，強大的模型分得清楚，但 Qwen2.5-3B 這種小編排器很容易把「邏輯約束驗證」誤判成「數值逼近」，結果查錯勝率表、把題目派給只擅長數值計算的模型，端對端表現反而變差。改用比較粗的 `data_processing`，小模型不容易判錯，路由反而更穩。

所以系統會從全域手冊 $H^*$ 切出 $K$ 個不同粗細的候選子圖（induced subgraph）$H^{(1)}, H^{(2)}, \ldots, H^{(K)} \subseteq H^*$。這裡不是固定三個版本；確切的 $K$ 值和切分演算法論文沒說明，合理的推斷是沿著技能階層樹做不同深度的截斷，或保留精煉過程中不同時間點的快照。接著把每一版實際裝到目標編排器 $O$ 上，在獨立的驗證集 $D_{\text{val}}$（同樣每個資料集 $k < 50$ 題）上跑完整條多輪軌跡，用下面的目標函數決定這個編排器的**專屬基礎子集** $H_{\text{base}}^{(O)}$：

$$
H_{\text{base}}^{(O)} = \arg\max_{H \subseteq H^*} \ \mathbb{E}_{q \sim D_{\text{val}}} \left[ R(\tau_H(q)) - \lambda \sum_{t=0}^{|\tau_H(q)|} C(\psi_t, A_t) \right]
$$

白話來說：每題答對得 1 分、答錯 0 分，再扣掉「成本權重 × 這題一路花掉的錢」，對驗證集取平均，挑平均分最高的那一本手冊。

用兩題算一次（以下為說明用的假設數字）：假設 $D_{\text{val}} = \{q_1, q_2\}$，成本權重 $\lambda = 0.5$，意思是「每多花 1 美元，總分扣 0.5 分」。把候選版本 $H^{(2)}$ 掛上目標編排器 $O$ 實測：

- **第 1 題 $q_1$**：跑了 3 步（search 0.10 美元 → code 0.20 美元 → answer 0.10 美元），累積成本 0.40 美元，最後答對（$R = 1$）。單題得分 $1 - 0.5 \times 0.40 = 0.80$。
- **第 2 題 $q_2$**：跑了 2 步（search 0.10 美元 → answer 0.10 美元），累積成本 0.20 美元，最後答錯（$R = 0$）。單題得分 $0 - 0.5 \times 0.20 = -0.10$。
- **驗證集平均分**：$(0.80 + (-0.10)) / 2 = 0.35$。對每一個候選版本都算一次，平均分最高的那本就定為 $H_{\text{base}}^{(O)}$。

把公式裡每個符號對回這個例子：

| 公式符號 | 白話意思 | 對應到兩題範例 |
| --- | --- | --- |
| $H \subseteq H^*$ | 全域手冊的某一個候選子集 | 正在受測的 $H^{(2)}$ |
| $D_{\text{val}}$ | 獨立留出來的驗證集 | 兩道題 $\{q_1, q_2\}$ |
| $\tau_H(q)$ | 掛著手冊 $H$ 幫題目 $q$ 跑完的整條多輪軌跡 | $q_1$ 的 search → code → answer 紀錄 |
| $R(\tau_H(q))$ | 整條軌跡最後的任務獎勵（0 或 1） | $q_1$ 得 1，$q_2$ 得 0 |
| $\lvert\tau_H(q)\rvert$ | 這條軌跡的總步數 | $q_1$ 跑 3 步，$q_2$ 跑 2 步 |
| $\sum C(\psi_t, A_t)$ | 每一步的模式與派出 Agent 的累積花費 | $q_1$ 總共 0.40 美元 |
| $\lambda$ | 準確率與成本的權衡係數，越大越重視省錢 | 設定的 0.5 |
| $\mathbb{E}_{q \sim D_{\text{val}}}[\cdot]$ | 對驗證集所有題目的單題得分取平均 | $(0.80 - 0.10) / 2 = 0.35$ |
| $\arg\max$ | 選出平均分最高的「那本手冊」，而不是分數本身 | 勝出者定為 $H_{\text{base}}^{(O)}$ |

## 線上推論：一題進來之後發生什麼事

### Step 0：兩層式組裝本題專用的手冊

收到新查詢 $q$ 時，系統不會把上百條技能的 $H^*$ 整本塞進 Prompt，而是用「常駐口袋手冊＋臨時翻大百科」的兩層組裝：

1. **第一層：載入專屬基礎子集 $H_{\text{base}}^{(O)}$。** 這是離線階段透過帕累托篩選，為這個編排器量身挑出的常駐底稿，粒度剛好匹配它的推理能力，大多數常見題型都能穩定派工，不會因為技能太細而判錯。
2. **第二層（可選）：用語意檢索補上 $N_k(q)$。** 如果擔心底稿太精簡、漏掉冷門的長尾技能，系統可以把 $q$ 轉成向量（embedding），去 $H^*$ 撈出語意最接近的 $k$ 條技能，連同對應的 Agent 檔案臨時拼進去，組成這題專用的 $H_q$。

### 每一輪的四步決策循環

載入 $H_q$ 之後進入多輪迴圈。每一個時間步 $t$，編排器依序做四件事：

1. **Mode Selection**：選定操作模式 $\psi_t$。
2. **Identify Active Skills**：在 `<skill_analysis>` 標記裡寫出當下活躍的技能 $\Sigma_t$ 和各自的權重 $w_{t,\sigma}$。
3. **Competence-Aware Routing**：查 Agent 檔案，算出每個候選 Agent 的效用分數。
4. **Execute & Update**：把工作外包出去執行，拿回觀測後由編排器檢查品質、判斷要重派還是收尾，再更新到 $s_{t+1}$。

第 3 步的直覺是「加權勝率扣掉成本」：先依這一步需要的技能，把每個 Agent 的勝率按權重加總，再扣掉它在這個模式下的預估成本，分數最高的人出線。寫成公式：

$$
A_t^* = \arg\max_{A \in \mathcal{A}_{\psi_t}} \left[ \sum_{\sigma \in \Sigma_t} w_{t,\sigma} \frac{\alpha_{A,\sigma}}{\alpha_{A,\sigma} + \beta_{A,\sigma}} - \lambda_c \cdot \hat{C}_A(\psi_t) \right]
$$

其中 $\frac{\alpha}{\alpha + \beta}$ 就是前面 Beta 分佈的平均勝率，$\lambda_c$ 是線上推論時的成本權重。

誰負責哪一步、哪些步驟真的要花錢叫外部模型，整理如下（表中把第 4 步拆成「外包執行」和「檢查回傳」兩列，因為只有前者要付錢）：

| 執行步驟 | 負責角色 | 需要呼叫外部專家模型嗎？ |
| --- | --- | --- |
| 1. 讀題、看歷史、選操作模式 | 常駐小編排器（例如 Qwen2.5-3B） | 不需要 |
| 2. 分析需要的技能與權重（`<skill_analysis>`） | 常駐小編排器 | 不需要 |
| 3. 查手冊權衡勝率與成本、挑出 Agent | 常駐小編排器（見下方的實作落差） | 不需要 |
| 4. 執行外包呼叫（例如 `<search>Mixtral: ...</search>`） | 外部專家模型（加上對應工具） | 需要，要打 API 並取回觀測 |
| 5. 檢查回傳品質，決定重派或收尾 | 常駐小編排器 | 不需要（重派才會再回到第 4 步） |

> **公式和實際 Prompt 之間有落差。** 論文正文和演算法虛擬碼（Algorithm 1）把第 3 步寫成一條明確的加權相減公式，看起來像是外部程式解析 `<skill_analysis>` 後精算分數；但附錄 D 的實際 Prompt 與執行紀錄（trace）顯示，系統是直接把各模型的勝率表和成本分級（Cost Tiers）印進 Prompt，讓編排器 LLM 自己在 `<think>` 裡看表權衡、輸出模型名稱。實作上到底是純靠 LLM 讀表近似決策，還是有外部程式介入算分，原文沒有交代；比較可能的情況是用 Prompt 讓編排器去近似這個決策目標。

### 用 FRAMES 的一題走一遍

把上面的步驟放進一個具體情境：「事件 A 發生日到事件 B 發生日之間，精確相隔幾天？」下圖是編排器 Qwen3-8B 處理這類題目的三輪路徑示意，狀態從 $s_0$ 一路推進到最終答案。

![FRAMES 三輪推論路徑：第一輪 search 模式派 Qwen3-32B 查出兩個日期，第二輪觸發模式切換洞察改用 code 模式派 Qwen2.5-Coder-32B 算天數，第三輪 answer 模式彙整輸出答案。](assets/diagrams/diagram-02-desktop.svg)
*圖 3 — FRAMES 多輪線上推論的端對端路徑示意：查兩個事件日期，再寫程式算天數。（來源：本文依論文內容繪製的概念圖。）*

照著圖讀三輪：

1. **第 1 輪，search 模式。** 鎖定工具 WebSearch 與 LocalSearch、三個候選模型；辨識出活躍技能是 `date_lookup`（權重 70%）加上 `entity_lookup`（30%）。Qwen3-32B 在這兩項的勝率都是 100%，成本又最低（每百萬 token 0.8 美元），於是派它查出兩個事件的確切日期，狀態更新為 $s_1$。
2. **第 2 輪，code 模式。** 「已經有兩個日期、要算差幾天」正好觸發前面那條模式切換洞察（ID 4f49b05a：多個日期差就改切 code），鎖定 PythonExec。活躍技能是 `code.math.date_calculation`（100%），Qwen2.5-Coder-32B 在這項的勝率 100%，比 GPT-5（60%）高又更省錢，於是派它在沙盒裡用 `datetime` 算出天數，狀態更新為 $s_2$。
3. **第 3 輪，answer 模式。** 沒有外部工具、六個候選作答模型；依題目難度和成本分流到合適的模型，而不是無腦叫 GPT-5，彙整日期與計算結果後輸出最終答案。

這個例子剛好把手冊三種元件都用上了：模式切換洞察決定第 2 輪要換到 code，技能註冊表提供 `date_lookup`、`date_calculation` 這些技能名稱，Agent 檔案則提供勝率與成本讓編排器比較。

### 論文附錄中的三個真實執行案例

除了上面的示意路徑，論文附錄還列了三個實驗一（編排器 Qwen2.5-3B）的真實執行案例，各自展示一種派工行為。

**案例 1：多輪糾錯（AMC 複數題）。** 題目問：滿足 $z^5 = \bar{z}$ 的複數有幾個？

- 第 1 輪，編排器把需要的技能拆成「指數與對數（70%）」加「有理／線性化簡（30%）」。查表算加權勝率：Mixtral-8x22B 兩項都是 50%，加權後是 50%；Gemma-2-27B 兩項是 0% 與 25%，加權只有 $0.7 \times 0\% + 0.3 \times 25\% = 7.5\%$，所以先派 Mixtral。
- 第 2、3 輪，Mixtral 推出極座標通解 $\theta = k\pi/3$，卻忘了限制 $\theta \in [0, 2\pi)$，誤答「無限多解」。編排器識破計數上的遺漏，升派 Llama-3.1-70B 確認 $k = 0, \ldots, 5$ 共 6 個解，再加上 $z = 0$，最後輸出正確答案 7。

**案例 2：零外部呼叫（AMC 幾何題）。** 題目問 3-4-5 與 5-12-13 兩個直角三角形的外接圓面積比。編排器手上雖然有完整手冊，讀完題卻判斷自己就能解：直角三角形的斜邊就是外接圓直徑，半徑分別是 $5/2$ 和 $13/2$，面積比 $25/169$。它直接略過所有 `<search>` 呼叫，在 `<think>` 裡算完並輸出 `<answer>194</answer>`（$25 + 169 = 194$，題目要的應是最簡分數分子與分母之和）。這說明外部呼叫是「可選而非強制」，簡單題可以省下 100% 的外部 API 成本。

**案例 3：雜訊恢復與交叉驗證（PopQA）。** 題目問「It's Going to Take Some Time」的作曲者是誰。

- 第 1 輪先派便宜的 Qwen2.5-7B，結果對方嚴重幻覺（誤稱這首歌出自音樂劇《婚禮歌手》），還夾雜大量重複廢話。
- 第 2、3 輪，編排器察覺回答不可靠，改派 Llama-3.1-70B；對方指出作品由 Toni Stern 與 Carole King 創作，卻明確表示「不確定她是不是作曲者」。編排器於是再派 Mixtral-8x22B 交叉驗證，第 4 輪才定案輸出 Carole King。

三個案例合起來看，編排器不是只會「查表挑最高分」：它會在答錯時升級、在簡單題時自己來、在答案可疑時找第二個意見。

### 離線產物和線上步驟怎麼對應

最後把整條流程收攏成一張表，看每個離線階段的產物在線上被誰用到：

| 離線做了什麼 | 產出的檔案或知識 | 線上推論怎麼用 |
| --- | --- | --- |
| 第一步：探索與建檔 | 模式切換洞察 $R_\psi$、細粒度技能、Beta 勝率 $(\alpha, \beta)$ 與成本 $\hat{C}_A$ | 線上 Step 1 依洞察決定是否換模式；線上 Step 2 依技能表分配權重；線上 Step 3 查勝率與成本挑 Agent |
| 第二步：統計精煉 | 拆掉過粗技能、合併冗餘技能後的乾淨全域手冊 $H^*$ | 避免重複條目干擾推理，同時當作線上 Step 0 語意檢索 $N_k(q)$ 的大百科 |
| 第三步：帕累托篩選 | 貼合目標編排器能力的專屬基礎子集 $H_{\text{base}}^{(O)}$ | 當作線上常駐底稿，讓小模型不會因為技能太細而判錯 |

## 實驗結果與批判性閱讀

### 評估指標，以及「單價便宜不等於總花費便宜」

實驗一（多輪模型路由）涵蓋 7 個一般與多跳問答（General／Multi-hop QA）資料集，以及數學推理的 MATH 與 AMC23，指標是 **Exact Match（EM，完全命中率，%）**和總推論花費（美分）。實驗二（FRAMES 完整 Agent 編排）由 GPT-5-mini 當裁判判定**準確率（%）**，並統計總系統花費（美元）。

論文特別點出一個實務上很容易忽略的現象：**每個 Token 單價低，不代表總花費低。**總成本是「單價 × 生成長度 × 互動步數」三者相乘。便宜的小模型常因推理能力不足，產出又長又沒用的思考鏈或反覆重試，反而燒掉更多錢。SkillOrchestra 顯式權衡的是整體成本，所以能同時拉高準確率、壓低總帳單。

### 主實驗：又準又省

先看多輪模型路由。Router-R1 與 SkillOrchestra 同樣用 Qwen2.5-3B 當編排器；SkillOrchestra+ 則是同一本手冊換上更強的編排器骨幹（是哪一個骨幹，本文手邊的資訊沒有說明）：

| 場景 | 方法 | 準確率（%） | 總花費 | 解讀 |
| --- | --- | --- | --- | --- |
| 7 個 QA 資料集平均（EM） | Router-R1（PPO） | 41.6 | 51.8 美分 | 98.02% 的呼叫崩潰集中在 Llama-3.1-70B |
| 7 個 QA 資料集平均（EM） | SkillOrchestra | 47.4（+5.8） | 38.4 美分 | 同樣用 Qwen2.5-3B 當編排器，又準又省 |
| 7 個 QA 資料集平均（EM） | SkillOrchestra+ | 51.6（+10.0） | 41.6 美分 | 同一本手冊換上更強的編排器，站上帕累托前緣 |
| MATH／AMC23 | Router-R1 | 55.8／25.0 | 6.5 美分／1.6 美分 | |
| MATH／AMC23 | SkillOrchestra | 73.6／52.5 | 3.6 美分／0.5 美分 | 數學推理大幅領先 |

數學推理的差距特別大，論文用一張長條圖單獨比較 SkillOrchestra 與 Router-R1：

![SkillOrchestra 與 Router-R1 在數學推理上的準確率與推論花費對比，SkillOrchestra 準確率較高、花費約為一半。](img-006)
*圖 4 — 數學推理上 SkillOrchestra 與 Router-R1 的準確率與花費對比。（來源：原始論文 Figure 5。）*

圖說寫的是「準確率最多提升 22.5 個百分點，推論花費降低約 2 倍」。但用上表的數字直接相減，MATH 高 17.8 個百分點、AMC23 高 27.5 個百分點，兩個都不等於 22.5；花費則分別是 Router-R1 的大約 55%（3.6 對 6.5）與 31%（0.5 對 1.6），和「約 2 倍」的量級相符。22.5 這個數字對應的是哪個資料集或哪種平均，手邊的資訊無法確認，引用時最好連同這個落差一起說明。

再看完整 Agent 編排的 FRAMES 基準。論文第一張圖就把兩組實驗的「準確率對花費」畫在一起，左邊是多輪模型路由，右邊是 Agent 編排：

![兩組實驗的準確率對花費散佈圖，SkillOrchestra 與 SkillOrchestra+ 位於帕累托前緣，比所有基準方法更準也更省。](img-001)
*圖 5 — 多輪模型路由（左）與 Agent 編排（右）的效能與成本取捨，SkillOrchestra 位於帕累托前緣。（來源：原始論文 Figure 1。）*

這種圖的讀法是：越往左上角越好（越準、越省）。SkillOrchestra 落在帕累托前緣上（也就是前面說的「沒有別人能同時更準又更省」），代表在它的花費水準下沒有人比它更準。FRAMES 的具體數字如下，對手除了 RL 訓練的 ToolOrchestra，還有直接拿頂級商用模型來當編排器：

| 方法 | 準確率（%） | 總花費（美元） | 解讀 |
| --- | --- | --- | --- |
| ToolOrchestra（GRPO） | 76.3 | 92.7 | search 99.7% 叫 GPT-5-mini，answer 97.9% 叫 GPT-5 |
| GPT-5（單一大模型編排） | 74.6 | 120.4 | 商用大模型硬扛多輪，性價比落後 |
| Claude Opus 4.5 | 77.9 | 758.1 | 成本超過 SkillOrchestra 十倍 |
| Gemini 3 Pro | 78.9 | 1729.3 | 長程多輪的 Token 帳單非常驚人 |
| SkillOrchestra（Qwen3-8B） | 84.3（+8.0） | 72.7（−21.6%） | 全場準確率最高、總花費最低 |

一個 8B 的開源編排器，靠一本手冊在準確率上贏過 Gemini 3 Pro 5.4 個百分點，花費卻只有它的大約 4%（72.7 對 1729.3 美元）。表中的 +8.0 與 −21.6% 都是相對 ToolOrchestra 計算的：$84.3 - 76.3 = 8.0$，$(92.7 - 72.7) / 92.7 \approx 21.6\%$。

### 路由分佈：不再全押同一個模型

光看準確率和花費還不夠，要確認 SkillOrchestra 真的「分工」了，而不是換一個模型崩潰。論文把呼叫分佈和〈跨編排器遷移：同一本手冊，直接換骨幹〉要談的遷移結果畫在同一張圖裡：

![左半是 Router-R1 與 SkillOrchestra 的模型呼叫分佈對比，Router-R1 幾乎全部集中在 Llama-3.1-70B；右半是同一本手冊套到不同編排器骨幹後的準確率提升。](img-007)
*圖 6 — 技能式編排緩解路由崩潰（左），並能遷移到不同編排器（右）。（來源：原始論文 Figure 6。）*

先看左半的分佈。

實驗一（多輪模型路由）的呼叫分佈是：Mixtral-8x22B 44.53%、Qwen2.5-7B 25.99%、Llama-3.1-70B 15.38%，另外有 11.50% 是編排器 Qwen2.5-3B 自己回答，剩下約 2.6% 分散在其他模型。對照 Router-R1 把 98.02% 押在 Llama-3.1-70B，差別一目了然。

實驗二（FRAMES）的分佈更有意思：search 模式 100% 派給最便宜而且夠用的 Qwen3-32B；answer 模式只有 58.4% 動用昂貴的 GPT-5，其餘分流給 GPT-5-mini（10.0%）、Qwen3-32B 和數學專才模型（這兩者各自的比例此處未列出，合計約 31.6%）。

### 跨編排器遷移：同一本手冊，直接換骨幹

這組實驗對應圖 6 的右半，最能說明「把知識外化成文字」的好處。作者把從 Qwen2.5-3B 軌跡學出來的手冊原封不動套到其他編排器骨幹上，完全不重新訓練，在 3 個一般問答資料集上取平均：

| 編排器骨幹 | 沒有手冊 | 掛上手冊 | 增益（百分點） |
| --- | --- | --- | --- |
| Qwen2.5-3B（手冊來源） | 40.7 | 56.1 | +15.4 |
| Qwen2.5-7B | 35.7 | 60.0 | +24.3 |
| Mistral-7B | 36.5 | 59.8 | +23.3 |
| Llama-3.1-8B | 35.5 | 58.0 | +22.5 |
| Mixtral-8x22B | 46.5 | 61.3 | +14.8 |

所有骨幹都大幅進步，而且掛上手冊後的絕對表現大致隨骨幹變強而提高，最強的 Mixtral-8x22B 達到 61.3%。有趣的是，增益最大的不是手冊的來源模型，而是 7B、8B 這幾個沒參與學習的模型（+22.5 到 +24.3），說明手冊記下的派工知識不是只對某個特定模型有效。

### 消融實驗：每個元件各負責什麼

論文 Table 2 在 FRAMES 隨機抽 100 題、編排器用 Qwen3-8B，逐一拿掉元件。表中 HB 指手冊（Handbook），Ref 指精煉（Refinement），Sel 指帕累托篩選（Selection），FG 指細粒度技能（Fine-grained Skills）：

| 消融設定 | 準確率 | 總花費 | 怎麼解讀 |
| --- | --- | --- | --- |
| No HB（完全拿掉手冊） | 71.0% | 122.9 美元 | 沒有結構化指引，編排器亂繞路、狂燒錢又不準 |
| No Ref + Sel（只有探索，沒有精煉和篩選） | 79.0% | 5.5 美元 | 光是粗糙的手冊就省下超過 95% 成本，準確率漲 8 個百分點 |
| No Selection（有探索與精煉，沒有帕累托篩選） | 79.3% | 3.4 美元 | 合併冗餘後最省錢，但粒度沒對齊編排器，準確率卡住 |
| No FG Skills（拿掉細粒度，只留粗技能） | 80.4% | 15.1 美元 | 粒度太粗、派工不夠精準，又貴又掉分 |
| Full System（完整系統） | 85.0% | 9.3 美元 | 效能與成本的最佳平衡 |
*表 1 — 技能手冊各元件的消融實驗（FRAMES 隨機 100 題，編排器 Qwen3-8B）。（來源：原始論文 Table 2。）*

這張表把分工照得很清楚：**探索加精煉負責止血省錢**（122.9 美元降到 3.4 美元），**細粒度技能加帕累托篩選負責把準確率推上去**（79.3% 升到 85.0%）。三個細節值得多看一眼。第一，完整系統其實比 No Selection 貴（9.3 對 3.4 美元），它是用一點成本換 5.7 個百分點的準確率，這正是帕累托目標函數在「獎勵減成本」之間取捨的結果。第二，No FG Skills 掉分看似和前面「小編排器適合粗技能」矛盾，其實不衝突：重點不是一律粗或一律細，而是要先有細粒度的選項，再由帕累托篩選替編排器挑出它消化得了的深度；直接砍掉細粒度，等於拿走篩選能挑的選項。第三，這裡的 85.0% 是隨機 100 題上的成績，和主實驗 FRAMES 的 84.3% 不是同一組題目，不必強求兩者一致。

## 限制與還沒回答的問題

這篇論文最大的價值，是用很低的資料與工程成本證明「把路由策略外化成結構化文字手冊」在實戰上打得贏昂貴的端對端 RL。但要搬進生產環境之前，有四個潛在的干擾因素與限制要想清楚。

**1. 強大模型的蒸餾紅利，以及成本算式的缺口。**離線第二步的反思者明確用了 GPT-5，某種程度上等於把頂尖商用模型的歸納能力蒸餾進了文字手冊，小編排器的進步有一部分可能來自這裡。另外，摘要主打相對 Router-R1 與 ToolOrchestra 省下 700 倍與 300 倍的學習成本，但原文沒有給出這組倍數的計算口徑，例如有沒有計入離線收集多組對照軌跡、以及 GPT-5 反思的 API 費用。

**2. 長程多輪的 Prompt 上下文負擔。**即使經過帕累托篩選瘦身，附錄印出的 FRAMES 系統 Prompt 仍長達 7 到 8 頁。在最多 50 輪的長程互動裡，每一步決策都要重讀這份手冊，會吃掉可觀的輸入上下文並拉長推論延遲；實務部署時很依賴 Prefix Cache 或 KV Cache 這類快取機制來緩解。

**3. 極小樣本的勝率雜訊，以及「良性的集中」。**探索集只抽不到 50 題雖然很省資料，但從附錄 AMC 的檔案可以看到，有些模型的勝率只來自 20 題樣本，細分到單一技能後，合理推斷往往只剩 1 到 2 題作為依據（論文未列出每項技能的樣本數），Beta 估計就容易出現極端的 0% 或 100%（Mixtral 那份檔案裡「Pell-type equations: 100%」和「Constrained pairing/matching: 0%」很可能就是這種情況，這是本文的推測）。另外，FRAMES 的 search 模式 100% 派給 Qwen3-32B，本文認為本質上也是另一種集中，只是剛好集中到最便宜又夠用的選項；這和 RL 的路由崩潰差在結果是好的，但機制上是否真的不同，仍是值得追問的問題。

**4. 高度依賴可評估的軌跡，以及冷啟動成本。**離線的對照探索和帕累托驗證，都仰賴「有明確標準答案、或能自動判定成敗」的軌跡。面對全新領域、剛接入的新工具，或沒有唯一標準答案的開放式生成任務，系統仍需要額外設計離線試跑與可靠的裁判機制，才能完成冷啟動建檔。

除此之外，前文提過的幾個實作細節（Beta 的初始先驗、拆分與合併的門檻、$K$ 值與子圖切分演算法、Confidence 分數怎麼算、第 3 步究竟是程式算分還是 LLM 讀表）也都會影響重現難度。

## 脫離這篇論文也成立的工程原則

即使不打算照抄 SkillOrchestra，下面這幾條在設計多 Agent 生產系統時都直接用得上。

### 把編排知識從模型權重外化成可版控的手冊

面對多模型、多工具的路由需求，不必急著投入昂貴的端對端 RL 微調。把能力需求、各 Agent 的勝率與成本寫成人讀得懂、可以用 Git 版控的結構化文字手冊，不只大幅壓低學習與除錯成本，之後模型池要熱插拔新模型、替換工具或升級編排器骨幹時，也只需要局部更新檔案就能遷移，不用推倒重練。

### 用「操作模式」當第一道閘門縮小搜尋空間

不要讓編排器在「所有模型 × 所有工具」的巨大組合裡硬選。先把單步決策拆成「先選模式、再挑 Agent」，選定模式的瞬間就同時鎖定合法工具、候選模型和專屬技能子集，也替「什麼時候該從查資料切去寫程式」這類跨階段規則找到清楚的存放位置。

### 技能粒度要匹配編排器的能力，採兩層組裝

規則和技能清單不是越細越好，太細反而讓小編排器判錯子技能、派錯人。用驗證集做帕累托篩選，替特定編排器挑出最順手的常駐底稿，遇到長尾冷門題再用語意檢索動態補進 2 到 3 條相關技能，是在準確率、穩定度和 Token 預算之間最務實的折衷。

### 用「成敗軌跡對比＋統計拆併」維護規則庫

團隊靠人工手寫路由 Prompt，久了一定會遇到條目過胖、同義重複的問題。可以借鏡 SkillOrchestra 的資料驅動閉環：用真實執行軌跡中成功與失敗的差異反推能力缺口，再用「同一技能內表現變異太大就拆、不同技能間各模型勝率沒差就合」的統計訊號定期重整，讓路由規則庫跟著線上數據持續演進。

### 搬進產品時的兩個防坑提醒

**冷啟動與小樣本保護。**不要只憑 1 到 2 題樣本，就把某模型在某個細技能的勝率標成 0%（等於永久封殺）或 100%（等於盲目信任）。實務上可以替 Beta 分佈設比較保守的初始先驗（例如 $\alpha_0 = 2, \beta_0 = 2$），並設最小樣本數門檻，樣本不夠時自動退回該模式的整體勝率估計。拿前面 5 題日期計算的例子來算，Agent A 4 勝 1 敗，加上這組先驗後平均勝率變成 $(2 + 4) / (2 + 2 + 4 + 1) = 6/9 \approx 67\%$，比原本的 80% 保守，也比較不會被少數幾題帶著走。

**把「LLM 判技能」和「程式算分」分開。**與其把整張龐大的勝率與價格表塞進 Prompt，讓小編排器自己心算權衡，更推薦讓編排器專心輸出結構化的模式選擇與活躍技能權重（`<skill_analysis>`），再把最後「加權勝率 − $\lambda$ × 成本」的算分與排序交給確定性的外部程式執行。決策更穩定，也能省下大量重複輸入的 Prompt Token。這也剛好補上前面提到的「公式與實際 Prompt 落差」。

## 結論

- **問題**：多輪複合式 AI 系統的派工，靜態路由跟不上狀態變化，RL 編排器又貴、難遷移，還會路由崩潰（Router-R1 98.02% 押在單一模型，ToolOrchestra 在 search 與 answer 模式分別 99.7%、97.9% 押在單一模型）。
- **做法**：先選模式再選 Agent；從不到 50 題的成敗對照軌跡離線學出三元件的技能手冊（模式切換洞察、技能註冊表、Agent 檔案），用統計拆併精煉，再用帕累托篩選挑出貼合編排器能力的粒度；線上兩層組裝、每輪四步查表派工。
- **成果**：FRAMES 上 84.3% 準確率、72.7 美元總花費，同時贏過 ToolOrchestra 與 GPT-5、Claude Opus 4.5、Gemini 3 Pro；同一本手冊不重訓就讓其他骨幹提升 14.8 到 24.3 個百分點；路由分佈明顯分散。
- **要留意**：GPT-5 反思者的蒸餾紅利與成本倍數的口徑、長 Prompt 的上下文負擔、極小樣本的勝率雜訊，以及對可自動判定成敗之軌跡的依賴。
- **最值得帶走的一句話**：路由知識可以是一份可讀、可版控、可遷移的文件，而且它的粒度要配合讀它的那個模型。

```figure-map
[
  {"id": "img-004", "references_manifest_caption": "Figure 4: Example instantiation of a learned Skill Handbook. The handbook decouples capability requirements from agent identity through three components: (left) mode-level routing insights, (middle) a hierarchical registry of reusable skills, and (right) agent profiles encoding skill-specific competence estimates and execution cost statistics.", "why_used": "在拆解三種元件之前，先讓讀者看到一本學好的手冊全貌。", "agent_match_hint": "三欄並排的手冊實例：左欄模式切換洞察、中欄階層式技能目錄、右欄 Agent 檔案。"},
  {"id": "img-006", "references_manifest_caption": "Figure 5: Performance and cost comparison: SkillOrches- tra vs. Router-R1. SkillOrchestra achieves up to a 22.5 percentage-point improvement in accuracy while reducing inference cost by ∼2.0×.", "why_used": "支撐數學推理上大幅勝過 Router-R1 且花費約減半的段落，並點出 22.5 與表中差值的落差。", "agent_match_hint": "SkillOrchestra 與 Router-R1 的準確率與成本對比長條圖。"},
  {"id": "img-001", "references_manifest_caption": "Figure 1: Performance-cost tradoffs in multi-turn model routing (left) and agent orchestration (right). SkillOrchestra and SkillOrchestra+ lie on the Pareto frontier, with higher accuracy at lower cost than all baselines.", "why_used": "說明帕累托前緣的讀法，並帶出 FRAMES 主實驗數字。", "agent_match_hint": "左右兩張準確率對成本的散佈圖，SkillOrchestra 在左上角前緣。"},
  {"id": "img-007", "references_manifest_caption": "Figure 6: Skill-based orchestration mitigates routing collapse and generalizes across orchestrators. (Left) Router-R1 collapses to a single large model (98% Llama3.1-70B), while SkillOrchestra distributes calls according to capability differences. (right) A Skill Handbook learned from Qwen2.5-3B transfers across orchestrator backbones without retraining, consistently improving performance and achieving larger gains with stronger backbones.", "why_used": "支撐路由分佈不再崩潰與跨編排器遷移兩段。", "agent_match_hint": "左半為模型呼叫分佈對比，右半為不同編排器掛手冊前後的準確率。"}
]
```
