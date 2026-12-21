# Agent 自我演化與盲測驗收閘門（跨論文綜述） — Wiki Sources（事實錨點完整彙整）

> 本檔案由根目錄 `synthesize` skill 直接從 `datasciocean-concept-wiki` (`origin/main`) 萃取，所有實驗數字、因果與限定條件皆為原卡精確事實錨點，嚴禁捏造額外數據。


---

## Concept Card: `propose-validate-reject-evolution-loop`

---
id: propose-validate-reject-evolution-loop
title: 最值得帶走的離線改進迴圈是「提案、獨立驗證集把關、被拒記錄回灌」，不依賴圖、可套在任何可編輯文字資產上；但落地要提防爬山法卡局、驗證集太小收雜訊、約束只寫在 prompt 等三個限制
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: procedural-graphs
    article_title: "把流程畫成圖，AI Agent 就不會迷路？Procedural Graphs 解析"
    url: https://datasciocean.com/paper-intro/procedural-graphs/
    sections:
      - agent 做長任務，為什麼會迷路？
      - 圖由什麼組成
      - 離線演化：讓 LLM 改圖，驗證集把關
      - refiner 怎麼提出修改
      - 驗證閘門：決定改圖會不會越改越糟
      - 拒絕記憶：記下被丟的修改
      - 改進迴圈：提案、獨立驗證、被拒回灌
      - 使用時要記得的限制
      - 怎麼選閘門
      - refiner 的輸入與被拒絕的歷史
    first_appearance: true
parent: null
related:
  - pg-structure-and-inference
  - pg-local-subgraph-vs-full-graph
  - pg-results-and-expert-graph-collapse
  - evoontology-evolution-loop-gate-first
  - skillopt-blind-acceptance-gate
  - subagent-fold-eval-gated-migration
  - clm-text-steering-and-skill-evolution
  - harness-tuning-controlled-experiment
  - selfindex-validation-gate
  - ctx2skill-cross-time-replay
  - rrsi-proposal-acceptance-guardrails
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: blog 認為 Procedural Graphs 最值得帶走的不是圖，而是它的改進迴圈——「提案、獨立驗證集把關、被拒記錄回灌」：讓 LLM 提出對文字資產（prompt、規則、skill、圖）的修改，用沒看過的資料量化新舊版本、沒變差才採用，被拒的記下來下次提案時一併給它看；這個做法與圖無關，任何可編輯的文字資產都能套
    source_quotes:
      - "我自己覺得最值得帶走的不是圖，而是它的改進迴圈：提案、用獨立驗證集把關、把被拒的記錄回灌給提案者。這個迴圈可以套在任何可編輯的文字資產上"
      - "讓 LLM 提出對某份文字資產（prompt、規則、skill、圖）的修改，用一組它沒看過的資料量化新舊版本，沒變差才採用，被拒的記下來，下一次提案時一併給它看。這個做法與圖無關，任何可編輯的文字資產都能套。"
    anchor_type: 部落格判斷
    qualifiers:
      - text: 套用到自己的資產時，要留意三個限制：爬山法走不出需要先變差才能到達的設計、驗證集太小時閘門收的多半是雜訊、只寫在 prompt 而驗證器不檢查的約束等於沒有約束
        source_quote: "爬山法走不出需要先變差才能到達的設計。驗證集太小時，閘門收的多半是雜訊。只寫在 prompt、驗證器不檢查的約束等於沒有約束"
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這個迴圈出自 Google 論文 Procedural Graphs（PG）的離線演化階段：先用目前保留的圖讓 solver（負責選動作的 LLM）在訓練題上跑一批並留下軌跡與分數，refiner（專門改圖、與 solver 同底層模型的 LLM）讀軌跡提出修改清單套用到圖的副本，經結構檢查與獨立驗證集把關，不比舊圖差才採用，被拒的寫進拒絕記憶（H_rejected）供下一輪 refiner 參考
    source_quotes:
      - "這篇整理 Google 的論文 *Procedural Graphs: Self-Evolving Execution Structures for LLM Agents*（arXiv 2609.09153v1，2026 年九月）。"
      - "同一個模型、同一個 solver（負責選動作的那個 LLM）"
      - "離線的部分是這樣：先讓 solver 在訓練題上跑一批，留下成功與失敗的軌跡；refiner（專門改圖的 LLM，與 solver 同一個底層模型）讀軌跡，輸出一份修改清單，套用到圖的副本得到候選圖；候選圖在獨立驗證集上不比目前的圖差才採用，被拒的記下來（這份記錄叫拒絕記憶），下一輪給 refiner 看（Section 3.3、Algorithm 1）。"
      - "做結構檢查，沒過就丟，不跑驗證。"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: mechanism
    text: refiner 不是重畫一張新圖，而是輸出包含 Add（補節點或邊）與 Delete（刪節點或邊）兩種操作的修改清單 ΔG_k，套用到上一輪保留的圖 G_{k-1} 副本得到候選圖；要改邊的屬性，就是刪掉再用新屬性加回去
    source_quotes:
      - "refiner 不是重畫一張新圖，而是開一張修改清單，套用到圖的副本上，得到候選圖。"
      - "G_k^{cand} = G_{k-1} \\oplus \\Delta G_k"
      - "修改只有兩種：Add（補節點或邊，例如補一個驗證步驟）與 Delete（刪掉老是把軌跡帶進失敗的節點或邊）。要改邊的屬性，就是刪掉再用新屬性加回去。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    importance: 3
    status: normal

  - id: c4
    role: mechanism
    text: 結構檢查只看三件事：邊的端點必須存在、節點與關係型別合法、每個節點都有路徑走得到終點節點（沒有往外邊的節點才算終點），沒通過的候選直接丟掉、不跑驗證
    source_quotes:
      - "做結構檢查，沒過就丟，不跑驗證。"
      - "結構檢查（Appendix B.6）只看三件事：邊的端點必須存在、節點與關係型別合法、每個節點都有路徑走得到終點節點（沒有往外邊的節點才算終點）。沒通過的候選直接丟掉。"
    anchor_type: 設計參數
    qualifiers:
      - text: 結構檢查有一個漏洞：refiner prompt 要求 ACTION 節點必須是真實的工具名，但驗證器不檢查這點，只靠 prompt 約束，只能靠下一步的驗證分數擋
        source_quote: "refiner prompt 要求 ACTION 節點必須是真實的工具名，但驗證器不檢查這點，只靠 prompt 約束。refiner 若編出不存在的工具節點，結構檢查擋不住，只能靠下一步的驗證分數擋。"
    importance: 4
    status: normal

  - id: c5
    role: mechanism
    text: 驗證閘門在獨立驗證集 D_val（和訓練批、測試集分開）上計算候選圖平均分 S_val(G_k^cand)，採用規則是 S_val(G_k^cand) ≥ S_val(G_{k-1})（持平也收，舊圖分數快取不重跑），否則留著舊圖；需要獨立驗證集是因為 refiner 看過訓練軌跡才提修改，在訓練批有效不代表真的有效
    source_quotes:
      - "S_{val}(G) = \\frac{1}{|D_{val}|} \\sum_{(q,y) \\in D_{val}} S\\big(f_{solver}(q \\mid G),\\, y\\big)"
      - "G_k = \\begin{cases} G_k^{cand}, & S_{val}(G_k^{cand}) \\ge S_{val}(G_{k-1}) \\\\ G_{k-1}, & \\text{otherwise} \\end{cases}"
      - "\\( D_{val} \\)：驗證集，和訓練批、測試集都分開。"
      - "比較用的是 \\( \\ge \\)，持平也收。舊圖的分數是快取的，不重跑。"
      - "為什麼要獨立的驗證集？因為 refiner 是看過訓練軌跡才提出修改的，在訓練批上有效，不代表真的有效。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    qualifiers:
      - text: 持平也收且驗證集太小時，雜訊也可能把圖往前推
        source_quote: "持平也收，所以雜訊也可能把圖往前推。"
    importance: 5
    status: normal

  - id: c6
    role: mechanism
    text: 被拒的候選會寫進拒絕記憶 H_rejected 當作下一輪 refiner 的負面證據，圖不變，下一輪用同一張圖在下一批訓練題上重跑，迴圈固定跑 K 輪、不會因被拒提早停止；存進去的訓練軌跡是用被拒前的舊圖 G_{k-1} 跑出來的，候選圖在驗證集跑出的軌跡不存、只留分數
    source_quotes:
      - "被拒的修改不會憑空消失。下一輪 refiner 提修改時，除了目前的圖和新一批軌跡，還會看到被拒過的候選，當作「別再提這種」的提醒。"
      - "被拒之後的處理很單純：圖不變，記一筆，下一輪用同一張圖在下一批訓練題上重跑，再讓 refiner 重新提修改。迴圈固定跑 \\( K \\) 輪，不會因為被拒而提早停止。"
      - "要注意的是，存進去的軌跡是用被拒之前的那張圖 \\( G_{k-1} \\) 跑出來的，refiner 就是看了這批軌跡才提出那份被拒的修改；候選圖本身在驗證集上跑出的軌跡不會存，只留下分數。所以記錄的是「當初為什麼這樣改」的證據。"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 定義
    qualifiers:
      - text: 真正餵給 refiner 的是 H_rejected 的哪一部分，論文有兩種說法沒有判定（Section 3.3 說整筆都進，Appendix B.6 說 SerializeRejections 只交候選圖加驗證分數或結構錯誤診斷）
        source_quote: "真正餵給 refiner 的是哪一部分？論文有兩種說法，沒有判定：…Section 3.3 Step 4 | 整筆都進 \\( H_{rejected} \\)，refiner 收到 \\( H_{rejected} \\)…Appendix B.6 | SerializeRejections 只交「候選圖加驗證分數（或結構錯誤診斷）」，訓練軌跡留在記錄裡，沒提 \\( \\Delta G \\)"
      - text: H_rejected 本身沒有上限、摘要或淘汰機制，演算法裡只有 append、從不清空（論文有限制長度的只有訓練軌跡 C_k）
        source_quote: "論文有限制長度的只有訓練軌跡 \\( C_k \\)（超過 \\( L_{max} \\) 就砍開頭，\\( L_{max} \\) 的數值論文沒給）；\\( H_{rejected} \\) 本身沒有上限、摘要或淘汰機制，演算法裡只有 append，從不清空。"
    importance: 6
    status: normal

  - id: c7
    role: anchor
    text: 在 EnterpriseArena（財務模擬環境，撐滿 132 個月不破產）用 Gemini 3.5 Flash 做的十輪自我演化中，驗證存活率（分母 20 個 episode，1 個等於 5 個百分點）從起始空圖 0.0% 一路只升不降到 R8 與 R9 的 90.0%，期間 R3、R4、R6 驗證較低被丟，R5 結構檢查沒過被丟，R7（80.0%）與 R9（90.0%）持平被收，R10 訓練 90.0% 但驗證 85.0% 被擋下
    source_quotes:
      - "EnterpriseArena，一個財務模擬環境，agent 扮演 CFO（財務長）管理公司現金，目標是撐滿 132 個月不破產。"
      - "表 2 是 Appendix E 的 Table 11，在 EnterpriseArena 上用 Gemini 3.5 Flash 做的自我演化。…分母是驗證集的 20 個 episode（一次完整的模擬），1 個 episode 等於 5 個百分點；存活率指撐滿 132 個月沒破產的比例。"
      - "R1 | 45.0%（9/20） | 0.0%（起始空圖） | 收 | R1"
      - "R2 | 80.0%（16/20） | 45.0% | 收 | R2"
      - "R5 | 結構檢查沒過，沒跑驗證 | 80.0% | 丟 | R2"
      - "R7 | 80.0%（16/20） | 80.0% | 持平，收 | R7"
      - "R8 | 90.0%（18/20） | 80.0% | 收 | R8"
      - "R9 | 90.0%（18/20） | 90.0% | 持平，收 | R9"
      - "R10 的訓練存活率是 90.0%，驗證只有 85.0%，被擋下的就是只在訓練批上有效的改動（Appendix E.2）。"
    anchor_type: 實驗結果
    comparison_target: 前一輪保留圖的驗證存活率（起始空圖 0.0% 至 R9 90.0%）
    qualifiers:
      - text: 論文沒寫這個實驗的 S_val 用哪個指標，是 blog 依表 2 決策推測閘門實際看的是存活率
        source_quote: "論文沒寫這個實驗的 \\( S_{val} \\) 用哪個指標。但表 2 的決策只對得上存活率。這是我的推測：閘門實際看的是存活率。"
      - text: 驗證集只有 20 個 episode，差 1 個就是 5 個百分點；論文自己說一次接受或拒絕只差一兩個 episode，只能當搜尋過程記錄，不能當統計顯著性檢定
        source_quote: "20 個 episode 差 1 個就是 5 個百分點。論文自己也說，一次接受或拒絕只差一兩個 episode，只能當作搜尋過程的記錄，不能當作統計上的顯著性檢定（Section 5.4）。"
    figures:
      - file: figures/procedural-graphs/table11.png
        article: procedural-graphs
        src: table11.png
        caption: 表 2 — 十輪自我演化的逐輪指標（Gemini 3.5 Flash，EnterpriseArena）。（來源：原始論文 Table 11。）
        sha256: 659e32f71647d2cc0a3e27289c857d702a4f59c5e437963f22f11e92b383977b
    importance: 7
    status: normal

  - id: c8
    role: evidence
    text: EnterpriseArena 的 R3 是獨立驗證集把關並丟棄修改的實例：R3 把觸發募資的現金門檻調低，在訓練種子上有效，在驗證集上卻造成過早稀釋與現金不足，驗證存活率從 80.0% 掉到 65.0% 而被丟
    source_quotes:
      - "再看 Appendix E.2 的一輪：R3 把觸發募資的現金門檻調低，在訓練種子（可以理解成模擬的隨機起點）上有效，在驗證集上卻造成過早稀釋與現金不足，驗證存活率從 80.0% 掉到 65.0%，被丟。"
    anchor_type: 實驗結果
    comparison_target: 目前保留圖 R2 的驗證存活率 80.0%
    qualifiers:
      - text: 使用 Gemini 3.5 Flash，EnterpriseArena 驗證集共 20 個 episode
        source_quote: "表 2 是 Appendix E 的 Table 11，在 EnterpriseArena 上用 Gemini 3.5 Flash 做的自我演化。…分母是驗證集的 20 個 episode"
    figures:
      - file: figures/procedural-graphs/table11.png
        article: procedural-graphs
        src: table11.png
        caption: 表 2 — 十輪自我演化的逐輪指標（Gemini 3.5 Flash，EnterpriseArena）。（來源：原始論文 Table 11。）
        sha256: 659e32f71647d2cc0a3e27289c857d702a4f59c5e437963f22f11e92b383977b
    importance: 8
    status: normal

  - id: c9
    role: evaluation
    text: 限制一（一般知識類比，非論文內容）：只接受不比現在差的改動就是爬山法，分數只升不降，但也走不出需要先變差才能到達的更好設計
    source_quotes:
      - "這整套機制就是爬山法（每一步只往更高處走，不回頭下坡）：只接受不比現在差的改動，所以分數只升不降，但也走不出需要先變差才能到達的更好設計。"
      - "爬山法走不出需要先變差才能到達的設計。"
    anchor_type: 背景說明
    importance: 9
    status: normal

  - id: c10
    role: evaluation
    text: 限制二：驗證集太小時，接受與拒絕大半是雜訊（例如 20 個 episode 差 1 個就是 5 個百分點），加上持平也收，雜訊也可能把資產往前推
    source_quotes:
      - "驗證集太小時，接受與拒絕大半是雜訊。20 個 episode 差 1 個就是 5 個百分點。…持平也收，所以雜訊也可能把圖往前推。"
      - "驗證集太小時，閘門收的多半是雜訊。"
    anchor_type: 部落格判斷
    comparison_target: 驗證集共 20 個 episode 中 1 個 episode 佔總體的比例（5 個百分點）
    importance: 10
    status: normal

  - id: c11
    role: evaluation
    text: 限制三：只寫在 prompt、驗證器不檢查的約束等於沒有約束（例如 refiner prompt 要求 ACTION 節點必須是真實工具名，但結構驗證器不查）；套用到自己的資產時，最先該檢查的是驗證集夠不夠大，以及約束有沒有被程式檢查
    source_quotes:
      - "只寫在 prompt、驗證器不檢查的約束等於沒有約束（refiner 編出不存在的工具節點，就是例子）。"
      - "套用到自己的資產時，最先該檢查的是驗證集夠不夠大，以及約束有沒有被程式檢查。"
    anchor_type: 部落格判斷
    importance: 11
    status: normal

  - id: c12
    role: evaluation
    text: 選閘門的一般知識建議（非論文內容）：先用貪心閘門（只接受不比現在差的版本）；只有驗證分數連續多輪不動、而且驗證資料夠大時，才考慮能接受較差版本、或同時保留多個候選的做法
    source_quotes:
      - "這是一般知識，不是論文內容：先用這種貪心（只接受不比現在差的版本）閘門；只有驗證分數連續多輪不動、而且驗證資料夠大時，才考慮能接受較差版本、或同時保留多個候選的做法。"
    anchor_type: 背景說明
    importance: 12
    status: normal
```


---

## Concept Card: `skillopt-blind-acceptance-gate`

---
id: skillopt-blind-acceptance-gate
title: 候選修改要在優化器從沒看過的切分上「嚴格高於」現狀才收，平手也丟棄：不讓同一方既當球員又當裁判
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: skillopt
  article_title: "SkillOpt：把 AI Agent 的技能文件當成可訓練的權重來優化，不用碰模型本身"
  url: https://datasciocean.com/paper-intro/skillopt/
  sections:
  - 兩個模型，各司其職
  - 目標模型（M）
  - 優化器模型（O）
  - 資料隔離與嚴格的接受規則
  - 真正做出決定的守門員
  - 驗證守門機制真的挑得出贏家嗎？
  - 評分函式的瓶頸
  - 優化器強度：一定要前沿等級嗎？
  first_appearance: true
parent: null
related:
  - skillopt-overview
  - skillopt-bounded-edit-budget
  - skillopt-epoch-level-control
  - clm-text-steering-and-skill-evolution
  - subagent-fold-eval-gated-migration
  - evoontology-evolution-loop-gate-first
  - propose-validate-reject-evolution-loop
  - skill-granularity-match-orchestrator
  - selfindex-validation-gate
  - rrsi-proposal-acceptance-guardrails
  - adaptive-data-reuse-winners-curse
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: SkillOpt 整套設計裡最重要的工程紀律是資料隔離：優化器只能看到訓練集 D_tr 的執行軌跡，候選技能必須在它完全看不到的 D_sel 上，平均分數嚴格大於目前技能才被接受，平手不算
  source_quotes:
  - SkillOpt 整套設計裡最重要的一項工程紀律，就是資料隔離
  - 優化器模型永遠只能看到來自 \( D_{tr} \) 的執行軌跡——那是它取得「該改什麼」證據的地方。但它完全看不到 \( D_{sel} \)。任何一份在訓練期間產生的候選技能，都必須獨立地拿到 \( D_{sel} \) 上打分，而接受的規則非常嚴格：新技能的平均分數必須**嚴格大於**目前技能的分數，平手不算。
  anchor_type: 部落格判斷
  qualifiers:
  - text: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個便宜、可靠、自動化的評分方式
    source_quote: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個**便宜、可靠、自動化的評分方式**
  importance: 1
  status: normal
- id: c2
  role: context
  text: SkillOpt 把責任拆分給兩個獨立的模型，而不是要求同一個模型既要完成任務、又要幫自己的作業打分：凍結的目標模型負責實際執行工作，優化器模型只在離線訓練階段讀取目標模型的執行軌跡與分數，針對技能文件提出具體的修改建議
  source_quotes:
  - SkillOpt 把責任拆分給兩個獨立的模型，而不是要求同一個模型既要完成任務、又要幫自己的作業打分。
  - 目標模型是實際執行工作的那一方——回答問題、呼叫工具、寫程式碼
  - 它的權重與原生的 system prompt 在整個訓練過程中都保持凍結
  - 優化器模型完全不碰任務本身。它通常是一個能力更強的「前沿(frontier)」模型，而且只在離線訓練階段運作。它的工作是讀取目標模型的執行軌跡與分數，然後針對技能文件提出具體的修改建議
  anchor_type: 背景說明
  qualifiers:
  - text: 優化器也可以降級成跟目標模型一樣的模型，也就是目標模型自己優化自己
    source_quote: 即使把「教練」降級成跟目標模型一樣(規模小得多)的模型——也就是目標模型自己優化自己——有界更新加上驗證守門這套機制，依然足以挽回相較於前沿等級優化器所取得收益的 56% 到 74%。
  importance: 2
  status: normal
- id: c3
  role: context
  text: 資料切分直接借用自標準的機器學習實務：訓練集 D_tr、選擇／驗證集 D_sel，以及保留的測試集 D_test
  source_quotes:
  - 這個做法直接借用自標準的機器學習實務：訓練集(\( D_{tr} \))、選擇／驗證集(\( D_{sel} \))，以及保留的測試集(\( D_{test} \))。
  anchor_type: 背景說明
  importance: 3
  status: normal
- id: c4
  role: mechanism
  text: 套用修改後產生的候選技能並不會因為看起來合理就被信任，它必須靠著在優化器從未看過的 D_sel 上被盲測打分來爭取通過；只有分數嚴格大於目前技能，這個候選才會被寫入硬碟，成為新的目前技能
  source_quotes:
  - 並不會因為看起來合理就被信任——它必須靠著在 \( D_{sel} \) 上被盲測打分來爭取通過，而 \( D_{sel} \) 正是優化器從未看過的那個切分。只有當 \( \text{score}(\tilde{s}) \) **嚴格大於**目前技能的分數，這個候選才會被寫入硬碟，成為新的目前技能
  anchor_type: 設計參數
  qualifiers:
  - text: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個便宜、可靠、自動化的評分方式
    source_quote: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個**便宜、可靠、自動化的評分方式**
  importance: 4
  status: normal
- id: c5
  role: mechanism
  text: 候選技能的分數平手或下降，整個步驟都會被丟棄，先前的技能維持不變
  source_quotes:
  - 平手或分數下降，則整個步驟都會被丟棄，先前的技能維持不變。
  anchor_type: 設計參數
  importance: 5
  status: normal
- id: c6
  role: evaluation
  text: blog 認為「嚴格大於」的門檻，堵住了迭代式提示詞編輯最常見的失敗模式：一連串各自看起來都很合理的修改，累加起來卻只是增加了雜訊或讓文件膨脹，並沒有真正帶來幫助
  source_quotes:
  - 這條「嚴格大於」的門檻，堵住了迭代式提示詞編輯最常見的失敗模式——一連串各自看起來都很合理的修改，累加起來卻只是增加了雜訊或讓文件膨脹，並沒有真正帶來幫助。
  anchor_type: 部落格判斷
  importance: 6
  status: normal
- id: c7
  role: mechanism
  text: 被拒絕的步驟，連同它試圖修復的失敗模式、以及分數下降了多少，會被記錄進一個短期的被拒修改緩衝區；這份歷史紀錄會注入到下一個步驟的分析師與排序器呼叫裡，內容大致是「我們已經試過這個做法，而且它傷害了驗證分數——別再提出一樣的建議了」
  source_quotes:
  - 被拒絕的修改並不會就此浪費。任何一個被拒絕的步驟，連同它試圖修復的失敗模式、以及分數下降了多少，都會被記錄進一個短期的**被拒修改緩衝區**。這份歷史紀錄會被當成上下文，注入到**下一個**步驟的分析師與排序器呼叫裡，內容大致是：「我們已經試過這個做法，而且它傷害了驗證分數——別再提出一樣的建議了。」
  anchor_type: 設計參數
  importance: 7
  status: normal
- id: c8
  role: evaluation
  text: blog 認為被拒修改緩衝區是一個很小的機制，但它能阻止優化器一步一步重複嘗試同一個壞主意
  source_quotes:
  - 這是一個很小的機制，但它能阻止優化器一步一步重複嘗試同一個壞主意。
  anchor_type: 部落格判斷
  importance: 8
  status: normal
- id: c9
  role: mechanism
  text: 優化器提出的修改是透過精確字串比對套用的，LLM 偶爾會產生幻覺，提出一個並沒有逐字出現在文件裡的目標字串；這種修改會被標記為 skip 並記錄在日誌，不會讓整條管線崩潰，同一批次裡其他不受影響的修改仍會照常套用
  source_quotes:
  - 優化器提出的修改，是透過精確字串比對套用到技能文件上的，而 LLM 偶爾確實會產生幻覺，提出一個並沒有真的逐字出現在文件裡的目標字串。發生這種情況時，那一項修改會被標記為 `skip`，記錄在 `edit_apply_report.json` 這份日誌裡，而不會讓整條管線崩潰，同一批次裡其他不受影響的修改仍會照常套用。
  anchor_type: 設計參數
  importance: 10
  status: normal
- id: c10
  role: evidence
  text: 在三個基準測試上，驗證集分數的最高點跟測試集分數的最高點高度重合
  source_quotes:
  - 這種選擇性，還可以從另一個角度得到驗證：驗證集挑出來的 checkpoint，是不是真的跟未見過測試集上表現最好的那個 checkpoint 一致。
  - 在這三個基準測試上，驗證集分數(橘線)的最高點，跟測試集分數(綠線)的最高點高度重合。
  anchor_type: 實驗結果
  comparison_target: 測試集分數的最高點（未見過的測試集上表現最好的 checkpoint）
  qualifiers:
  - text: 只在三個基準測試上觀察到
    source_quote: 在這三個基準測試上，驗證集分數(橘線)的最高點，跟測試集分數(綠線)的最高點高度重合。
  importance: 9
  status: normal
- id: c11
  role: evaluation
  text: blog 認為驗證集與測試集最高點高度重合在統計上是一個很好的訊號：驗證守門機制真正挑出來的，是泛化能力最好的版本，而不是恰好在訓練批次上表現亮眼、但換個題目就現形的過擬合版本
  source_quotes:
  - 這在統計上是一個很好的訊號：代表驗證守門機制真正挑出來的，是泛化能力最好的版本，而不是恰好在訓練批次上表現亮眼、但換個題目就現形的過擬合版本。
  anchor_type: 部落格判斷
  qualifiers:
  - text: 只在三個基準測試上觀察到
    source_quote: 在這三個基準測試上，驗證集分數(橘線)的最高點，跟測試集分數(綠線)的最高點高度重合。
  importance: 11
  status: normal
- id: c12
  role: evaluation
  text: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個便宜、可靠、自動化的評分方式；對於有可驗證答案的任務（通過測試與否的程式碼、符合目標與否的試算表轉換），這是一個合理的假設
  source_quotes:
  - 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個**便宜、可靠、自動化的評分方式**。對於有可驗證答案的任務——通過測試與否的程式碼、符合目標與否的試算表轉換——這是一個合理的假設。
  anchor_type: 部落格判斷
  importance: 12
  status: normal
- id: c13
  role: evaluation
  text: 對於開放式、主觀性高的任務（創意寫作、開放式的客服對話），要打造一個好到足以做為守門依據的評分器，老實說可能需要引入 LLM-as-judge 這類機制，而這又把這整套管線原本想避開的成本與雜訊給帶了回來
  source_quotes:
  - 但對於開放式、主觀性高的任務(創意寫作、開放式的客服對話)，要打造一個好到足以做為守門依據的評分器，老實說可能需要引入 LLM-as-judge 這類機制，而這又把這整套管線原本想避開的成本與雜訊給帶了回來。
  anchor_type: 部落格判斷
  qualifiers:
  - text: 「可能需要」引入 LLM-as-judge，是 blog 的推測語氣，不是確定的結論
    source_quote: 老實說可能需要引入 LLM-as-judge 這類機制
  importance: 13
  status: normal
```


---

## Concept Card: `skillopt-overview`

---
id: skillopt-overview
title: 把凍結模型的技能文件當成可訓練的權重，用深度學習優化器的紀律來更新：學習只發生在一份文字檔，部署成本幾乎為零
type_hint: 方法概覽
context_type: bound_to_source
sources:
- article: skillopt
  article_title: "SkillOpt：把 AI Agent 的技能文件當成可訓練的權重來優化，不用碰模型本身"
  url: https://datasciocean.com/paper-intro/skillopt/
  sections:
  - 兩個模型，各司其職
  - 目標模型（M）
  - 優化器模型（O）
  - 技能檔案本身
  - 整套系統的深度學習類比
  - 餘弦衰減的預算
  - 排序哪些修改能過關
  - 每個 Epoch 結束時的宏觀調控
  - 真正做出決定的守門員
  - 這一切真的有效嗎？
  - 52 個組合的主要結果
  - 最終產物有多便宜？
  - 真的能泛化嗎？遷移實驗
  - 優化器強度：一定要前沿等級嗎？
  - 評分函式的瓶頸
  - Token 的經濟帳
  - 單一檔案終究撐不住規模
  - 總結
  first_appearance: true
parent: null
related:
  - skillopt-batch-evidence-minibatch
  - skillopt-bounded-edit-budget
  - skillopt-blind-acceptance-gate
  - skillopt-epoch-level-control
  - clm-text-steering-and-skill-evolution
  - skillzip-typed-contract-coverage-constraint
  - skillzip-zip-on-write-prevent-redundancy
  - skillorchestra-skill-handbook
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: blog 總結 SkillOpt 真正主張的，是一種思維上的轉變：提示詞/技能的迭代，不該是黑盒子式的試錯，而應該是一套真正的優化管線，擁有深度學習領域早已視為理所當然的紀律——用成批的證據取代單一的軼事、用有界的步伐取代不受約束的重寫、用真正盲測的驗證切分取代憑感覺判斷，再加上一個較長時程的機制，防止短期的補丁侵蝕掉先前學到的教訓
  source_quotes:
  - SkillOpt 真正在主張的，是一種思維上的轉變：提示詞/技能的迭代，不該是一個黑盒子式的試錯過程，而應該是一套真正的優化管線，擁有深度學習領域早已視為理所當然的那些紀律——用成批的證據取代單一的軼事、用有界的步伐取代不受約束的重寫、用真正盲測的驗證切分取代憑感覺判斷「這個修改看起來有幫助」，再加上一個較長時程的機制，防止短期的補丁侵蝕掉先前學到的教訓
  anchor_type: 部落格判斷
  qualifiers:
  - text: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個便宜、可靠、自動化的評分方式
    source_quote: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個**便宜、可靠、自動化的評分方式**
  - text: 對於開放式、主觀性高的任務，要打造一個好到足以做為守門依據的評分器，可能需要引入 LLM-as-judge 這類機制，而這又把管線原本想避開的成本與雜訊帶了回來
    source_quote: 但對於開放式、主觀性高的任務(創意寫作、開放式的客服對話)，要打造一個好到足以做為守門依據的評分器，老實說可能需要引入 LLM-as-judge 這類機制，而這又把這整套管線原本想避開的成本與雜訊給帶了回來。
  importance: 1
  status: normal
- id: c2
  role: context
  text: SkillOpt 把責任拆分給兩個獨立的模型。目標模型是實際執行工作的那一方（回答問題、呼叫工具、寫程式碼）；它的權重與原生的 system prompt 在整個訓練過程中都保持凍結，唯一會隨著每一輪跑分而改變的，是被塞進它工作區、或附加在前面的技能文件
  source_quotes:
  - SkillOpt 把責任拆分給兩個獨立的模型，而不是要求同一個模型既要完成任務、又要幫自己的作業打分。
  - 目標模型是實際執行工作的那一方——回答問題、呼叫工具、寫程式碼
  - 它的權重與原生的 system prompt 在整個訓練過程中都保持凍結。對它來說唯一會隨著每一輪跑分而改變的，是被塞進它工作區、或附加在前面的技能文件
  anchor_type: 背景說明
  qualifiers:
  - text: 優化器也可以降級成跟目標模型一樣的模型，也就是目標模型自己優化自己
    source_quote: 即使把「教練」降級成跟目標模型一樣(規模小得多)的模型——也就是目標模型自己優化自己——有界更新加上驗證守門這套機制，依然足以挽回相較於前沿等級優化器所取得收益的 56% 到 74%。
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 優化器模型完全不碰任務本身。它通常是一個能力更強的「前沿(frontier)」模型，而且只在離線訓練階段運作；它的工作是讀取目標模型的執行軌跡與分數，然後針對技能文件提出具體的修改建議
  source_quotes:
  - 優化器模型完全不碰任務本身。它通常是一個能力更強的「前沿(frontier)」模型，而且只在離線訓練階段運作。它的工作是讀取目標模型的執行軌跡與分數，然後針對技能文件提出具體的修改建議
  anchor_type: 背景說明
  importance: 3
  status: normal
- id: c4
  role: mechanism
  text: 把目標模型與優化器模型徹底分開，是這整套設計在部署階段成本幾乎為零的原因：訓練結束後，優化器那一側的 API 花費就消失了，實際送進正式環境的只有凍結的目標模型加一份小小的文字檔
  source_quotes:
  - 把這兩個角色徹底分開，正是這整套設計在部署階段成本幾乎為零的原因：一旦訓練結束，優化器那一側的 API 花費就完全消失了，實際送進正式環境的，只有那個凍結的目標模型，加上一份小小的文字檔。
  anchor_type: 部落格判斷
  qualifiers:
  - text: 即使只訓練一份技能，也需要花上數千萬到上億個訓練 token
    source_quote: 即使只訓練一份技能，也需要花上數千萬到上億個訓練 token
  importance: 4
  status: normal
- id: c5
  role: context
  text: 被優化的技能文件是一份叫 best_skill.md 的文字檔，長度通常落在 300 到 2,000 個 token 之間；單純問答任務時直接附加到 system prompt 前面，操作工具的 Agent（如 Codex、Claude Code）則寫進工作區，作為存在硬碟上的持久筆記
  source_quotes:
  - 長度通常落在 300 到 2,000 個 token 之間。依照執行環境的不同，它有時會直接被附加到 system prompt 前面(適用於單純的問答任務)，有時則會被寫進目標模型的工作區，作為一份持久化、存在硬碟上的筆記(適用於像 Codex 或 Claude Code 這種操作工具的 Agent)
  anchor_type: 背景說明
  numeric_kind: non_comparative
  numeric_reason: 定義
  importance: 5
  status: normal
- id: c6
  role: mechanism
  text: blog 說貫穿全文的心智模型，是直接對照經典深度學習優化器的類比：技能文件對應參數，基於 Minibatch 產生的修改建議對應梯度，編輯預算對應學習率，盲測守門機制與嚴格淘汰制對應驗證集 Checkpoint，逐 Epoch 的「慢速更新」對應動量／EMA
  source_quotes:
  - 貫穿全文的心智模型——也是讓後面所有設計都能說得通的關鍵——是直接對照經典深度學習優化器的類比
  - 參數…技能文件
  - 梯度 | 基於 Minibatch 產生的修改建議
  - 學習率 | 編輯預算
  - 驗證集 Checkpoint…盲測守門機制與嚴格淘汰制
  - 動量／EMA | 逐 Epoch 的「慢速更新」
  anchor_type: 部落格判斷
  importance: 6
  status: normal
- id: c7
  role: mechanism
  text: 只有排名前 L_t 名（L_t 是編輯預算）的修改，才能進入候選技能；候選技能要在優化器從未看過的切分上被盲測打分，嚴格大於目前技能的分數才會被寫入硬碟，成為新的目前技能；平手或分數下降，整個步驟都會被丟棄，先前的技能維持不變
  source_quotes:
  - SkillOpt 用**編輯預算** \( L_t \) 來限制單一步驟能套用多少修改
  - 只有排名前 \( L_t \) 名的修改，才能進入候選技能。
  - 必須靠著在 \( D_{sel} \) 上被盲測打分來爭取通過，而 \( D_{sel} \) 正是優化器從未看過的那個切分。只有當 \( \text{score}(\tilde{s}) \) **嚴格大於**目前技能的分數，這個候選才會被寫入硬碟，成為新的目前技能。平手或分數下降，則整個步驟都會被丟棄，先前的技能維持不變。
  anchor_type: 設計參數
  qualifiers:
  - text: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個便宜、可靠、自動化的評分方式
    source_quote: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個**便宜、可靠、自動化的評分方式**
  - text: 對於開放式、主觀性高的任務，要打造一個好到足以做為守門依據的評分器，可能需要引入 LLM-as-judge 這類機制，而這又把管線原本想避開的成本與雜訊帶了回來
    source_quote: 但對於開放式、主觀性高的任務(創意寫作、開放式的客服對話)，要打造一個好到足以做為守門依據的評分器，老實說可能需要引入 LLM-as-judge 這類機制，而這又把這整套管線原本想避開的成本與雜訊給帶了回來。
  importance: 7
  status: normal
- id: c8
  role: anchor
  text: 論文的主要結果是在六個基準測試、多種目標模型規模（從 GPT-5.5 到小得多的 Qwen3.5-4B）與三種執行環境（直接對話、Codex、Claude Code）下，共 52 個（模型、基準測試、執行環境）組合；SkillOpt 在這 52 個欄位裡每一個都拿到最佳或並列最佳（blog 同時稱它勝過 TextGrad、GEPA、EvoSkill 這類基準方法）
  source_quotes:
  - 論文的主要結果，是在六個基準測試、多種目標模型規模(從 GPT-5.5 一路到小得多的 Qwen3.5-4B)，以及三種執行環境(直接對話、Codex、Claude Code)下進行的主要比較——總共 52 個(模型、基準測試、執行環境)組合。
  - SkillOpt 在這 52 個欄位裡，每一個都拿到最佳或並列最佳的成績，全面勝過像 TextGrad、GEPA、EvoSkill 這類基準方法
  anchor_type: 實驗結果
  comparison_target: TextGrad、GEPA、EvoSkill 這類基準方法（blog 內文提到的對照）
  importance: 8
  status: normal
- id: c9
  role: anchor
  text: 提升幅度相當取決於執行環境：在單純的直接對話情境下平均提升約 +23.5 分，在 Codex 環境提升 +24.8 分，在 Claude Code 環境提升 +19.1 分
  source_quotes:
  - 提升幅度的大小則相當取決於執行環境：在單純的直接對話情境下，平均提升約 +23.5 分；在操作工具的 Codex 環境中，提升幅度同樣可觀，達到 +24.8 分；而在 Claude Code 環境中，則有相當可觀的 +19.1 分
  anchor_type: 實驗結果
  comparison_target: blog 內文沒寫這些「提升」是相對於誰（無技能基準，或其他基準方法）；需作者確認
  importance: 9
  status: pending_author_confirmation
- id: c11
  role: anchor
  text: 在全部六個基準測試中，最終的技能檔案都只需要一到四次被接受的修改；blog 說驗證守門把絕大多數提出的修改都擋了下來
  source_quotes:
  - 在全部六個基準測試中，最終的技能檔案都只需要**一到四次被接受的修改**——驗證守門把絕大多數提出的修改都擋了下來
  anchor_type: 實驗結果
  comparison_target: 被提出但被驗證守門擋下的修改（blog 只說「絕大多數」，沒給總數）
  importance: 10
  status: normal
- id: c12
  role: anchor
  text: 一份在 Codex 環境裡針對試算表任務訓練出來的技能，沒有進一步優化，直接丟進 Claude Code 環境，把那個環境的分數從 22.1 拉到 81.8（+59.7 分），甚至超過直接在 Claude Code 環境裡訓練出來的技能（80.4）
  source_quotes:
  - 一份在 Codex 環境裡針對試算表任務訓練出來的技能，在完全沒有進一步優化的情況下，直接丟進 Claude Code 環境，把那個環境的分數從 22.1 拉到 81.8——足足提升了 +59.7 分，而且這個成績甚至**超過**了直接在 Claude Code 環境裡訓練出來的技能(80.4)
  anchor_type: 實驗結果
  comparison_target: Claude Code 環境原本的分數 22.1，以及直接在 Claude Code 環境裡訓練出來的技能（80.4）
  qualifiers:
  - text: 這描述的是一份技能（Codex 環境針對試算表任務訓練）搬到 Claude Code 的一次遷移
    source_quote: 一份在 Codex 環境裡針對試算表任務訓練出來的技能
  importance: 11
  status: normal
- id: c14
  role: anchor
  text: 即使把優化器降級成跟目標模型一樣（規模小得多）的模型，也就是目標模型自己優化自己，有界更新加上驗證守門，依然足以挽回相較於前沿等級優化器所取得收益的 56% 到 74%
  source_quotes:
  - 即使把「教練」降級成跟目標模型一樣(規模小得多)的模型——也就是目標模型自己優化自己——有界更新加上驗證守門這套機制，依然足以挽回相較於前沿等級優化器所取得收益的 56% 到 74%。
  anchor_type: 實驗結果
  comparison_target: 前沿等級優化器所取得的收益
  qualifiers:
  - text: 自我教練的效果打了折扣，但遠遠稱不上沒用
    source_quote: 自我教練的效果雖然打了折扣，但遠遠稱不上沒用
  importance: 14
  status: normal
- id: c15
  role: anchor
  text: 每提升一分所需的訓練 token 數依任務型態差異極大：短、以工具呼叫為主的任務（SpreadsheetBench、OfficeQA）約 0.6M 到 1.1M，長上下文任務（SearchQA、DocVQA）約 38M 到 46M
  source_quotes:
  - 然而每提升一分所需的 token 成本，則依任務型態而有極大差異
  - 短、以工具呼叫為主(SpreadsheetBench、OfficeQA) | 0.6M – 1.1M
  - 長上下文(SearchQA、DocVQA) | 38M – 46M
  anchor_type: 實驗結果
  comparison_target: 短、以工具呼叫為主的任務與長上下文任務互相比較（每提升一分所需的訓練 token 數）
  importance: 15
  status: normal
- id: c16
  role: evaluation
  text: blog 指出部署階段沒有額外的推論、沒有額外的延遲，就只是一份靜態文字檔，但訓練要花數千萬到上億個 token，這個取捨明顯比較適合高頻率、結構穩定、犯錯代價高的正式生產 Agent，不太適合一次性或低頻的任務，後者的 token 投資大概永遠回不了本
  source_quotes:
  - 部署成本確實是零——沒有額外的推論、沒有額外的延遲，就只是一份靜態的文字檔——但如上面表 6 所示，即使只訓練一份技能，也需要花上數千萬到上億個訓練 token。這樣的取捨，明顯比較適合**高頻率、結構穩定、犯錯代價高**的正式生產 Agent(例如財務報表自動化、維運腳本執行)，而不太適合一次性或低頻的任務，對後者來說，這筆 token 投資大概永遠回不了本。
  anchor_type: 部落格判斷
  importance: 16
  status: normal
- id: c17
  role: evaluation
  text: blog 認為把一切塞進單一一份 best_skill.md 雖然簡潔，但在涵蓋數百種不同業務情境的大型、異質化部署裡會變成瓶頸：單一 Markdown 檔案很快就會撞上 context 上限，針對不同情境設計的規則也可能開始互相牴觸
  source_quotes:
  - 在結構上，這套設計刻意把一切都塞進單一一份
  - 檔案，以維持簡潔——但這正是在一個涵蓋數百種不同業務情境的大型、異質化部署裡，最終會變成瓶頸的地方。單一一份 Markdown 檔案很快就會撞上 context 上限，而針對不同情境設計的規則，也可能開始在同一份文件裡互相牴觸。
  anchor_type: 部落格判斷
  importance: 17
  status: normal
- id: c18
  role: evaluation
  text: blog 認為單一檔案撐不住規模時，如果真的需要擴展到那種規模，自然的下一步看起來會是把 SkillOpt 跟某種技能庫路由機制結合起來：多份針對不同領域、各自獨立優化的技能檔案，在執行時由一個調度器來選擇，而不是全部擠進同一份檔案裡
  source_quotes:
  - 如果真的需要擴展到那種規模，自然的下一步，看起來會是把 SkillOpt 跟某種技能庫路由機制結合起來——多份針對不同領域、各自獨立優化的技能檔案，在執行時由一個調度器來選擇，而不是全部擠進同一份檔案裡。
  anchor_type: 部落格推論
  importance: 18
  status: normal
- id: c19
  role: evaluation
  text: blog 認為遷移的結果強烈暗示，優化器萃取出來的東西，更接近「該怎麼用 Pandas 思考如何處理試算表資料」，而不是「該怎麼針對這個特定執行環境的語法來措辭指令」
  source_quotes:
  - 這強烈暗示，優化器萃取出來的東西，更接近「該怎麼用 Pandas 思考如何處理試算表資料」，而不是「該怎麼針對這個特定執行環境的語法來措辭指令」。
  anchor_type: 部落格推論
  importance: 19
  status: normal
- id: c20
  role: mechanism
  text: SkillOpt 用編輯預算 L_t 來限制單一步驟能套用多少修改，這是學習率在文字空間裡的直接對應；一次套用太多修改，就跟梯度下降時踩了太大的步伐一樣，技能文件可能因此陷入不穩定的狀態，並丟失先前辛苦累積下來的教訓
  source_quotes:
  - SkillOpt 用**編輯預算** \( L_t \) 來限制單一步驟能套用多少修改——這是學習率在文字空間裡的直接對應。一次套用太多修改，就跟梯度下降時踩了太大的步伐一樣：技能文件可能因此陷入不穩定的狀態，並丟失先前辛苦累積下來的教訓。
  anchor_type: 部落格判斷
  importance: 7
  status: normal
- id: c21
  role: mechanism
  text: 逐步的修改在設計上本來就是短視的，每一步都只針對最近這一批任務做出反應；為了抓住更長時程的退步，SkillOpt 加入第二層、比較慢的控制迴圈，每個 Epoch 才跑一次，而不是每個 Step 都跑
  source_quotes:
  - 逐步的修改在設計上本來就是短視的——每一步都只針對最近這一批 40 個任務做出反應。為了抓住更長時程的退步，SkillOpt 加入了第二層、比較慢的控制迴圈，每個 Epoch 才跑一次，而不是每個 Step 都跑。
  anchor_type: 部落格判斷
  importance: 8
  status: normal
```


---

## Concept Card: `skillopt-batch-evidence-minibatch`

---
id: skillopt-batch-evidence-minibatch
title: 不要對單一失敗做反應：先收一大批執行軌跡分成失敗池與成功池，再用 8 個一組的 minibatch 平行診斷，逼模型橫向比較
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: skillopt
  article_title: "SkillOpt：把 AI Agent 的技能文件當成可訓練的權重來優化，不用碰模型本身"
  url: https://datasciocean.com/paper-intro/skillopt/
  sections:
  - 兩個模型，各司其職
  - 目標模型（M）
  - 優化器模型（O）
  - 動手修改之前，先收集證據
  - 為什麼是 8 個一組的 Minibatch
  - 分析師的合約
  - 優化器強度：一定要前沿等級嗎？
  first_appearance: true
parent: null
related:
  - skillopt-overview
  - skillopt-bounded-edit-budget
  - harness-tuning-controlled-experiment
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 如果讓優化器只對單一失敗的執行軌跡做出反應，它往往會對造成那次失敗的特定雜訊過度擬合；SkillOpt 刻意用大批次（一批 40 個任務），提供足夠的統計份量去分辨「系統性的弱點」與「單一的偶發狀況」
  source_quotes:
  - 這是刻意設計的大批次。如果讓優化器只對單一失敗的執行軌跡做出反應，它往往會對造成那次失敗的特定雜訊過度擬合——例如一次網路延遲、一個措辭特別奇怪的輸入——而不是找出真正反覆出現的模式。40 個樣本能提供足夠的統計份量，讓系統得以分辨出「系統性的弱點」與「單一的偶發狀況」。
  anchor_type: 部落格判斷
  comparison_target: 只對單一失敗的執行軌跡做出反應
  importance: 1
  status: normal
- id: c2
  role: context
  text: SkillOpt 把責任拆分給兩個獨立的模型：凍結的目標模型負責實際執行工作，其權重與原生的 system prompt 在整個訓練過程中都保持凍結，唯一會改變的是它的技能文件；優化器模型只在離線訓練階段運作，讀取目標模型的執行軌跡與分數，針對技能文件提出具體的修改建議
  source_quotes:
  - SkillOpt 把責任拆分給兩個獨立的模型，而不是要求同一個模型既要完成任務、又要幫自己的作業打分。
  - 它的權重與原生的 system prompt 在整個訓練過程中都保持凍結。對它來說唯一會隨著每一輪跑分而改變的，是被塞進它工作區、或附加在前面的技能文件
  - 它通常是一個能力更強的「前沿(frontier)」模型，而且只在離線訓練階段運作。它的工作是讀取目標模型的執行軌跡與分數，然後針對技能文件提出具體的修改建議
  anchor_type: 背景說明
  qualifiers:
  - text: 優化器也可以降級成跟目標模型一樣的模型，也就是目標模型自己優化自己
    source_quote: 即使把「教練」降級成跟目標模型一樣(規模小得多)的模型——也就是目標模型自己優化自己——有界更新加上驗證守門這套機制，依然足以挽回相較於前沿等級優化器所取得收益的 56% 到 74%。
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 每一個訓練步驟都從一次 Rollout（前向執行）開始：目標模型帶著目前的技能，在從訓練集 D_tr 抽出的一批 40 個任務上執行
  source_quotes:
  - 每一個訓練步驟都從一次 **Rollout(前向執行)** 開始：目標模型帶著目前的技能，在從 \( D_{tr} \) 抽出的一批 40 個任務上執行。
  anchor_type: 設計參數
  comparison_target: 只看單一失敗的執行軌跡（見 c1）
  importance: 3
  status: normal
- id: c4
  role: mechanism
  text: 收集完成的執行軌跡會依照分數被分成失敗池與成功池，因為兩個池子需要不同種類的修改；失敗池的目的是找出可以糾正的修復方式，也就是什麼壞掉了、怎麼補
  source_quotes:
  - 40 條執行軌跡收集完成後，會依照分數被分成**失敗池**與**成功池**。這個分流很重要，因為這兩個池子需要不同種類的修改：失敗池的目的是找出可以糾正的修復方式(什麼壞掉了、怎麼補)
  anchor_type: 設計參數
  importance: 4
  status: normal
- id: c5
  role: mechanism
  text: 成功池的目的是找出強化（reinforcement）：那些已經在發揮作用、但還沒被寫進技能文件裡的好習慣，如果沒被記錄下來，下一次未必還能單靠運氣重現
  source_quotes:
  - 成功池的目的則是找出強化(reinforcement)——那些已經在發揮作用、但還沒被寫進技能文件裡的好習慣，如果沒被記錄下來，下一次未必還能單靠運氣重現。
  anchor_type: 設計參數
  importance: 5
  status: normal
- id: c6
  role: mechanism
  text: 把一個池子裡所有的失敗案例（大約 20 個左右）一次全部塞進單一次的優化器呼叫，會超出有用的上下文範圍，並且可能招致隨著提示詞越來越長而愈發嚴重的「lost-in-the-middle」現象；所以 SkillOpt 把每個池子切成大小為 8 的 Minibatch，每個 Minibatch 各自發出一次平行 API 呼叫
  source_quotes:
  - 如果把一個池子裡所有的失敗案例(大約 20 個左右)一次全部塞進單一次的優化器呼叫裡，會超出有用的上下文範圍，並且可能招致那種隨著提示詞越來越長而愈發嚴重的「lost-in-the-middle」現象。因此，SkillOpt 改把每個池子切成大小為 8 的 Minibatch，並針對每個 Minibatch 各自發出一次平行 API 呼叫
  anchor_type: 設計參數
  comparison_target: 把一個池子的全部失敗案例（大約 20 個左右）一次塞進單一次優化器呼叫
  qualifiers:
  - text: 池子裡失敗案例的數量是「大約 20 個左右」，不是固定值
    source_quote: 如果把一個池子裡所有的失敗案例(大約 20 個左右)一次全部塞進單一次的優化器呼叫裡
  importance: 6
  status: normal
- id: c7
  role: mechanism
  text: 這個形狀恰好對應 MapReduce 的架構：每個 Minibatch 被獨立分析（Map），分析完的建議之後再被彙整起來（Reduce）；系統支援最多同時執行 16 個這樣的呼叫，所以即使某個步驟需要在兩個池子裡診斷多達數十條執行軌跡，也能在一輪平行運算中處理完畢，不必排成一條長長的序列佇列
  source_quotes:
  - 這個形狀恰好對應到 MapReduce 的架構：每個 Minibatch 被獨立分析(Map)，分析完的建議之後再被彙整起來(Reduce)。系統支援最多同時執行 16 個這樣的呼叫，因此即使某個步驟需要在兩個池子裡診斷多達數十條執行軌跡，也能在一輪平行運算中處理完畢，而不必排成一條長長的序列佇列。
  anchor_type: 設計參數
  comparison_target: 排成一條長長的序列佇列
  importance: 7
  status: normal
- id: c8
  role: evaluation
  text: blog 認為 Minibatch 大小訂在 8 是刻意折衷的結果：大小為 1 會重現原本就想避免的單一軌跡過擬合問題；8 則小到足以留在上下文限制之內，又大到足以強迫模型「橫向比較」這幾條軌跡，找出真正在多個任務裡共同出現的失敗模式，而不是只盯著單一案例
  source_quotes:
  - 小批次大小訂在 8，本身也是刻意折衷的結果：大小為 1 會重現原本就想避免的單一軌跡過擬合問題，而 8 則小到足以留在上下文限制之內，又大到足以強迫模型「橫向比較」這幾條軌跡，找出真正在多個任務裡共同出現的失敗模式，而不是只盯著單一案例。
  anchor_type: 部落格判斷
  comparison_target: 大小為 1 的 Minibatch（單一軌跡）
  importance: 8
  status: normal
- id: c9
  role: mechanism
  text: 負責失敗面的分析師會收到一個 Minibatch 的失敗任務執行軌跡，加上目前的技能文件，回傳一個 JSON 物件，列出它找到的共同失敗模式，以及一份 patch——一小串原子級的修改操作（append、insert_after、replace、delete），每一項都精確定位在技能文件中的某個目標字串上
  source_quotes:
  - 負責失敗面的分析師(`analyst_error.md`)會收到 8 個失敗任務的執行軌跡，加上目前的技能文件，回傳一個 JSON 物件，列出它找到的共同失敗模式，以及一份 `patch`——一小串原子級的修改操作(`append`、`insert_after`、`replace`、`delete`)，每一項都精確定位在技能文件中的某個目標字串上。
  anchor_type: 設計參數
  importance: 9
  status: normal
- id: c10
  role: mechanism
  text: 負責成功面的分析師做的是對稱版本：找出目標模型已經表現出來、但技能文件裡還沒寫下的好習慣，同時對已經被充分涵蓋的內容保持保守，不重複強化
  source_quotes:
  - 負責成功面的分析師(`analyst_success.md`)做的是對稱版本：找出目標模型已經表現出來、但技能文件裡還沒寫下的好習慣，同時對已經被充分涵蓋的內容保持保守，不重複強化。
  anchor_type: 設計參數
  importance: 10
  status: normal
```


---

## Concept Card: `skillopt-bounded-edit-budget`

---
id: skillopt-bounded-edit-budget
title: 合併後的修改不能全套：用遞減的「編輯預算」限流，初期大步探索、後期小步鞏固，修復失敗永遠優先於強化成功
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: skillopt
  article_title: "SkillOpt：把 AI Agent 的技能文件當成可訓練的權重來優化，不用碰模型本身"
  url: https://datasciocean.com/paper-intro/skillopt/
  sections:
  - 兩個模型，各司其職
  - 目標模型（M）
  - 優化器模型（O）
  - 分析師的合約
  - 合併，但不失去脈絡
  - 池內的樹狀合併
  - 跨池合併：修復失敗永遠優先
  - 文字版的學習率：編輯預算
  - 餘弦衰減的預算
  - 排序哪些修改能過關
  - 真正做出決定的守門員
  - 評分函式的瓶頸
  - 優化器強度：一定要前沿等級嗎？
  first_appearance: true
parent: null
related:
  - skillopt-overview
  - skillopt-batch-evidence-minibatch
  - skillopt-blind-acceptance-gate
  - rrsi-proposal-acceptance-guardrails
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 合併完成之後，提案的修改數量可能還是遠超過一次套用的安全上限；SkillOpt 用編輯預算 L_t 來限制單一步驟能套用多少修改，這是學習率在文字空間裡的直接對應。一次套用太多修改，就跟梯度下降時踩了太大的步伐一樣，技能文件可能因此陷入不穩定的狀態，並丟失先前辛苦累積下來的教訓
  source_quotes:
  - 合併完成之後，提案的修改數量可能還是遠超過一次套用的安全上限。SkillOpt 用**編輯預算** \( L_t \) 來限制單一步驟能套用多少修改——這是學習率在文字空間裡的直接對應。一次套用太多修改，就跟梯度下降時踩了太大的步伐一樣：技能文件可能因此陷入不穩定的狀態，並丟失先前辛苦累積下來的教訓。
  anchor_type: 部落格判斷
  importance: 1
  status: normal
- id: c2
  role: context
  text: SkillOpt 把責任拆分給兩個獨立的模型：凍結的目標模型負責實際執行工作，唯一會改變的是它的技能文件；優化器模型只在離線訓練階段運作，讀取目標模型的執行軌跡與分數，針對技能文件提出具體的修改建議，例如新增啟發式規則、刪掉過時的指令、替換模糊的措辭
  source_quotes:
  - SkillOpt 把責任拆分給兩個獨立的模型，而不是要求同一個模型既要完成任務、又要幫自己的作業打分。
  - 對它來說唯一會隨著每一輪跑分而改變的，是被塞進它工作區、或附加在前面的技能文件
  - 它通常是一個能力更強的「前沿(frontier)」模型，而且只在離線訓練階段運作。它的工作是讀取目標模型的執行軌跡與分數，然後針對技能文件提出具體的修改建議——新增這條啟發式規則、刪掉那句過時的指令、把這段模糊的措辭換掉。
  anchor_type: 背景說明
  qualifiers:
  - text: 優化器也可以降級成跟目標模型一樣的模型，也就是目標模型自己優化自己
    source_quote: 即使把「教練」降級成跟目標模型一樣(規模小得多)的模型——也就是目標模型自己優化自己——有界更新加上驗證守門這套機制，依然足以挽回相較於前沿等級優化器所取得收益的 56% 到 74%。
  importance: 2
  status: normal
- id: c3
  role: context
  text: 多個並行的分析師各自回傳對技能文件的修改建議之後，SkillOpt 必須把可能重疊、有時互相矛盾的多份修改清單收斂成一份，做法是兩階段的階層式合併
  source_quotes:
  - 當並行的分析師們回傳各自的修改建議之後，SkillOpt 必須把可能重疊、有時互相矛盾的多份修改清單，收斂成一份。它透過兩階段的階層式合併來完成這件事。
  anchor_type: 背景說明
  importance: 3
  status: normal
- id: c4
  role: mechanism
  text: 如果任一個池子裡的提案超過 8 份，就會進行樹狀合併（Tree Reduce）：每最多 8 份為一批進行合併，直到每個池子都只剩下一份統一的清單為止
  source_quotes:
  - 如果任一個池子裡的提案超過 8 份，就會進行**樹狀合併(Tree Reduce)**：每最多 8 份為一批，兩兩合併(透過 `merge_failure.md` 或 `merge_success.md`)，直到每個池子都只剩下一份統一的清單為止。
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 規格上限
  importance: 4
  status: pending_author_confirmation
- id: c5
  role: mechanism
  text: 在樹狀合併過程中，重複的建議會被收斂成措辭最通用的一版，並附上 support_count，用來追蹤有多少個獨立的分析師提出了等價的建議，這是「這個失敗或好習慣到底有多常出現」的粗略指標
  source_quotes:
  - 在這個合併過程中，重複的建議會被收斂成措辭最通用的一版，並附上 `support_count`，用來追蹤有多少個獨立的分析師提出了等價的建議——這是「這個失敗或好習慣到底有多常出現」的粗略指標。
  anchor_type: 設計參數
  qualifiers:
  - text: 樹狀合併是在任一個池子裡的提案超過 8 份時進行的（原文：如果超過 8 份，就會進行）
    source_quote: 如果任一個池子裡的提案超過 8 份，就會進行樹狀合併
  importance: 5
  status: normal
- id: c6
  role: mechanism
  text: 在池內的樹狀合併這一步，池子裡試圖修改技能文件中完全相同位置、但方式互不相容的提案就會被解決，而不是留到之後才發生衝突
  source_quotes:
  - 試圖修改技能文件中完全相同位置、但方式互不相容的提案，也會在這一步就被解決，而不是留到之後才發生衝突。
  anchor_type: 設計參數
  qualifiers:
  - text: 樹狀合併是在任一個池子裡的提案超過 8 份時進行的（原文：如果超過 8 份，就會進行）
    source_quote: 如果任一個池子裡的提案超過 8 份，就會進行樹狀合併
  importance: 6
  status: normal
- id: c7
  role: mechanism
  text: 失敗池與成功池各自統一的兩份清單，會經過最終的跨池合併，規則是「修復失敗永遠優先」：如果一個成功池的修改與一個失敗池的修改鎖定了同一個位置，失敗池的版本會被保留，沒有例外，只有不衝突的成功面修改才能存活到下一個階段
  source_quotes:
  - 兩份此時已經各自統一的清單——一份來自失敗池、一份來自成功池——會經過最終的跨池合併(`merge_final.md`)，而這裡的規則毫不含糊：**修復失敗永遠優先**。如果一個來自成功池的修改與一個來自失敗池的修改，鎖定了同一個位置，失敗池的版本會被保留，沒有例外，只有不衝突的成功面修改才能存活到下一個階段。
  anchor_type: 設計參數
  importance: 7
  status: normal
- id: c8
  role: evaluation
  text: 修復壞掉的東西，被視為嚴格高於強化已經運作良好的東西的優先級
  source_quotes:
  - 修復壞掉的東西，被視為嚴格高於強化已經運作良好的東西的優先級。
  anchor_type: 設計參數
  importance: 8
  status: normal
- id: c9
  role: mechanism
  text: 編輯預算遵循餘弦衰減排程，通常從 L_t = 4 開始，逐漸衰減到 L_t = 2
  source_quotes:
  - 這個預算本身遵循餘弦衰減排程，通常從 \( L_t = 4 \) 開始，逐漸衰減到 \( L_t = 2 \)。
  anchor_type: 設計參數
  comparison_target: 訓練初期的預算（4）與後期的預算（2）互相比較，這是方法提出者選的設定值
  qualifiers:
  - text: 預算是「通常」從 4 衰減到 2，不是固定值
    source_quote: 通常從 \( L_t = 4 \) 開始，逐漸衰減到 \( L_t = 2 \)
  importance: 9
  status: normal
- id: c10
  role: evaluation
  text: blog 說明衰減的理由：訓練初期技能文件大部分還是空的，所以較大幅度的結構性修改是安全且有用的（探索）；到了後期，文件已經累積了實質內容，就只該讓小幅度的用詞微調通過（鞏固），再多推進就有可能拆解掉已經運作良好的部分
  source_quotes:
  - 訓練初期，技能文件大部分還是空的，所以較大幅度的結構性修改是安全且有用的(探索)；到了後期，一旦文件已經累積了實質內容，就只該讓小幅度的用詞微調通過(鞏固)——再多推進就有可能拆解掉已經運作良好的部分。
  anchor_type: 部落格判斷
  importance: 10
  status: normal
- id: c11
  role: mechanism
  text: 決定哪些修改能進入這個預算，由一個專門的排序步驟負責，它嚴格按照優先順序，依四項標準排序所有合併後的候選修改：一、能修復多少條軌跡的問題，與 support_count 直接掛鉤；二、是否真正補上一個缺口，而不是重複陳述文件裡已經有的內容；三、是否讀起來像一條普遍適用的規則，而不是死板地寫死了某個任務的特定細節；四、是否具體、可操作，而不是空泛的建議
  source_quotes:
  - 決定哪些修改能進入這個預算，由一個專門的排序步驟(`ranking.md`)負責，它依照四項標準，嚴格按照優先順序排序所有合併後的候選修改：
  - 能修復多少條軌跡的問題(與 `support_count` 直接掛鉤)。
  - 是否真正補上一個缺口，而不是重複陳述文件裡已經有的內容。
  - 是否讀起來像一條普遍適用的規則，而不是死板地寫死了某個任務的特定細節。
  - 是否具體、可操作，而不是空泛的建議。
  anchor_type: 設計參數
  importance: 11
  status: normal
- id: c12
  role: mechanism
  text: 只有排名前 L_t 名的修改，才能進入候選技能；而候選技能並不會因為看起來合理就被信任，還必須在優化器從未看過的 D_sel 上被盲測打分、嚴格大於目前技能，才會被寫入硬碟
  source_quotes:
  - 只有排名前 \( L_t \) 名的修改，才能進入候選技能。
  - 並不會因為看起來合理就被信任——它必須靠著在 \( D_{sel} \) 上被盲測打分來爭取通過，而 \( D_{sel} \) 正是優化器從未看過的那個切分。只有當 \( \text{score}(\tilde{s}) \) **嚴格大於**目前技能的分數，這個候選才會被寫入硬碟，成為新的目前技能。
  anchor_type: 設計參數
  qualifiers:
  - text: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個便宜、可靠、自動化的評分方式
    source_quote: 整套系統完全仰賴驗證守門機制，而驗證守門機制又完全仰賴一個**便宜、可靠、自動化的評分方式**
  importance: 12
  status: normal
```


---

## Concept Card: `evoontology-evolution-loop-gate-first`

---
id: evoontology-evolution-loop-gate-first
title: 自我演化系統的四步循環是診斷、歸因、局部修補、閘門；其中閘門最不能省，先確保有一個嚴謹的驗收閘門，再談怎麼把診斷與歸因做細
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: evoontology
  article_title: "EvoOntology 解析：在 data agent 與資料之間，加一層會自己演化的 ontology"
  url: https://datasciocean.com/paper-intro/evoontology/
  sections:
  - data agent 每次都從零摸資料，把說明整包塞進 prompt 還可能更糟
  - 自我演化迴圈：診斷、歸因、局部修補、閘門
  - Diagnose 與 Attribute：先判斷問題出在 Content、Tool 還是 Schema
  - Patch：一次候選修補只能動一層
  - Gate：候選要在同條件下贏過父版本至少 τ 分才轉正
  - 候選逐一處理，被拒絕的也會留下紀錄
  - workload 怎麼分給不同用途，以及 split-and-swap 評估法
  - 實驗結果：主動查詢勝過整包塞 prompt，閘門最不能省
  - Ablation：Gate、Mappings、Tool 層各自貢獻多少
  - 演化到底跑了幾輪：因 backbone 與 benchmark 而異
  - 評價：貢獻中等偏架構層面，細節缺口不小
  - 跨 backbone 遷移：換底層模型，ontology 幾乎要重新演化
  - 把兩輪演化串成一條時間線
  - 冷啟動：不靠人工、不看標準答案，生出第一版 ontology
  - 主結果：六個 backbone 全贏，整包塞 prompt 反而掉分
  - Schema Layer：像 class 定義的規則書，改它不動既有知識
  - 帶得走的收穫：該不該整包塞，看量有多大；自我演化的骨架，閘門先行
  first_appearance: true
parent: null
related:
  - evoontology-three-layer-ontology
  - evoontology-query-over-prompt-stuffing
  - evoontology-limits-backbone-and-cold-start
  - skill-pack-vs-ontology-graph
  - skillopt-blind-acceptance-gate
  - subagent-fold-eval-gated-migration
  - propose-validate-reject-evolution-loop
  - harness-tuning-controlled-experiment
  - selfindex-validation-gate
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 自我演化系統的四步循環是 diagnose（找反覆失敗模式）、attribute（先分類問題屬於哪個子系統）、patch（局部修補、一次只動一層）、gate（配對驗證，候選與父版本同條件比較）；其中 gate 是整個骨架裡最不能省的一步，對任何想做「agent 自我優化知識庫或 skill 庫」的系統，可以直接借用的優先順序是先確保有一個嚴謹的驗收閘門，再談怎麼把 diagnose 與 attribute 做細
  source_quotes:
  - "自我演化系統的四步循環。** 也就是 diagnose（找反覆失敗模式）、attribute（先分類問題屬於哪個子系統）、patch（局部修補、一次只動一層）、gate（配對驗證，候選與父版本同條件比較）。"
  - "其中 **gate 是整個骨架裡最不能省的一步**"
  - "對任何想做「agent 自我優化知識庫或 skill 庫」的系統，這是可以直接借用的優先順序：先確保有一個嚴謹的驗收閘門，再談怎麼把 diagnose 與 attribute 做細。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 「Gate 的貢獻最大」來自 DDR-Bench 上的消融
    source_quote: "演化迴圈裡 Gate 的貢獻最大（DDR-Bench 消融）"
  - text: 這個骨架的價值不在於是這篇論文原創，而在於每一步都有明確的設計理由，且 ablation 量化了每一步的貢獻
    source_quote: "這個骨架的價值不在於是這篇論文原創，而在於每一步都有明確的設計理由，且 ablation 量化了每一步的貢獻。"
  importance: 1
  status: normal
- id: c2
  role: context
  text: "blog 在論文《EvoOntology: A Self-Evolving Ontology Layer for Data Agents》的解析裡談這個骨架，說論文給出的具體答案落在這個更通用的骨架上：data agent（根據自然語言指令操作資料庫表格、CSV、文件、log 這類異質資料的 AI agent）事前不認識資料、每次都要重新摸索，EvoOntology 在 agent 與資料之間放一層可查詢、會演化的 ontology（blog 建議先把它理解成一份結構化的領域知識），由 Schema、Content、Tool 三層組成"
  source_quotes:
  - "EvoOntology: A Self-Evolving Ontology Layer for Data Agents"
  - "**論文對這個問題給出的具體答案，落在一個更通用的骨架上："
  - "一種根據自然語言指令，去操作資料庫表格、CSV、文件、log 這類異質資料的 AI agent"
  - "EvoOntology 想解決的是 data agent 事前不認識資料、每次都要重新摸索的問題，做法是在 agent 與資料之間放一層可查詢、會演化的 ontology，由 Schema、Content、Tool 三層組成。"
  - "先把它理解成一份結構化的領域知識"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 冷啟動建好的初始 ontology 是靠 workload（訓練用的查詢集合）猜出來的，agent 真的拿去用之後，一定會暴露出「哪裡漏了」「哪裡誤導了」；自我演化迴圈要做的，就是持續把這些問題變成對 ontology 的具體修補
  source_quotes:
  - "冷啟動建好的初始 ontology 是靠 workload 猜出來的，agent 真的拿去用之後，一定會暴露出「哪裡漏了」「哪裡誤導了」。自我演化迴圈要做的，就是持續把這些問題變成對 ontology 的具體修補。"
  - "訓練用的查詢集合（workload）"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: Diagnose 與 Attribute：evolution agent 從歷史執行軌跡與目前的 ontology 抽出反覆出現的訊號，再把每個訊號判給 Content、Tool 或 Schema 其中一層。用財務案例走一次：「依通路拆分成本」的問題，ontology 找不到對應的 Term 或 Mapping，判給 Content（缺的是概念本身）；「固定匯率下的成本」的問題，agent 沒有工具可以做幣別轉換，判給 Tool（缺的是執行能力）
  source_quotes:
  - "*\"Given historical trajectories \\( T_t \\) and the current state \\( L_t \\), the evolution agent extracts recurrent signatures \\( \\Sigma_t = \\text{analyze}(T_t, L_t) \\). The agent assigns the signature to Content, Tool, or Schema through \\( \\alpha : \\Sigma_t \\to \\{C, T, S\\} \\).\"*"
  - "帶入圖 2 的案例走一次。"
  - "σ1 = 問題牽涉「依通路（channel）拆分成本」，"
  - "但 ontology 找不到對應的 Term 或 Mapping"
  - "σ2 = 問題牽涉「固定匯率下的成本」，"
  - "但 agent 沒有工具可以做幣別轉換"
  - "α(σ1) = Content   （缺的是概念本身，內容層的缺口）"
  - "α(σ2) = Tool      （缺的不是概念，是執行能力，工具層的缺口）"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c5
  role: mechanism
  text: 先分類「屬於哪一層」，才不會拿錯的層級去修問題，例如把明明是工具不夠的問題，誤判成「加個新概念就好」
  source_quotes:
  - "先分類「屬於哪一層」的重要性在於，才不會拿錯的層級去修問題，例如把明明是工具不夠的問題，誤判成「加個新概念就好」。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: Patch：針對歸因完成的訊號生出一個候選新狀態，規則是一次候選修補只能動一層。一個假設需要好幾個互相依賴的 Content 物件才能完整實現時，可以一起更新，因為它們都屬於 Content 這同一層；財務案例裡「新增 Term:Channel 加它的 Mapping」（動 Content）與「新增 FX Convert 工具」（動 Tool）是兩個各自獨立的候選，不會合併成同時動兩層的修補
  source_quotes:
  - "針對歸因完成的訊號，真的動手生出一個修補方案，規則是**一次候選修補只能動一層**。"
  - "*\"For an attributed signature \\( \\sigma \\), the agent proposes \\( L'_t = \\text{patch}(L_t, \\sigma, \\alpha(\\sigma)) \\). Each candidate modifies one level only.\"*"
  - "如果一個假設需要好幾個**互相依賴**的 Content 物件才能完整實現，這些物件可以一起更新，這不違反「一次只動一層」，因為它們都屬於 Content 這同一層。"
  - "α 判定 Content → patch：新增 Term:Channel + Mapping"
  - "α 判定 Tool    → patch：新增 Tool 3: FX Convert"
  - "這是兩個**各自獨立**的候選修補，一個動 Content、一個動 Tool，不會合併成同時動兩層的修補。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c7
  role: mechanism
  text: Gate：候選和目前正式生效的父版本，拿同一份驗證題目 V、同樣的取樣設定與互動輪數上限各跑一次；打分函式要標記 backbone（驅動 agent 的底層 LLM），因為同一個候選換一個 LLM 來用，表現可能不一樣；候選的分數要比父版本高出至少門檻 τ，才會取代它，否則維持原狀。V 是從訓練 workload 切出來、專門保留給驗證用的那份。把其他變因全部鎖死，讓分數差異只可能來自 ontology 改了什麼
  source_quotes:
  - "**backbone（骨幹模型）** 指驅動這個 agent 的底層 LLM 本身"
  - "公式裡之所以要特別標記 backbone，是因為同一個 ontology 候選，換一個 LLM 來用，表現可能不一樣。"
  - "候選和目前正式生效的版本，拿同一份驗證題目、同樣的設定各跑一次；候選的分數要比現在的版本高出至少"
  - "才會取代它，否則維持原狀。"
  - "驗證用的題目集合，從訓練 workload 切出來、專門保留給驗證用的那份"
  - "「paired（配對）」的重點是：候選與父版本用完全相同的"
  - "完全相同的取樣設定、完全相同的互動輪數上限去跑。把其他變因全部鎖死，讓分數差異只可能來自 ontology 改了什麼。"
  anchor_type: 設計參數
  qualifiers:
  - text: 論文未公開實際的門檻 τ（blog 範例用的 τ = 5 是假設值）
    source_quote: "（\\( \\tau = 5 \\) 是假設值，論文未公開實際門檻）"
  importance: 2
  status: normal
- id: c8
  role: mechanism
  text: 照論文的公式，候選是逐一處理的：patch 吃一個訊號、吐出一個候選，gate 比的也是這一個候選與它的父版本；論文明講每一輪對應恰好一個通過的候選。第二輪拿來比較的父版本，是已經吸收了第一輪修補結果的版本
  source_quotes:
  - "照論文的公式，候選是逐一處理的，每一輪只對應一個訊號、一個候選。"
  - "patch 吃進去的是一個 \\( \\sigma \\)，吐出一個候選，gate 比的也是這一個候選與它的父版本，從頭到尾都是一對一。"
  - "明講每一輪對應恰好一個通過的候選。"
  - "第二輪拿來比較的父版本，是已經吸收了第一輪修補結果的版本，不是最原始的版本。"
  anchor_type: 部落格推論
  qualifiers:
  - text: 如果 analyze 在同一輪一次抓出好幾個訊號，論文完全沒說系統怎麼決定先處理哪一個、用什麼順序（blog 讀論文後的疑問）
    source_quote: "如果 analyze 在同一輪一次抓出好幾個訊號，論文完全沒說系統怎麼決定先處理哪一個、用什麼順序。"
  - text: blog 對「輪」的用法前後不一：符號表說 ontology 每被修補接受一次，輪數 t 才加 1
    source_quote: "第幾輪演化；ontology 每被修補接受一次，\\( t \\) 就加 1"
  - text: 但 blog 的示意時間線把被拒絕的候選也算成一輪（第 2 輪的候選只贏 3 分，被拒絕，正式版本維持不變）
    source_quote: "第 2 輪的 \\( \\sigma_2 \\)（缺幣別轉換能力）只贏 3 分，被拒絕，正式版本維持不變。"
  importance: 3
  status: normal
- id: c9
  role: mechanism
  text: 被拒絕的候選不會部署，它的訊號、介入內容與評估結果會被記錄下來，目的是避免重複無效的更新
  source_quotes:
  - "*\"Rejected candidates are not deployed, and their signatures, interventions, and evaluation outcomes are logged to avoid repeated ineffective updates.\"*"
  anchor_type: 設計參數
  qualifiers:
  - text: 這份日誌具體怎麼被下一輪的 patch 讀取、怎麼影響新候選的生成，論文沒有說
    source_quote: "這份日誌具體怎麼被下一輪的 patch 讀取、怎麼影響新候選的生成，論文沒有說。"
  importance: 4
  status: normal
- id: c10
  role: evidence
  text: 論文 Table 5（DDR-Bench，Traj-Wise）逐一拿掉演化迴圈的步驟：拿掉 Gate 掉 11.2 分（掉最多），拿掉 Attribution 掉 6.3，拿掉 Diagnose 掉 4.8，把 Patch stage 換成自由發揮式重寫掉 1.7
  source_quotes:
  - "**演化迴圈四步驟，拿掉各自掉多少分**（DDR-Bench，Traj-Wise，論文 Table 5）："
  - "Gate（驗證閘門） | −11.2（掉最多"
  - "Attribution（歸因判斷哪一層） | −6.3"
  - "Diagnose（找反覆失敗模式） | −4.8"
  - "Patch stage（換成自由發揮式重寫） | −1.7"
  anchor_type: 實驗結果
  comparison_target: 沒拿掉該步驟的完整演化迴圈（「拿掉各自掉多少分」）
  qualifiers:
  - text: 實驗部分 blog 只保留關鍵數字，沒有逐表細讀
    source_quote: "這部分我們沒有逐表細讀，判斷是架構層面的思路已經理解清楚，數字本身的增量價值有限。"
  importance: 2
  status: normal
- id: c11
  role: evaluation
  text: 為什麼 gate 最不能省：沒有閘門，壞的修補進得來、出不去；沒有它，任何局部修補機制都可能把壞的改動放進系統，而系統本身沒有機制把它撤銷
  source_quotes:
  - "沒有閘門，壞的修補進得來、出不去"
  - "沒有它，任何局部修補機制都可能把壞的改動放進系統，而系統本身沒有機制把它撤銷。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c12
  role: evidence
  text: 論文 Table 6 把三個可編輯層級限制成只准動一層：只准 Tool 層增益 +13.2、只准 Content 層 +8.7、只准 Schema 層 +3.6，三層都開放的完整版 +20.0；blog 的結論是三層互補，不能互相取代
  source_quotes:
  - "**三個可編輯層級，限制成只准動一層**（論文 Table 6）："
  - "只准 Tool 層 | +13.2"
  - "只准 Content 層 | +8.7"
  - "只准 Schema 層 | +3.6"
  - "三層都開放（完整版） | **+20.0**"
  - "三層互補，不能互相取代。"
  anchor_type: 實驗結果
  comparison_target: 同一張表內各組互比：只准動單一層的三組，對比三層都開放的完整版
  qualifiers:
  - text: +20.0 只取四個 backbone 的平均，和主結果表涵蓋六個 backbone 的範圍不同
    source_quote: "主結果表（表 1）涵蓋六個 backbone；後面消融實驗的 +20.0，則是只取四個 backbone 的平均。"
  importance: 3
  status: normal
- id: c13
  role: evidence
  text: 四個 backbone 加總，被接受的修補 Tool 層 6 次、Content 層 11 次、Schema 層 3 次，共 20 輪，正好等於被接受的總輪數，也支持「每一輪對應一個通過的候選」的讀法
  source_quotes:
  - "四個 backbone 加總，Tool 層被接受 6 次、Content 層 11 次、Schema 層 3 次，共 20 輪。"
  - "Tool 6 輪加 Content 11 輪加 Schema 3 輪，共 20 輪，正好等於被接受的總輪數，也支持這個讀法。"
  anchor_type: 實驗結果
  numeric_kind: non_comparative
  numeric_reason: 計數
  qualifiers:
  - text: 這是 DDR-Bench 上、四個 backbone 加總的分布
    source_quote: "（DDR-Bench，四個 backbone 加總）"
    source: figure_caption
  figures:
  - file: figures/evoontology/figure7.png
    article: evoontology
    src: figure7.png
    caption: 圖 5 — 被接受的演化增益在 Content、Tool、Schema 三種修補之間的分布（DDR-Bench，四個 backbone 加總）。（來源：原始論文 Figure 7。）
    sha256: b429456b39ceae7a1d8564e7936f9aa6c51c6308dffe710bdce43e62237885a3
  importance: 4
  status: pending_author_confirmation
- id: c13b
  role: evaluation
  text: blog 對 Schema 層級修補次數最少的解釋是：大多數時候問題出在知識內容不夠，而不是規則本身表達力不夠
  source_quotes:
  - "這也解釋了後面實驗裡 Schema 層級的修補次數最少：大多數時候問題出在知識內容不夠，而不是規則本身表達力不夠。"
  anchor_type: 部落格推論
  importance: 5
  status: normal
- id: c14
  role: mechanism
  text: 論文的評估用 Reciprocal Two-Fold Evaluation（split-and-swap）：把查詢切成兩份互斥資料，一份用來建置與演化（再切出 gate 用的驗證集），另一份在 ontology 凍結後才拿來算最終分數，再反過來跑一次，取兩個方向的平均分數，避免「用來建置系統的資料同時拿來評估系統」造成的樂觀偏誤
  source_quotes:
  - "這叫 **Reciprocal Two-Fold Evaluation**（split-and-swap）：兩份互斥資料互為訓練與測試，取平均分數，避免「用來建置系統的資料同時拿來評估系統」造成的樂觀偏誤。"
  - "gate 用的驗證集 V"
  - "Fold B（約 50 筆）→ 完全不碰，ontology 凍結後才拿來算最終分數"
  - "反過來再跑一次 B→A，最後 Score = (Score_{A→B} + Score_{B→A}) / 2"
  anchor_type: 設計參數
  qualifiers:
  - text: 論文原文只講了兩層切分，沒有把冷啟動、演化、驗證切成三塊分開；blog 給的切法比例是依論文敘述的推測
    source_quote: "論文原文只講了兩層切分，而且沒有把冷啟動、演化、驗證切成三塊分開：冷啟動用的資料與演化迴圈用的軌跡（agent 執行任務時留下的完整過程）來源，論文是混在一起講的。因此下面的比例，是我們依論文敘述的推測。"
  - text: 冷啟動用的查詢和演化迴圈用的軌跡是不是同一批，論文完全沒說
    source_quote: "這兩者是同一批約 35 筆查詢（依我們推測的切法）重複被使用，還是有先後次序或再切分，論文完全沒說。"
  importance: 3
  status: normal
- id: c15
  role: evaluation
  text: blog 認為 split-and-swap 是任何「系統會自動修改自己」的場景都該採用的驗證框架，可以遷移，不限於這篇論文的場景
  source_quotes:
  - "Reciprocal Two-Fold（split-and-swap）評估法，是任何「系統會自動修改自己」的場景都該採用的驗證框架"
  - "這是可以遷移的評估方法論，不限於這篇論文的場景。"
  anchor_type: 部落格判斷
  importance: 3
  status: normal
- id: c16
  role: evaluation
  text: blog 評價這個骨架（結構化知識層、從失敗軌跡歸因、驗證閘門）與同類「agent 自我演化知識庫或技能庫」論文在架構精神上同構，不是原創突破；blog 列出三個比較站得住腳的貢獻，其中一個是驗收閘門的具體設計：用「候選對父版本，同條件跑同一份驗證集」決定要不要接受修補，相對嚴謹
  source_quotes:
  - "核心骨架（結構化知識層、從失敗軌跡歸因、驗證閘門）與同類的「agent 自我演化知識庫或技能庫」論文"
  - "在架構精神上同構，不是原創突破。"
  - "比較站得住腳的貢獻有三個："
  - "backbone-conditional paired validation 這個驗收閘門的具體設計：用「候選對父版本，同條件跑同一份驗證集」決定要不要接受修補，相對嚴謹。"
  anchor_type: 部落格判斷
  importance: 3
  status: normal
```


---

## Concept Card: `clm-text-steering-and-skill-evolution`

---
id: clm-text-steering-and-skill-evolution
title: context 管理變成模型自己的行為後，不必改 harness 程式，用一段文字就能引導，也能讓另一個模型自動改寫這段文字；但證據只說明可控性與「有 skill 比沒 skill 好」，而用來挑 skill 的 dev 分數不能拿來報成績
type_hint: 方法
context_type: bound_to_source
sources:
- article: context-language-models
  article_title: "Context Language Models 解析：讓 agent 用 Bash 改自己的 context"
  url: https://datasciocean.com/paper-intro/context-language-models/
  sections:
  - context 爆了，誰來決定留什麼？CLM 讓模型自己改
  - 不動權重：用一段文字引導與演化管理策略
  - 一句話就能改變管理行為
  - 讓另一個模型自動改寫指令
  - 用來挑選的資料，不能用來報成績
  - 論文實際使用的三段引導指令
  - 零樣本、skill 演化、RL：三組互不重疊的證據
  - 論文摘要的宣稱，換成乾淨版本
  first_appearance: true
parent: null
related:
  - clm-context-as-editable-file
  - clm-results-tight-budget-not-across-the-board
  - skillopt-overview
  - skillopt-blind-acceptance-gate
  - propose-validate-reject-evolution-loop
  - skillzip-zip-on-write-prevent-redundancy
  - skillorchestra-skill-handbook
  - ctx2skill-self-play-method
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 既然 context 管理變成模型自己的行為，想改變它的策略，不必改 harness 程式，直接用文字告訴模型就行；再進一步，讓另一個模型看 agent 的成功與失敗紀錄，自動把這段文字改寫得更好，一輪輪重複；演化的目標是模型權重和 harness 都不動，只搜尋「哪段文字讓 agent 平均得分最高」
  source_quotes:
  - "既然 context 管理變成模型自己的行為，想改變它的策略，不必改 harness 程式，直接用文字告訴模型就行。"
  - "這一步讓另一個模型看 agent 的成功與失敗紀錄，自動把 \\( s \\) 改寫得更好，一輪輪重複。"
  - "目標是：模型權重和 harness 都不動，只搜尋「哪段文字讓 agent 平均得分最高」。"
  anchor_type: 設計參數
  qualifiers:
  - text: 引導實驗量的是「模型有沒有照指令做」，沒有報任務正確率，證明的是可控性，不是這些策略比較好
    source_quote: "這三個實驗量的是「模型有沒有照指令做」，沒有報任務正確率，所以證明的是可控性，不是這些策略比較好（我的觀察，論文沒有明講）。"
  - text: 演化的起點是「完全沒有指令」，量到的是「有 skill 比沒 skill 好」
    source_quote: "起點是「完全沒有指令」，所以量到的是「有 skill 比沒 skill 好」"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 這是 Context Language Models 論文的一部分。論文提出的 CLM 把模型當前的 context 鏡像成一個檔案，模型用 Bash 想改哪裡就改哪裡，改完立刻同步回它的 live context（下一輪真正餵給模型的那份 context）
  source_quotes:
  - "Context Language Models 這篇論文提出的做法叫 CLM：把模型當前的 context 鏡像成一個檔案，模型用 Bash 想改哪裡就改哪裡，改完立刻同步回它的 live context（下一輪真正餵給模型的那份 context）。"
  anchor_type: 設計參數
  qualifiers:
  - text: 這是介面設計，不是新演算法
    source_quote: "這是介面設計，不是新演算法。"
  importance: 2
  status: normal
- id: c2b
  role: context
  text: harness 是包在模型外面、負責跑 agent 迴圈與組裝每輪 context 的程式。目前的主流做法，是由 harness 用固定規則做摘要，或是給模型幾個預先設計好的壓縮工具
  source_quotes:
  - "目前的主流做法，是由 harness（包在模型外面、負責跑 agent 迴圈與組裝每輪 context 的程式）用固定規則做摘要，或是給模型幾個預先設計好的壓縮工具。"
  anchor_type: 背景說明
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 引導的做法是在 context 裡放一段指令或 skill 文件（skill 在這裡就是一份教模型怎麼做事的文字說明）；和論文 Eq. 2 唯一的差別，是模型多讀了這段文字，沒有任何新機制
  source_quotes:
  - "做法很直接：在 context 裡放一段指令或 skill 文件（skill 在這裡就是一份教模型怎麼做事的文字說明）。和 Eq. 2 唯一的差別，是模型多讀了這段文字；它沒有任何新機制。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c4
  role: evidence
  text: 論文用 BrowseComp-Plus 的題目與 Claude 4.6 Sonnet，各用一句附加在任務訊息後面的指令測三種行為：「超過 Y tokens 就壓縮到約 4K」，Y 設 16K／24K／32K，第一次壓縮時的 context 大小（中位數）約在 16.0K／23.6K／30.9K，貼著指令走；「只在子任務邊界壓縮」，邊界附近兩輪內有壓縮的比例從 0.40 升到 0.88；「每次編輯前先備份到新資料夾」，編輯前有完整備份的比例從 0.00 升到 0.68
  source_quotes:
  - "論文用 BrowseComp-Plus 的題目與 Claude 4.6 Sonnet，各用一句附加在任務訊息後面的指令，測三種行為"
  - "超過 \\( Y \\) tokens 就壓縮到約 4K | 壓縮時機 | 第一次壓縮時的 context 大小（中位數） | \\( Y \\) 設 16K／24K／32K，第一次壓縮約在 16.0K／23.6K／30.9K，貼著指令走"
  - "只在子任務邊界壓縮 | 壓縮位置 | 邊界附近兩輪內有壓縮的比例 | 0.40 升到 0.88"
  - "每次編輯前先備份到新資料夾 | 備份習慣 | 編輯前有完整備份的比例 | 0.00 升到 0.68"
  anchor_type: 實驗結果
  comparison_target: 指令設定的門檻 Y（壓縮時機）；無指令對照組（0.40、0.00）
  qualifiers:
  - text: 備份實驗的設定是 16,000 tokens 預算、200 道題
    source_quote: "指令三：備份…設定：16,000 tokens 預算，200 道題，其中 91 道配對分析。"
  - text: 子任務邊界實驗的設定是四個問題串在同一個 session、24,000 tokens 預算
    source_quote: "指令二：子任務邊界壓縮…設定：四個問題串在同一個 session，24,000 tokens 預算、1,000 輪上限，每個條件 189 個 session，其中 131 個在 session 內含有子任務邊界。"
  - text: 壓縮時機實驗的設定是 48,000 tokens 預算、200 輪上限、30 道較長的題目
    source_quote: "指令一：壓縮時機…設定：48,000 tokens 預算、200 輪上限，30 道較長的題目（輪數在無指令時達到第 60 百分位以上）。"
  - text: 量的是「模型有沒有照指令做」，沒有報任務正確率，證明的是可控性，不是這些策略比較好
    source_quote: "這三個實驗量的是「模型有沒有照指令做」，沒有報任務正確率，所以證明的是可控性，不是這些策略比較好（我的觀察，論文沒有明講）。"
  - text: 指令一和二都直接寫出了 context 檔案的路徑並附上具體做法的範例，比「一句話」更具體
    source_quote: "指令一和二都直接寫出了 context 檔案的路徑，並且附上具體做法的範例。所以這些指令比「一句話」更具體，是帶範例的操作說明。"
  - text: 指令一的實驗裡，模型知道自己用了多少，是 harness 把大小餵給它的；blog 推論指令一的成功有一部分要歸功於這個提示
    source_quote: "這個實驗裡模型知道自己用了多少，是 harness 把大小餵給它的，不是模型自己感知的。推論：指令一的成功有一部分要歸功於這個提示。"
  figures:
  - file: figures/context-language-models/figure7.png
    article: context-language-models
    src: figure7.png
    caption: 圖 6 — 一句話就能改變 context 管理策略：灰色是無指令對照，藍色是有指令的設定。（來源：原始論文 Figure 7。）
    sha256: c04d5d00b153bd41ddaa80183b3f4f3ee97bed582f638d460db189d9f8ca449f
  importance: 4
  status: normal
- id: c5
  role: evaluation
  text: blog 的觀察：這三個引導實驗量的是「模型有沒有照指令做」，沒有報任務正確率，所以證明的是可控性，不是這些策略比較好
  source_quotes:
  - "這三個實驗量的是「模型有沒有照指令做」，沒有報任務正確率，所以證明的是可控性，不是這些策略比較好（我的觀察，論文沒有明講）。"
  anchor_type: 部落格判斷
  importance: 5
  status: normal
- id: c6
  role: evaluation
  text: 指令 s 就放在 context 裡，而模型能改寫整份 context；它能不能把指令自己刪掉，論文沒有討論
  source_quotes:
  - "指令 \\( s \\) 就放在 context 裡，而模型能改寫整份 context。它能不能把指令自己刪掉？論文沒有討論。"
  anchor_type: 部落格判斷
  importance: 6
  status: normal
- id: c7
  role: mechanism
  text: 演化一輪的流程：目前的 skill 在訓練集跑 rollout（讓 agent 實際把整條任務跑完）；proposer（負責改寫 skill 的另一個模型）讀這些成功與失敗的軌跡，寫出多份新 skill 候選；候選先在 6 題訓練題初篩，過關再跑 12 題，最後在 102 題的開發集（dev）評分；選出下一輪的 skill，連續 5 次提案沒進步就停；最終 skill 在測試集（test）只評一次
  source_quotes:
  - "目前的 skill 在訓練集跑 rollout（讓 agent 實際把整條任務跑完）。"
  - "proposer（負責改寫 skill 的另一個模型）讀這些成功與失敗的軌跡，寫出多份新 skill 候選。"
  - "候選先在 6 題訓練題初篩，過關再跑 12 題，最後在 102 題的開發集（dev）評分。"
  - "選出下一輪的 skill，重複；連續 5 次提案沒進步就停。"
  - "最終 skill 在測試集（test）只評一次。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 規格上限
  importance: 7
  status: normal
- id: c8
  role: context
  text: 演化有兩種設定：assisted evolution 是 Qwen3.6-27B 當 agent、Claude Fable 5.1 當 proposer；self-evolution 是 Opus 5 同時當 agent 和 proposer
  source_quotes:
  - "兩種設定：assisted evolution 是 Qwen3.6-27B 當 agent、Claude Fable 5.1 當 proposer；self-evolution 是 Opus 5 同時當 agent 和 proposer。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 8
  status: normal
- id: c9
  role: evidence
  text: KV Store 任務、assisted 設定：起點完全沒有管理指令時 dev 22.3%、test 38.3%；演化後選出的 skill dev 83.8%、test 74.2%。dev 是用來挑 skill 的題目，test 是定案後才評一次、沒參與挑選的題目
  source_quotes:
  - "KV Store 任務、assisted 設定的結果如下。dev 是用來挑 skill 的題目，test 是定案後才評一次、沒參與挑選的題目："
  - "起點：完全沒有管理指令 | 22.3% | 38.3%"
  - "演化後選出的 skill | 83.8% | 74.2%"
  anchor_type: 實驗結果
  comparison_target: 起點：完全沒有管理指令
  qualifiers:
  - text: 這是 32K 預算下的結果
    source_quote: "圖 7 — KV Store（32K 預算）上的 skill 演化。Assisted 用 Qwen3.6-27B 搭配 Claude Fable 5.1 當 proposer，self-evolution 由 Opus 5 兼任兩個角色。（來源：原始論文 Figure 8。）"
    source: figure_caption
  - text: 起點是「完全沒有指令」，量到的是「有 skill 比沒 skill 好」；沒有演化出的 skill 與人手寫 skill 在同一個模型上的比較
    source_quote: "起點是「完全沒有指令」，所以量到的是「有 skill 比沒 skill 好」；我讀到的部分沒有演化出的 skill 全文，也沒有它與人手寫 skill 在同一個模型上的比較。"
  figures:
  - file: figures/context-language-models/figure8.png
    article: context-language-models
    src: figure8.png
    caption: 圖 7 — KV Store（32K 預算）上的 skill 演化。Assisted 用 Qwen3.6-27B 搭配 Claude Fable 5.1 當 proposer，self-evolution 由 Opus 5 兼任兩個角色。（來源：原始論文 Figure 8。）
    sha256: ce04d2ade4a1da8d9e18459598e6d28cd34d0ed257a9caac6a88be5d35753c64
  importance: 9
  status: normal
- id: c10
  role: evaluation
  text: 論文摘要的「最多提升 35.9 點」，剛好是 74.2 − 38.3，也就是 KV Store 單一任務、assisted 設定下 test 的最好結果；起點是「完全沒指令」，不是對人手寫 skill
  source_quotes:
  - "論文摘要的「最多提升 35.9 點」，剛好是 74.2 − 38.3，也就是 KV Store 單一任務、assisted 設定下 test 的最好結果（我的計算）。"
  - "KV Store 單一任務，test 38.3 到 74.2；起點是「完全沒指令」，不是對人手寫 skill"
  anchor_type: 部落格考證
  comparison_target: 起點：完全沒有管理指令（test 38.3%）
  qualifiers:
  - text: 這是 32K 預算下的結果
    source_quote: "圖 7 — KV Store（32K 預算）上的 skill 演化。Assisted 用 Qwen3.6-27B 搭配 Claude Fable 5.1 當 proposer，self-evolution 由 Opus 5 兼任兩個角色。（來源：原始論文 Figure 8。）"
    source: figure_caption
  figures:
  - file: figures/context-language-models/figure8.png
    article: context-language-models
    src: figure8.png
    caption: 圖 7 — KV Store（32K 預算）上的 skill 演化。Assisted 用 Qwen3.6-27B 搭配 Claude Fable 5.1 當 proposer，self-evolution 由 Opus 5 兼任兩個角色。（來源：原始論文 Figure 8。）
    sha256: ce04d2ade4a1da8d9e18459598e6d28cd34d0ed257a9caac6a88be5d35753c64
  importance: 10
  status: normal
- id: c11
  role: evidence
  text: 其他三個任務，文字只給 dev 數字：Needle Retention 97.6% 到 100.0%、Sudoku Sketchpad 45.3% 到 65.8%、Log Triage 0.0% 到 100.0%
  source_quotes:
  - "其他三個任務，文字只給 dev 數字：Needle Retention 97.6% 到 100.0%、Sudoku Sketchpad 45.3% 到 65.8%、Log Triage 0.0% 到 100.0%。"
  anchor_type: 實驗結果
  comparison_target: 各任務演化前的起點（dev）
  qualifiers:
  - text: dev 同時被用來選 skill，所以偏樂觀
    source_quote: "dev 同時被用來選 skill，所以偏樂觀。"
  importance: 11
  status: normal
- id: c12
  role: evidence
  text: self-evolution 設定下，Opus 5 起點就在 94% 到 100% 之間，演化後的 skill 要嘛在同樣準確率下降低成本，要嘛再提升準確率
  source_quotes:
  - "self-evolution：Opus 5 起點就在 94% 到 100% 之間，演化後的 skill 要嘛在同樣準確率下降低成本，要嘛再提升準確率。"
  anchor_type: 實驗結果
  comparison_target: Opus 5 演化前的起點
  importance: 12
  status: normal
- id: c13
  role: mechanism
  text: 用來挑選的資料不能用來報成績：在 dev（開發集）上試很多候選，再報最高的那個，分數會系統性偏高，因為挑的是「在這批題目上最幸運的」；這個現象叫 selection effect（也稱贏家的詛咒）
  source_quotes:
  - "在 dev（開發集）上試很多候選，再報最高的那個，分數會系統性偏高，因為挑的是「在這批題目上最幸運的」。"
  - "這個現象叫 selection effect（也稱贏家的詛咒）。"
  anchor_type: 背景說明
  importance: 13
  status: normal
- id: c14
  role: anchor
  text: 自編例子：100 份候選的真實水準都是 70%，dev 有 102 題，標準誤（量測雜訊的大小，約為真實準確率乘上錯誤率、除以題數再開根號）約 4.5 個百分點；100 份裡的最高分，期望值約高出 2.5 個標準誤，dev 上看起來約 81%，但真實仍是 70%
  source_quotes:
  - "量測本身有雜訊，標準誤（SE）衡量這個雜訊有多大，大約是真實準確率乘上錯誤率、除以題數，再開根號："
  - "自編例子：100 份候選的真實水準都是 70%，\\( n = 102 \\)，SE 約 4.5 個百分點。100 份裡的最高分，期望值約高出 2.5 個 SE，也就是 dev 上看起來約 81%，但真實仍是 70%。"
  anchor_type: 部落格舉例
  comparison_target: 候選的真實水準 70%
  importance: 14
  status: normal
- id: c15
  role: evaluation
  text: KV Store（assisted 設定）就是實例：dev 上從 22.3% 升到 83.8%（+61.5 點），定案後在沒參與挑選的 test 上只有 38.3% 到 74.2%（+35.9 點）
  source_quotes:
  - "論文的實例在 skill 演化那一節：KV Store（assisted 設定）dev 上從 22.3% 升到 83.8%（+61.5 點），定案後在沒參與挑選的 test 上只有 38.3% 到 74.2%（+35.9 點）。"
  anchor_type: 部落格考證
  comparison_target: 同一次演化的 dev 增幅對 test 增幅（+61.5 點對 +35.9 點）
  qualifiers:
  - text: 這是 32K 預算下的結果
    source_quote: "圖 7 — KV Store（32K 預算）上的 skill 演化。Assisted 用 Qwen3.6-27B 搭配 Claude Fable 5.1 當 proposer，self-evolution 由 Opus 5 兼任兩個角色。（來源：原始論文 Figure 8。）"
    source: figure_caption
  figures:
  - file: figures/context-language-models/figure8.png
    article: context-language-models
    src: figure8.png
    caption: 圖 7 — KV Store（32K 預算）上的 skill 演化。Assisted 用 Qwen3.6-27B 搭配 Claude Fable 5.1 當 proposer，self-evolution 由 Opus 5 兼任兩個角色。（來源：原始論文 Figure 8。）
    sha256: ce04d2ade4a1da8d9e18459598e6d28cd34d0ed257a9caac6a88be5d35753c64
  importance: 15
  status: normal
- id: c16
  role: mechanism
  text: 可遷移的規則：嘗試的候選越多，dev 數字越膨脹，要報成績就用沒參與挑選的 test；看到任何「取最好的一次」的數字都要打折，例如 best-of-three；任何自動優化 prompt、skill、超參數的迴圈都適用，不限於這篇論文
  source_quotes:
  - "嘗試的候選越多，dev 數字越膨脹。要報成績就用沒參與挑選的 test。"
  - "看到任何「取最好的一次」的數字都要打折，例如 best-of-three（EdgeBench 就是）。"
  - "任何自動優化 prompt、skill、超參數的迴圈都適用，不限於這篇論文。"
  anchor_type: 部落格判斷
  importance: 16
  status: normal
- id: c17
  role: evaluation
  text: skill 演化證明的是「有 skill 比沒 skill 好」，不是「演化出的 skill 比人手寫的好」；「演化後的 CLM 在 EdgeBench 這類長時間任務上更強」，論文沒有這組實驗。blog 的結論是：skill 演化說的是「可學習性」，不是「更強」
  source_quotes:
  - "但起點是「完全沒有管理指令」，所以證明的是「有 skill 比沒 skill 好」，不是「演化出的 skill 比人手寫的好」。"
  - "兩者都沒有在長時間任務上驗證：「訓練或演化後的 CLM，在 EdgeBench 這類任務上更強」，論文沒有這組實驗。"
  - "結論是：RL 與 skill 演化說的是「可學習性」，不是「更強」。"
  anchor_type: 部落格判斷
  importance: 17
  status: normal
```


---

## Concept Card: `harness-tuning-controlled-experiment`

---
id: harness-tuning-controlled-experiment
title: 調校 Agent 外殼要像做受控實驗：分軌診斷、實跑留證據，無法歸因就老實標 confounded
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: harness2
    article_title: "HARNESS² 論文導讀：開放世界的雙層遞迴 Agent 外殼優化，不靠標準答案也能越改越強"
    url: https://datasciocean.com/paper-intro/harness2/
    sections:
      - 一、問題背景：開放世界的兩道牆
      - 三、核心方法：雙層遞迴架構詳解
      - 3.1 任務層遞迴：對比式改進步驟（Propose → Probe → Compose）
      - 3.4 改殼層遞迴：經驗反思器與 Append-only 經驗庫
      - 4.1 主戰果與基線對照
      - 4.2 最具工程價值的消融實驗
      - 4.4 線上算力帳與工程逃生通道
      - 五、值得帶走的 3 項實務工程啟發
    first_appearance: true
parent: null
related:
  - harness2-two-level-recursion
  - harness-component-cost-tiers
  - harness2-results-cost-and-deployment
  - evoontology-evolution-loop-gate-first
  - propose-validate-reject-evolution-loop
  - skillopt-batch-evidence-minibatch
  - adaptive-data-reuse-winners-curse
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 調校 Agent 要像做受控實驗：把流程工具問題（INV）和領域專業知識問題（DOM）分開修補；每條新改動都要能指認出軌跡出錯的瞬間，沒證據就維持原外殼（KEEP_BASE）；一次改多處、無法隔離功勞時，誠實標記 confounded 或 NO_ENTRY，絕不把假因果寫進團隊知識庫
    source_quotes:
      - "**調校 Agent 要像做受控實驗：分軌診斷、留證據、承認 `confounded`**"
      - "將流程工具問題（INV）與領域專業知識問題（DOM）分開修補；每條新改動都要能指認出軌跡出錯瞬間，沒證據就維持 `KEEP_BASE`；一次改多處導致無法隔離功勞時，誠實標記 `confounded` 或 `NO_ENTRY`，絕不把假因果寫進團隊知識庫。"
    anchor_type: 部落格判斷
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 這個原則來自 HARNESS²：它在不重播已完成任務的線上任務流中，於測試當下、沒有標準答案的情況下自動修改 Agent 的執行外殼（系統提示詞、硬性護欄、Skills、確定性腳本、中介層等包在凍結模型外的那層），每題交卷後再把實證有效的元件與教訓存進改殼經驗庫，供之後的任務借用
    source_quotes:
      - "HARNESS² 在不重播已完成任務的線上任務流（one-pass deployment stream）中運行"
      - "**第一道牆：測試時缺乏標準答案（No Ground-Truth Verifiers）**"
      - "交卷後再啟動**改殼層遞迴**，將實證有效的元件與教訓更新至"
      - "經驗庫唯讀掛載供 Propose（主要）與 Compose（輔助）查閱"
      - "即使底層模型權重完全凍結（frozen），包覆在模型外圍的執行外殼——系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 直接讓單一編輯器讀完失敗軌跡就改外殼，最常遇到兩個災難：一是把「通用流程疏失」和「專業領域缺漏」混在一起亂改；二是改完未經實測就上線，常駐文字過肥，導致模型提早耗盡步數而空交卷
    source_quotes:
      - "直接讓單一編輯器讀完失敗軌跡就改外殼，最常遇到兩個災難：一是把「通用流程疏失」與「專業領域缺漏」混在一起亂改；二是改完未經實測就上線，常駐文字過肥導致模型提早耗盡步數而空交卷。"
    anchor_type: 原作者解讀
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: HARNESS² 的對策是把單次改殼拆成受控 A/B 實驗的三階段：Propose（分軌提案）、Probe（控制變因探測：把提案放回同一個凍結模型實跑）、Compose（證據導向合成：只合併有軌跡證據的改動）
    source_quotes:
      - "HARNESS² 把單次改殼拆成受控 A/B 實驗的三階段——**Propose（分軌提案）→ Probe（控制變因探測）→ Compose（證據導向合成）**"
      - "放回同一凍結模型實跑探測後，再由合成器只合併有軌跡證據的 4 項改動"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: anchor
    text: 論文的 JobBench 影視製片對帳任務中，基準外殼只拿 43.1 分，軌跡暴露出沒先跨檔對帳、也沒重開驗收；通則派補上硬護欄與檢查空白公式的腳本，領域派補上對帳 SOP 與字串金額清洗提醒，實跑探測後合成器只合併有軌跡證據的 4 項改動，分數拉到 77.8（+34.7）
    source_quotes:
      - "以論文中的 **JobBench 影視製片對帳任務**（Producers task1）為例：基準外殼"
      - "最初只拿到 **43.1 分**，軌跡暴露出沒先跨檔對帳、也沒重開驗收兩大問題；系統先拆分 **INV 通則派**（補上硬護欄 C2 與檢查空白公式的腳本 C7）與 **DOM 領域派**（補上對帳 SOP C6 與字串金額清洗提醒 C4），放回同一凍結模型實跑探測後，再由合成器只合併有軌跡證據的 4 項改動，一舉將分數拉升至 **77.8 分（+34.7）**。"
    anchor_type: 實驗結果
    comparison_target: 同一題的基準外殼（43.1 分）
    qualifiers:
      - text: 這是單一任務的案例
        source_quote: "以論文中的 **JobBench 影視製片對帳任務**（Producers task1）為例"
    importance: 2
    status: normal

  - id: c6
    role: mechanism
    text: 合成器明確拒絕「看起來像好習慣」的空泛理由：某項改動若造成交白卷就直接丟棄，證據不足時更鼓勵直接保留原外殼（KEEP_BASE）
    source_quotes:
      - "合成器明確拒絕「看起來像好習慣」的空泛理由——若某項改動造成交白卷直接丟棄，證據不足時更鼓勵直接選擇 `KEEP_BASE`。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c7
    role: evidence
    text: 機制消融證實分軌、合成與經驗庫缺一不可：把 INV／DOM 分軌換成通用編輯器，WorkBuddy 掉 2.9 分、JobBench 掉 3.7 分；拔掉改殼經驗庫掉 3.1 與 1.8 分；跳過合成直接二選一掉 1.6 與 1.9 分
    source_quotes:
      - "機制消融（Table 3，"
      - "證實三個核心設計缺一不可：拔掉**改殼經驗庫**使 WorkBuddy 掉 **3.1 分**、JobBench 掉 **1.8 分**；把 INV/DOM 分軌換成通用編輯器（w/o scoping）使 WorkBuddy 掉 **2.9 分**、JobBench 狂掉 **3.7 分**；跳過合成直接二選一（w/o composition）則掉 **1.6** 與 **1.9 分**。"
    anchor_type: 實驗結果
    comparison_target: 同配置下的完整版 HARNESS²
    qualifiers:
      - text: 這組消融以 Gemini 3.5 Flash 加 OpenCode 外殼、探索預算 k = 1 測得
        source_quote: "以 Gemini 3.5 Flash + OpenCode 為例，機制消融（Table 3，"
    importance: 2
    status: normal

  - id: c8
    role: evidence
    text: 缺乏對比探測與經驗庫的線上基線容易翻車：只檢索記憶、不改外殼的 ReasoningBank 在程式任務最低倒扣 6.6 分；沒有分軌也沒有經驗庫的 Harness Scaling，在 12 組配置中有 7 組輸給未改版基準
    source_quotes:
      - "在缺乏標準答案下，缺乏對比探測與經驗庫的線上基線極易翻車——只檢索記憶不改外殼的 ReasoningBank 在程式任務最低倒扣 **6.6 分**，無分軌無經驗庫的 Harness Scaling 更在 12 組配置中有 **7 組輸給未改版基準**。"
    anchor_type: 實驗結果
    comparison_target: 未改版的基準外殼
    importance: 3
    status: normal

  - id: c9
    role: evidence
    text: 不跑實測、也沒有經驗庫就直接盲改基礎外殼，WorkBuddy-Bench Code 從 73.4 掉到 63.2（-10.2）、Web 從 69.9 掉到 65.0（-4.9）；同樣直接改殼、但掛上累積好的經驗庫，三個領域都高於基準
    source_quotes:
      - "沒有執行證據與經驗庫就盲改基礎外殼，WorkBuddy-Bench Code 的分數反而從 **73.4 暴跌至 63.2（-10.2）**"
      - "初始基準外殼（Base harness） | 73.4 | 69.9 | 74.0"
      - "無經驗庫直接盲改（w/o library） | 63.2（**-10.2**） | 65.0（**-4.9**） | 77.1（**+3.1**）"
      - "掛載"
      - "累積之經驗庫 | 73.8（**+0.4**） | 72.6（**+2.7**） | 77.5（**+3.5**）"
    anchor_type: 實驗結果
    comparison_target: 初始基準外殼（WB-code 73.4、WB-web 69.9、WB-office 74.0）
    qualifiers:
      - text: 盲改並非每個領域都退步：Office 反而從 74.0 升到 77.1（+3.1）
        source_quote: "無經驗庫直接盲改（w/o library） | 63.2（**-10.2**） | 65.0（**-4.9**） | 77.1（**+3.1**）"
      - text: 這組數字是 Gemini 3.5 Flash 加 OpenCode、完全不跑基準與 Probe 的線上直接改殼設定
        source_quote: "線上直接改殼設定（完全不跑基準與 Probe，3.5 Flash + OpenCode）"
    figures:
      - file: figures/harness2/fig7-library-transfer.png
        article: harness2
        src: fig7-library-transfer.png
        caption: Figure 7｜改殼層遞迴效果：左圖為不跑探測、直接查經驗庫改殼的表現；右圖為將 JobBench 經驗庫跨基準遷移至 WorkBuddy-Bench 的收益（原論文 Figure 7）。
        sha256: 5dc0e09a9234b873b3a973ae0cd18ae1745553429f805626e28b5a5cb78989b0
    importance: 3
    status: normal

  - id: c10
    role: mechanism
    text: 交卷後的經驗反思器不只看被盲選裁判挑中交卷的那份，而是比對每個候選的 diff 與軌跡，逐元件標 helped、hurt、no observed effect 或 confounded；只要同時更動多個元件、無法隔離功勞就強制標 confounded，只有歸因有紮實的行為對比證據時才寫一條教訓，否則輸出 NO_ENTRY
    source_quotes:
      - "**「被盲選挑中的候選，並不是唯一的證據」**。反思器無視最終勝負，直接比對每個候選的 diff 與軌跡"
      - "標記 `helped`、`hurt`、`no observed effect` 或最關鍵的 **`confounded`（因素混淆）**。只要同時更動多個元件導致無法隔離功勞，就強制標記 `confounded`"
      - "唯有歸因表具備紮實行為對比證據（不能只靠 `confounded`）才提煉一條粒度適中的跨任務模式，否則輸出 `NO_ENTRY`"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c11
    role: evaluation
    text: 老實承認無法歸因很有價值，瞎猜出來的假因果會毒害後續所有任務
    source_quotes:
      - "老實承認無法歸因很有價值，瞎猜假因果會毒害後續所有任務。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```


---

## Concept Card: `harness2-two-level-recursion`

---
id: harness2-two-level-recursion
title: HARNESS² 把解任務的外殼和學改殼的外殼拆開：每題從乾淨外殼重來，跨任務只累積實證過的經驗
type_hint: 方法
context_type: bound_to_source
sources:
  - article: harness2
    article_title: "HARNESS² 論文導讀：開放世界的雙層遞迴 Agent 外殼優化，不靠標準答案也能越改越強"
    url: https://datasciocean.com/paper-intro/harness2/
    sections:
      - 一、問題背景：開放世界的兩道牆
      - 二、執行外殼的編輯面：8 種元件與成本分層
      - 三、核心方法：雙層遞迴架構詳解
      - 3.1 任務層遞迴：對比式改進步驟（Propose → Probe → Compose）
      - 3.2 擴大探索預算（k > 1）：平行遞迴 vs. 序列遞迴
      - 3.3 最後一關：盲選裁判（Final Selector）與渲染盲區
      - 3.4 改殼層遞迴：經驗反思器與 Append-only 經驗庫
      - 4.5 綜合評價：核心強項 vs. 無法迴避的硬傷
    first_appearance: true
parent: null
related:
  - harness-tuning-controlled-experiment
  - harness-component-cost-tiers
  - harness2-results-cost-and-deployment
  - skillzip-zip-on-write-prevent-redundancy
  - rrsi-proposal-acceptance-guardrails
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: HARNESS² 把外殼優化拆成兩層遞迴：面對每個新任務，先重置回乾淨的初始外殼，在改進外殼凍結的條件下做任務層遞迴、當場客製化這題的外殼；交卷後再做改殼層遞迴，把實證有效的元件與教訓更新進改進外殼，跨任務只累積實證經驗
    source_quotes:
      - "核心由兩層耦合的遞迴構成"
      - "系統先重置回乾淨的"
      - "條件下進行**任務層遞迴**；交卷後再啟動**改殼層遞迴**，將實證有效的元件與教訓更新至"
      - "**即時客製化當下外殼，跨任務只累積實證經驗**"
    anchor_type: 設計參數
    importance: 1
    status: normal

  - id: c2
    role: context
    text: 它要解決的是開放世界裡讓 Agent 自主演化外殼會撞上的兩道牆：測試當下沒有標準答案能驗證改得對不對，改殼變成賭博；以及改殼經驗無法跨任務累積——每題重頭來過的方法交卷就丟掉心得，直接繼承上一題執行外殼的方法則會在任務分布偏移時，讓為特定欄位名或單一法規寫死的補丁淪為雜訊
    source_quotes:
      - "**第一道牆：測試時缺乏標準答案（No Ground-Truth Verifiers）**"
      - "缺乏客觀驗證訊號會讓改殼變成賭博"
      - "**第二道牆：改殼經驗無法跨任務累積（Task-Specific RSI Fails to Generalize）**。無狀態的單題改殼（如 Harness Scaling）每題重頭來過，交卷就丟掉所有心得；而直接繼承上一題執行外殼的方法（如 TTHE），一旦任務分布偏移，為特定欄位名或單一法規寫死的特化補丁就會瞬間淪為雜訊"
    anchor_type: 背景說明
    importance: 2
    status: normal

  - id: c3
    role: context
    text: 這裡的「執行外殼」是包在權重凍結模型外的那層：系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層；HARNESS² 把它暴露成 8 種可編輯元件，每種都掛成執行環境裡的獨立檔案，因此任何一次改殼本質上都是一份檔案 diff
    source_quotes:
      - "即使底層模型權重完全凍結（frozen），包覆在模型外圍的執行外殼——系統提示詞、硬性護欄、記憶、Skills、工具指引、確定性腳本、子代理編排與中介層"
      - 'HARNESS² 將執行期外殼暴露為 **\(K = 8\) 種可編輯元件**。每一項元件都直接掛載為執行環境中的獨立檔案，因此任何一次外殼修改本質上都是一份乾淨的檔案 `diff`'
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal

  - id: c4
    role: mechanism
    text: 任務層的單次改殼拆成受控 A/B 實驗的三階段：Propose 分成通則派（INV）與領域派（DOM）兩軌提案，Probe 把提案放回同一個凍結模型實跑探測，Compose 只合併有軌跡證據的改動；證據不足時鼓勵直接保留原外殼（KEEP_BASE）
    source_quotes:
      - "HARNESS² 把單次改殼拆成受控 A/B 實驗的三階段——**Propose（分軌提案）→ Probe（控制變因探測）→ Compose（證據導向合成）**"
      - "系統先拆分 **INV 通則派**"
      - "與 **DOM 領域派**"
      - "放回同一凍結模型實跑探測後，再由合成器只合併有軌跡證據的 4 項改動"
      - "證據不足時更鼓勵直接選擇 `KEEP_BASE`"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c5
    role: mechanism
    text: 願意多花測試時算力時，可把探索預算 k 加大，走平行遞迴（先跑 k 次基準形成共享基準池，讓全部編輯器看完整基準池，以區分系統性缺陷與抽樣雜訊，再由 k 個合成器各自混搭）或序列遞迴（把同樣算力改排成一輪接一輪的深度接力）；同一個 k 下兩者算力帳完全對齊，以 k = 3 為例都恰好消耗 12 次執行器 rollout、6 個改殼編輯器與 3 個外殼合成器
    source_quotes:
      - "兩者在相同預算"
      - "下的算力帳完全對齊——以"
      - "為例，兩者都消耗恰好 **12 次執行器 rollout、6 個改殼編輯器與 3 個外殼合成器**"
      - '讓全部 \(2k\) 個編輯器同時看完整 \(B\)，以區分「系統性缺陷」與「抽樣雜訊」'
      - "**序列遞迴（Iterative Refinement）**：將相同算力改排為深度接力"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 3
    status: normal

  - id: c6
    role: mechanism
    text: 平行模式下同模型、同證據池的多個合成器不會產出相同外殼，blog 的解釋是每個合成器都是多步驟的 Agentic Session，加上 Prompt 3 的「反共識」指令（不追求共識答案，而是堅持自己能辯護的外殼），自然產生路徑分化
    source_quotes:
      - "為何同模型、同證據池不會產出相同外殼？因為每個合成器都是多步驟 Agentic Session，在非零採樣溫度下（原文未說明具體 temperature 數值，推論為非零值）加上 Prompt 3 的「**反共識**」指令"
      - "自然產生路徑分化"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 名稱
    qualifiers:
      - text: 原文未說明採樣溫度的具體數值，「非零溫度」是 blog 的推論
        source_quote: "原文未說明具體 temperature 數值，推論為非零值"
    importance: 4
    status: normal

  - id: c7
    role: mechanism
    text: k 大於 1 時，最後由盲選裁判從多份已執行的候選中盲選 1 份交卷：裁判只看得到任務說明、原始輸入素材與匿名洗牌、渲染成 Markdown 的候選成品，看不到外殼、軌跡與分數，必要時可挑回未修改的基準成品；評斷優先序依次是交付完整度、格式服從度、事實忠實度、內部一致性、實務可用性、完成度
    source_quotes:
      - "最終由**盲選裁判**從"
      - "份已執行狀態中盲選 1 份交卷。裁判的工作目錄嚴格隔離，只能看到 `context/task.md`、`context/source/`（原始輸入素材）與匿名洗牌後的 `context/candidates/<random_id>.md`（渲染成 Markdown 的候選成品），完全看不到外殼、軌跡與分數，且 Prompt 5 明確鼓勵在必要時挑回未修改基準成品。裁判嚴格依六條優先序評斷：**交付完整度 → 格式服從度 → 事實忠實度 → 內部一致性 → 實務可用性 → 完成度**"
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    qualifiers:
      - text: 進入盲選的候選精確組成，原文未說明
        source_quote: "**原文未說明**：進入盲選的"
    importance: 3
    status: normal

  - id: c8
    role: evaluation
    text: 盲選只看渲染、過長還會截斷的成品，無法跑隱藏測試，有真實天花板：論文的失敗案例中，WB-code 某題候選有 95、85、85、80、55 分五個版本，裁判卻因 55 分那份外觀最簡潔完整而選了它；WB-web 某題 5 個候選有 4 個滿分 100，裁判卻挑了漏掉全域狀態檢查的 70 分版本；同模型產出的多個候選也容易集體陷入相同的錯誤前提
    source_quotes:
      - "這種「只看渲染截斷成品、無法跑隱藏測試」存在真實天花板：Figure 14 坦承在 WB-code 某題中，候選池有 95、85、85、80 與 55 分五個版本，裁判卻因 55 分外觀「最簡潔完整」而誤選；在 WB-web 某題中，5 個候選有 4 個滿分 100，裁判卻挑了漏掉全域狀態檢查的 70 分版本。"
      - "同模型多個候選也易集體陷入相同錯誤前提"
    anchor_type: 實驗結果
    comparison_target: 同一題候選池中被裁判捨棄的較高分候選
    figures:
      - file: figures/harness2/fig14-failure-cases.png
        article: harness2
        src: fig14-failure-cases.png
        caption: Figure 14｜遞迴改殼的九個失敗案例分析，揭露盲選挑到較弱候選與同模型共享錯誤前提的真實限制（原論文 Figure 14）。
        sha256: 692f7471272250c92fbfc5a47dc1d7aaeec571b007c5dd0483c1f810bc3c464f
    importance: 3
    status: normal

  - id: c9
    role: mechanism
    text: 交卷後由經驗反思器讀取這題的完整紀錄，遵守「被盲選挑中的候選並不是唯一的證據」：不看最終勝負，逐一比對每個候選的 diff 與軌跡，為每個元件標 helped、hurt、no observed effect 或 confounded（同時改多個元件、無法隔離功勞就強制標 confounded）；只有歸因具備紮實的行為對比證據時才提煉最多一條可遷移教訓，否則輸出 NO_ENTRY
    source_quotes:
      - "由**經驗反思器**（Experience Reflector）讀取完整紀錄"
      - "**「被盲選挑中的候選，並不是唯一的證據」**。反思器無視最終勝負，直接比對每個候選的 diff 與軌跡"
      - "標記 `helped`、`hurt`、`no observed effect` 或最關鍵的 **`confounded`（因素混淆）**。只要同時更動多個元件導致無法隔離功勞，就強制標記 `confounded`"
      - "**最多一條可遷移教訓（`<experience>`）**：唯有歸因表具備紮實行為對比證據（不能只靠 `confounded`）才提煉一條粒度適中的跨任務模式，否則輸出 `NO_ENTRY`"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c10
    role: mechanism
    text: 跨任務時模型權重、Prompt 與規則全程凍結，唯一成長的是按領域獨立、只增不改（append-only）的改殼經驗庫：不覆寫也不自動合併舊條目，每個條目存的是那題採納的真實可執行外殼樹（含 Skill 與腳本）加上一份記錄適用情境、可遷移做法、證據與信心度的 EXPERIENCE.md，而不是散文摘要
    source_quotes:
      - "跨任務過程中，模型權重、Prompt 與規則全程凍結，唯一成長的只有**按領域獨立、只增不改（append-only）的改殼經驗庫**（不覆寫也不自動合併舊條目，且存的是真實可執行外殼樹而非散文摘要）"
      - "EXPERIENCE.md   # 記錄適用情境 (cue)、可遷移做法 (lesson)、證據與信心度"
    anchor_type: 設計參數
    importance: 2
    status: normal

  - id: c11
    role: mechanism
    text: 下一題開始時執行外殼重置回初始狀態，經驗庫唯讀掛載給 Propose（主要）與 Compose（輔助）查閱；借用歷史元件有兩條硬紀律：必須把檔案實體複製到當前工作區，且「流程可借、工作區事實必須重驗」——舊元件裡的欄位對照或門檻值，在新任務一律只當待驗證假設
    source_quotes:
      - "經驗庫唯讀掛載供 Propose（主要）與 Compose（輔助）查閱。借用歷史元件必須遵守兩條硬紀律：**必須實體複製檔案到當前工作區**，且嚴守「**流程可借、工作區事實必須重驗**」——舊元件裡的欄位對照或門檻值在新任務一律只能視為待驗證假設。"
    anchor_type: 設計參數
    importance: 3
    status: normal

  - id: c12
    role: evaluation
    text: 經驗庫膨脹的問題還沒解決：目前僅是純 append-only 的檔案櫃，尚未處理去重合併、過時淘汰與大規模檢索
    source_quotes:
      - "**經驗庫膨脹問題未解**：目前僅為純 append-only 檔案櫃，尚未解決去重合併、過時淘汰與大規模檢索。"
    anchor_type: 部落格判斷
    importance: 3
    status: normal
```


---

## Concept Card: `subagent-fold-eval-gated-migration`

---
id: subagent-fold-eval-gated-migration
title: "把 subagent 折回單一 loop，原則是一次只改一件事、每一步都用 eval 確認沒有退步；要不要折由分數決定，而且要逐題看翻轉、每題多跑幾次，不能只看總分"
type_hint: 方法
context_type: evidence_from_single_source
sources:
  - article: subagent-fold
    article_title: "該不該拆 Subagent？Anthropic 談把多 Agent 折回單一 Agent Loop"
    url: https://datasciocean.com/ai-concept/subagent-fold/
    sections:
      - 一個沒說錯、卻漏掉發票的 subagent
      - 五種失敗模式
      - 怎麼折：用 eval 把關的分階段遷移
      - 先建 eval
      - Loop 怎麼運作：寫計畫的就是執行的
      - 三種做法，依序進行
      - 總分一樣，也可能藏著退步
      - 多切一個 agent 之前先問一句
      - 這些主張有多扎實
      - 量什麼
      - 題目要涵蓋什麼
      - 怎麼比
      - 怎麼判斷要留 subagent
      - 誰維護 eval
    first_appearance: true
parent: null
related:
  - subagent-boundary-lossy-handoff
  - single-loop-progressive-disclosure
  - judgment-skill-hard-rules-tool-code
  - conway-law-agent-org-chart
  - skillopt-blind-acceptance-gate
  - evoontology-evolution-loop-gate-first
  - propose-validate-reject-evolution-loop
  - noise-band-floor-lenient-vs-strict
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: '遷移的原則是一次只改一件事，每一步都用 eval 確認沒有退步；要不要折，由分數決定，不由直覺決定'
    source_quotes:
      - '遷移的原則是一次只改一件事，每一步都用 eval 確認沒有退步。要不要折，由分數決定，不由直覺決定。'
    anchor_type: 原作者解讀
    importance: 1
    status: normal
  - id: c2
    role: context
    text: '企業裡的 agent 很常長成這樣：每個團隊各做一個 subagent（被上層叫去處理某一件子任務的 agent），平台團隊再疊一個 orchestrator（負責把問題分派給各個 subagent 的上層 agent）'
    source_quotes:
      - '企業裡的 agent 很常長成這樣：每個團隊各做一個 subagent（被上層叫去處理某一件子任務的 agent），平台團隊再疊一個 orchestrator（負責把問題分派給各個 subagent 的上層 agent）。'
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c3
    role: context
    text: 'Anthropic 最近一篇文章主張，這種架構很多時候可以折回單一 agent loop；eval 是一組固定的測試題，用來替 agent 打分'
    source_quotes:
      - 'Anthropic 最近一篇文章主張，這種架構很多時候可以折回單一 agent loop。'
      - '表中的 eval 是一組固定的測試題，用來替 agent 打分'
    anchor_type: 原作者解讀
    qualifiers:
      - text: '不是全部都要折：文章列了三種仍該保留 subagent 的情況'
        source_quote: '當然也不是全部都要折。文章列了三種仍該保留 subagent 的情況'
    importance: 3
    status: normal
  - id: c4
    role: mechanism
    text: 'Eval 分兩層：中央團隊維護一套端到端 eval，各團隊上線 skill 時，附上只測該 skill 的小 eval；起步用 10 個 golden examples（人工確認過正確答案的範例）就夠了'
    source_quotes:
      - 'Eval 分兩層：中央團隊維護一套端到端 eval，各團隊上線 skill 時，附上只測該 skill 的小 eval。起步用 10 個 golden examples（人工確認過正確答案的範例）就夠了。'
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 4
    status: normal
  - id: c5
    role: mechanism
    text: '做法 A，把 subagent 當 tool 呼叫：主 agent 把 subagent 當成一個工具呼叫，自己持續握著和使用者的對話；好處是不必改寫 subagent，就能先拿到 baseline，也可以統一各 subagent 的回應格式，讓主 agent 拿真實資料去核對 subagent 的結論。只有在 subagent 必須親自和使用者對話時，才讓它直接接手整段對話（full handoff）'
    source_quotes:
      - '**A. 把 subagent 當 tool 呼叫。** 主 agent 把 subagent 當成一個工具呼叫，自己持續握著和使用者的對話。好處是不必改寫 subagent，就能先拿到 baseline（之後每一步拿來比較的基準分數）；同時可以統一各 subagent 的回應格式，讓主 agent 拿真實資料去核對 subagent 的結論。只有在 subagent 必須親自和使用者對話時，才讓它直接接手整段對話（full handoff）。'
    anchor_type: 設計參數
    importance: 5
    status: normal
  - id: c6
    role: evaluation
    text: '做法 A 還沒解決的事：每個 specialist 仍有自己的 prompt、owner 與 eval；回傳的仍然是有損摘要；每次呼叫都是多一層巢狀 loop，延遲還在'
    source_quotes:
      - '每個 specialist 仍有自己的 prompt、owner 與 eval；回傳的仍然是有損摘要；每次呼叫都是多一層巢狀 loop，延遲還在。'
    anchor_type: 原作者解讀
    importance: 6
    status: normal
  - id: c7
    role: mechanism
    text: '做法 B，合併 domain agents：從使用量最大的開始，把會串接彼此輸出、碰同一份資料、常被一起呼叫的 specialist（負責單一領域的 subagent）合併；看生產流量，如果很大一部分流量是「specialist 1 做完，接著叫 specialist 2」，這兩個就是緊密耦合的一對'
    source_quotes:
      - '**B. 合併 domain agents。** 從使用量最大的開始，把會串接彼此輸出、碰同一份資料、常被一起呼叫的 specialist 合併。怎麼找出這種組合？看生產流量：如果很大一部分流量是「specialist 1 做完，接著叫 specialist 2」，這兩個就是緊密耦合的一對。'
      - 'specialist（負責單一領域的 subagent）'
    anchor_type: 設計參數
    numeric_kind: non_comparative
    numeric_reason: 名稱
    importance: 7
    status: normal
  - id: c8
    role: mechanism
    text: '做法 C，折成 skills 加 tools：一次一個，subagent 的 prompt 改寫成 skill，它呼叫的 API 改成 MCP tool（MCP 是 Model Context Protocol，讓 agent 透過統一介面呼叫外部工具的協定）；有和沒有這個 subagent 分別跑一輪 eval，再決定去留'
    source_quotes:
      - '**C. 折成 skills 加 tools。** 一次一個：subagent 的 prompt 改寫成 skill，它呼叫的 API 改成 MCP tool（MCP 是 Model Context Protocol，讓 agent 透過統一介面呼叫外部工具的協定；一般知識）。有和沒有這個 subagent 分別跑一輪 eval，再決定去留。'
    anchor_type: 設計參數
    importance: 8
    status: normal
  - id: c9
    role: evaluation
    text: 'blog 把 A、B、C 三種做法讀成依序進行的階段，這是推論：文章原話是可以「合併、當 tool 呼叫，或用 skills 和 tools 取代」，沒有明說是三選一還是依序；依據是文章稱 A 為好的第一步，而且那一節講的就是分階段遷移'
    source_quotes:
      - '這裡把它們讀成依序進行的階段（推論；文章沒有明說，依據見本節最後的摺疊區）'
      - '文章原話是可以「合併、當 tool 呼叫，或用 skills 和 tools 取代」，沒有明說三者是三選一的選項，還是依序進行的階段。採分階段讀法的依據是：文章稱 A 為好的第一步，而且那一節講的就是分階段遷移。'
    anchor_type: 部落格推論
    importance: 9
    status: normal
  - id: c10
    role: mechanism
    text: '判斷要不要留 subagent 的主規則：折疊版分數比較差，才保留 subagent'
    source_quotes:
      - '**主規則**：折疊版分數比較差，才保留 subagent。'
    anchor_type: 設計參數
    qualifiers:
      - text: 'blog 推論，三種保留情況裡的「需要平行且乾淨的 context」是架構需求，不是 eval 分數能反映的，要另外判斷'
        source_quote: '**另外判斷的一項**：需要平行且乾淨的 context 是架構需求，不是 eval 分數能反映的，要另外判斷（推論；文章只是把它和另外兩個條件並列）。'
    importance: 10
    status: normal
  - id: c11
    role: mechanism
    text: '文章列了三種仍該保留 subagent 的情況：context 膨脹造成可量測的退化；需要平行執行、而且各自乾淨的 context；agent 選不對工具，或指令互相衝突'
    source_quotes:
      - '文章列了三種仍該保留 subagent 的情況'
      - '**context 膨脹，造成可量測的退化**。'
      - '**需要平行執行、而且各自乾淨的 context**。'
      - '**agent 選不對工具，或指令互相衝突**。'
    anchor_type: 原作者解讀
    importance: 11
    status: normal
  - id: c12
    role: evaluation
    text: 'blog 推論：context 膨脹、選不對工具、指令互相衝突都能從 eval 指標看出來，但需要平行且乾淨的 context 是架構需求，不是 eval 分數能反映的，要另外判斷'
    source_quotes:
      - '**輔助訊號**：context 膨脹造成可量測的退化、選不對工具、prompt 指令互相衝突，這三者都能從〈量什麼〉的指標看出來。'
      - '**另外判斷的一項**：需要平行且乾淨的 context 是架構需求，不是 eval 分數能反映的，要另外判斷（推論；文章只是把它和另外兩個條件並列）。'
    anchor_type: 部落格推論
    importance: 12
    status: normal
  - id: c13
    role: mechanism
    text: '折疊後不能只看總分，要逐題比對：哪些任務從通過變失敗，哪些從失敗變通過'
    source_quotes:
      - '折疊後不能只看總分，要逐題比對，哪些任務從通過變失敗，哪些從失敗變通過。'
    anchor_type: 原作者解讀
    importance: 13
    status: normal
  - id: c14
    role: anchor
    text: '假設 eval 共 20 題，折疊前後的通過題數一樣是 15 題，但題號 3、7 從通過變失敗，題號 11、18 從失敗變通過；如果題號 3、7 是絕對不能錯的流程，總分就把退步藏起來了'
    source_quotes:
      - '假設 eval 共 20 題（自編）'
      - '通過題數（共 20 題） | 15 | 15'
      - '題號 3、7 | 通過 | 失敗'
      - '題號 11、18 | 失敗 | 通過'
      - '總分一樣是 15 題，但如果題號 3、7 這兩題是絕對不能錯的流程，總分就把退步藏起來了。'
    anchor_type: 部落格舉例
    numeric_kind: non_comparative
    numeric_reason: 假設題設
    qualifiers:
      - text: '這是 blog 自編的假設'
        source_quote: '假設 eval 共 20 題（自編）'
    importance: 14
    status: normal
  - id: c15
    role: anchor
    text: '文章給了一個實例：一個示範用的客服 agent，把一個 subagent 折進另一個之後，延遲下降了，但一個原本通過的流程壞掉：主 agent 手上已經有查訂單的 tool，就自己回答了，沒有去問物流 specialist 實際的送達日期'
    source_quotes:
      - '文章給了一個實例。一個示範用的客服 agent，把一個 subagent 折進另一個之後，延遲下降了，但一個原本通過的流程壞掉：主 agent 手上已經有查訂單的 tool，就自己回答了，沒有去問物流 specialist 實際的送達日期。'
    anchor_type: 官方宣稱
    importance: 15
    status: normal
  - id: c16
    role: anchor
    text: '這個失誤在兩次執行中只出現一次，只跑一次很可能根本抓不到'
    source_quotes:
      - '而且這個失誤在兩次執行中只出現一次，只跑一次很可能根本抓不到。'
    anchor_type: 官方宣稱
    qualifiers:
      - text: '這是一個示範用的客服 agent 的實例'
        source_quote: '一個示範用的客服 agent，把一個 subagent 折進另一個之後'
    importance: 16
    status: normal
  - id: c17
    role: mechanism
    text: '教訓：模型手上的資訊「看起來夠用」時，會跳過原本設計好的步驟；所以每題要多跑幾次，而且每一條會一起執行的串接都要有題目'
    source_quotes:
      - '模型手上的資訊「看起來夠用」時，會跳過原本設計好的步驟。所以每題要多跑幾次，而且每一條會一起執行的串接都要有題目'
    anchor_type: 原作者解讀
    qualifiers:
      - text: '每題要跑幾次才夠，文章沒說'
        source_quote: '**每題要跑幾次才夠**，文章沒說。'
    importance: 17
    status: normal
  - id: c18
    role: mechanism
    text: '題目除了涵蓋生產環境中每一條會一起執行的 agent 串接，agent 絕對不能違反的每一條規則，也都要有對應的題目'
    source_quotes:
      - '生產環境中每一條會一起執行的 agent 串接都要有題目。'
      - 'Agent 絕對不能違反的每一條規則，都要有對應的題目。'
    anchor_type: 設計參數
    importance: 18
    status: normal
  - id: c19
    role: mechanism
    text: '要量的指標：結果面看 rubric 評分（依評分標準給最終回覆打分）與 task-completion（任務完成率，比較架構時最重要）；過程面折疊前看 routing accuracy（路由準確率），折疊後看有沒有載入對的 skill、呼叫對的 tool 的選擇正確率，以及用串接題目看該走的步驟有沒有走完；效率面看每任務延遲、每任務成本'
    source_quotes:
      - '結果 | 最後的回覆好不好 | Rubric 評分：依評分標準給最終回覆打分 | 全程'
      - '結果 | 事情有沒有真的辦成 | Task-completion（任務完成率） | 比較架構時最重要'
      - '過程 | 有沒有分派給對的 subagent | Routing accuracy（路由準確率） | 折疊前'
      - '過程 | 有沒有載入對的 skill、呼叫對的 tool | 選擇正確率 | 折疊後'
      - '過程 | 該走的步驟有沒有走完 | 串接題目（見下一小節） | 折疊後'
      - '效率 | 有沒有變快、變便宜 | 每任務延遲、每任務成本 | 全程'
    anchor_type: 設計參數
    qualifiers:
      - text: 'Rubric 和 task-completion 的差別文章沒有明確定義'
        source_quote: 'Rubric 和 task-completion 的差別文章沒有明確定義。'
    importance: 19
    status: normal
  - id: c20
    role: mechanism
    text: '內部系統難以重播、使用者互動難以模擬時，可以在重要事件上記錄時間戳，之後拿來重播成針對性的 eval'
    source_quotes:
      - '內部系統難以重播、使用者互動難以模擬時，可以在重要事件上記錄時間戳，之後拿來重播成針對性的 eval。'
    anchor_type: 設計參數
    qualifiers:
      - text: '文章沒說明怎麼用時間戳重播成 eval'
        source_quote: '**怎麼用時間戳重播成 eval**：文章建議內部系統難以重播時，在重要事件上記錄時間戳，之後重播成 eval（文末〈誰維護 eval〉），但沒說明怎麼做'
    importance: 20
    status: normal
```
