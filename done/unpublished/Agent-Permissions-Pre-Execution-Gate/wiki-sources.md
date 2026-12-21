# Agent 權限與執行前閘門（跨論文綜述） — Wiki Sources（事實錨點完整彙整）

> 本檔案由根目錄 `synthesize` skill 直接從 `datasciocean-concept-wiki` (`origin/main`) 萃取，所有實驗數字、因果與限定條件皆為原卡精確事實錨點，嚴禁捏造額外數據。


---

## Concept Card: `jevact-pre-execution-gate`

---
id: jevact-pre-execution-gate
title: LLM agent 說錯一句話還能更正，做錯一件事就難了；JevAct 在「提出動作」和「執行動作」之間加一道閘門，只攔寫入型工具呼叫與放棄或轉接真人兩類動作，由便宜的決策模型 Kev 只在很有把握時才擋下
type_hint: 方法
context_type: bound_to_source
sources:
- article: jevact
  article_title: "JevAct：讓 AI Agent 三思而後行的執行前閘門"
  url: https://datasciocean.com/paper-intro/jevact/
  sections:
  - LLM agent 最怕做錯事：JevAct 在動手前加一道閘門
  - 說錯能更正，做錯難挽回：為什麼要在執行前擋
  - 一張地圖：兩層、兩個 gate
  - 決策迴圈：被擋的提案帶著回饋重來
  - 觸發分流：只有寫入與放棄會被檢查
  - Kev 只在 95% 有把握時才說「不」
  - 兩道品管：不用正確答案也能修程式、刪爛題
  - write gate 走一遍：一張還沒確認就要取消的訂位
  - 放棄前清單：轉接真人之前，該做的步驟做了沒
  - hand-off check 怎麼判
  - Jev、Kev、JevLoop、JevAct 四個名字
  first_appearance: true
parent: null
related:
  - policy-split-derive-questions-rules
  - handoff-checklist-not-discussed-not-ruled-out
  - jevact-results-gain-source
  - policy-checks-blind-to-user-request
  - claude-code-permission-blast-radius
  - jev-cascade-overview
  - confidence-three-metrics
  - judgment-skill-hard-rules-tool-code
  - llm-patch-validation-format-not-semantics
  - jev-decision-layer-overview
  - always-on-deferred-approval-toctou
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: LLM agent 說錯一句話，下一輪還能更正；做錯一件事就難了。JevAct 在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call，會改變資料庫的呼叫），以及放棄或轉接真人（hand-off）；上線時 Kev 只有在很有把握時才擋下，並附上回饋，讓 agent 在有限次數內修正
  source_quotes:
  - "LLM agent 說錯一句話，下一輪還能更正；做錯一件事就難了"
  - "在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call），也就是會改變資料庫的呼叫；以及放棄或轉接真人（hand-off）。"
  - "上線時，Kev 只有在很有把握時才擋下，並附上回饋，讓 agent 在有限次數內修正。"
  anchor_type: 設計參數
  qualifiers:
  - text: 檢查放棄的 hand-off check 只在 Telecom（電信客服）啟用，原因是在 Airline（航空客服）誤擋太多
    source_quote: "hand-off check 只在 Telecom 啟用，原因就是開頭提到的 Airline 誤擋。"
  - text: 「很有把握才擋」指 write gate 的 0.05 門檻；hand-off check 的兩個門檻都是 0.5
    source_quote: "這裡兩個門檻都是 0.5，和 write gate 的 0.05 不同"
  importance: 1
  status: normal
- id: c2
  role: context
  text: 'JevAct 是 IBM SIL 的 Iftach Shoham、Yuval David 等人提出的方法，論文是〈Think Before You Act: Decision Gate for LLM Agents〉（IBM SIL，2026 年 10 月）；擔任裁判的不是另一個大型 LLM，而是 Kev：一個便宜的外部開源決策模型，讀一段 prompt、只跑一次 forward pass（只做讀入輸入的 prefill，不生成任何文字），就直接給出每個固定選項的機率'
  source_quotes:
  - "IBM SIL 的 Iftach Shoham、Yuval David 等人提出的 JevAct"
  - "Think Before You Act: Decision Gate for LLM Agents"
  - "（IBM SIL，2026 年 10 月）"
  - "擔任裁判的不是另一個大型 LLM，而是 Kev：一個便宜的外部開源決策模型。它讀一段 prompt，只跑一次 forward pass（模型把輸入從頭算過一遍；這裡只做讀入輸入的 prefill，不生成任何文字），就直接給出每個固定選項的機率。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 日期
  importance: 2
  status: normal
- id: c3
  role: context
  text: 四個名字裡只有 JevAct 是這篇論文的貢獻：Jev 是 TypeSafe AI 的原版決策模型，只被引用；Kev 是 Jared Palmer 做的開源「Jev 類」決策模型（不是論文作者），實際擔任裁判；JevLoop 是 ZJUNLP 讓決策模型「選動作」的 agent runtime，只用來對比定位。JevLoop 把「選哪個動作」交給決策模型，JevAct 的動作仍由 agent 的 LLM 提出，Kev 只負責審核，也因此 agent 不會審自己的提案
  source_quotes:
  - "四個名字裡，只有 JevAct 是這篇論文的貢獻；Kev 是實際拿來當裁判的外部開源模型，Jev 與 JevLoop 只被引用。"
  - "| Jev | 原版決策模型（System One Model） | TypeSafe AI | 只被引用 |"
  - "| Kev | 開源的「Jev 類」決策模型 | Jared Palmer（GitHub：jaredpalmer/kev），不是論文作者 | 實際擔任裁判 |"
  - "| JevLoop | 讓決策模型「選動作」的 agent runtime | ZJUNLP | 只用來對比定位，沒有做實驗比較 |"
  - "JevLoop 把「選哪個動作」交給決策模型；JevAct 的動作仍由 agent 的 LLM 提出，Kev 只負責審核，也因此 agent 不會審自己的提案。"
  anchor_type: 背景說明
  importance: 4
  status: normal
- id: c4
  role: context
  text: 多數 agent 迴圈在 LLM 提出動作之後就立刻執行，「生成動作」和「確認該不該做」之間沒有任何檢查；既有兩類做法各缺一角：Self-Refine、Reflexion 這類反思方法改善的是「之後的提案」，不會在某個動作執行前逐條對照政策；生成式 LLM-as-judge 輸出自由文字，閘門還得再解讀一次，每一步都叫前沿模型也太貴
  source_quotes:
  - "多數 agent 迴圈在 LLM 提出動作之後就立刻執行，「生成動作」和「確認該不該做」之間沒有任何檢查。"
  - "既有的兩類做法各缺一角。"
  - "| Self-Refine、Reflexion 這類反思方法 | 改善的是「之後的提案」，不會在某個動作執行前逐條對照政策 |"
  - "| 生成式 LLM-as-judge | 輸出自由文字，閘門還得再解讀一次；每一步都叫前沿模型也太貴 |"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c5
  role: mechanism
  text: JevAct 分成兩層：離線時，LLM 把領域政策編譯成檢查材料；上線時，在 agent 每一步攔下危險動作，程式碼負責算硬事實，Kev 一次 forward pass 給出所有題目的機率。agent 本身的 LLM、基礎 prompt 與工具都不改動
  source_quotes:
  - "JevAct 分成兩層。離線時，LLM 把領域政策編譯成檢查材料，再用開發階段的紀錄做兩道品管。上線時，在 agent 每一步攔下危險動作：程式碼負責算硬事實，Kev 一次 forward pass 給出所有題目的機率"
  - "agent 本身的 LLM、基礎 prompt 與工具都不改動。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c6
  role: mechanism
  text: 每一步都走四個階段：提出、觸發、檢查、放行或重提；只有 write call 與 hand-off 會被檢查，其餘訊息照 ReAct（提出動作就直接執行、中間沒有閘門的標準 agent 迴圈）原樣直接執行。被擋的提案不執行，也不寫進歷史；回饋只在那一次呼叫有效，不寫入對話歷史，所以過去的批評不會在 context 裡越積越多
  source_quotes:
  - "每一步都走四個階段：提出、觸發、檢查、放行或重提。只有 write call 與 hand-off 會被檢查，其餘訊息照 ReAct 原樣直接執行。ReAct 是提出動作就直接執行、中間沒有閘門的標準 agent 迴圈"
  - "被擋的提案不執行，也不寫進歷史。"
  - "回饋只在那一次呼叫有效，不寫入"
  - "所以過去的批評不會在 context 裡越積越多。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c7
  role: mechanism
  text: 每種檢查有修正預算：檢查寫入的 write gate 是 2 次，檢查放棄的 hand-off check 是 1 次；預算用完之後，下一個提案直接執行，不再檢查
  source_quotes:
  - "每種檢查有修正預算 \\( R \\)：write gate 為 \\( R = 2 \\)，hand-off check 為 \\( R = 1 \\)。預算用完之後，下一個提案直接執行，不再檢查。"
  - "檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 規格上限
  importance: 4
  status: normal
- id: c8
  role: mechanism
  text: 訊息依類型分流，最多進 write gate 與 hand-off check 其中一個；一般回覆與查詢類呼叫兩個都不進。寫入與轉接看工具名稱就能判斷；用文字放棄沒有工具名稱可看，所以先過便宜的關鍵字篩選，再請 Kev 確認
  source_quotes:
  - "訊息依類型分流，最多進其中一個；一般回覆與查詢類呼叫，兩個都不進。寫入與轉接看工具名稱就能判斷；用文字放棄沒有工具名稱可看，所以先過便宜的關鍵字篩選，再請 Kev 確認"
  anchor_type: 設計參數
  qualifiers:
  - text: 論文沒說明寫入工具清單怎麼認定、放棄關鍵字的實際清單，以及一則訊息同時含寫入與放棄時的處理順序
    source_quote: "論文未說明的有三件事：寫入工具清單怎麼認定（我的推論：沿用 benchmark 對工具的分類）、放棄關鍵字的實際清單，以及一則訊息同時含寫入與放棄時的處理順序。"
  importance: 5
  status: normal
- id: c9
  role: mechanism
  text: Kev 對每一題給出答「是」的機率；write gate 只有在 Kev 非常確定答案是「否」時，也就是 P(是) ≤ 0.05、有 95% 以上的把握認為「不是」，才把這題算作「否」並擋下，其他情況一律當作「是」
  source_quotes:
  - "Kev 對每一題給出答「是」的機率。但 write gate 只有在 Kev 非常確定答案是「否」時，才把這題算作「否」並擋下；其他情況一律當作「是」。換句話說，Kev 要有 95% 以上的把握認為「不是」，才算「否」："
  - "| Kev 給的 \\( P(\\text{是}) \\) | Kev 的意思 | 0.05 門檻下的判決 | 若改用 0.5 門檻 |"
  anchor_type: 設計參數
  comparison_target: blog 拿來對照的 0.5 門檻
  qualifiers:
  - text: 0.05 這個門檻只在 Kev-27B 上設定過
    source_quote: "門檻，只在 Kev-27B 上設定過。"
  - text: 0.05 這個判違規門檻只在 Airline 設定一次，直接沿用到 Telecom
    source_quote: "判違規的門檻 \\( P(\\text{是}) \\le 0.05 \\) 與 10% 的淘汰線，都只在 Airline 設定一次，直接沿用到 Telecom。"
  - text: 門檻要有意義，前提是 Kev 的機率校準良好
    source_quote: "門檻要有意義，前提是 Kev 的機率校準良好"
  importance: 2
  status: normal
- id: c10
  role: anchor
  text: blog 自編的三個例子（題目都是「使用者有沒有明確確認要取消？」）：Kev 給 P(是) 0.97，很確定使用者確認過，放行；0.03，很確定沒確認，擋下；0.20，有 80% 機率認為沒確認，在 0.05 門檻下放行，若改用 0.5 門檻則擋下
  source_quotes:
  - "下面三個自編例子，題目都是「使用者有沒有明確確認要取消？」："
  - "| 0.97 | 很確定使用者確認過 | 放行 | 放行 |"
  - "| 0.03 | 很確定使用者沒確認 | 擋下 | 擋下 |"
  - "| 0.20 | 有 80% 機率認為沒確認 | 放行 | 擋下 |"
  - "| Kev 給的 \\( P(\\text{是}) \\) | Kev 的意思 | 0.05 門檻下的判決 | 若改用 0.5 門檻 |"
  anchor_type: 部落格舉例
  comparison_target: 同一個例子在 0.05 門檻與 0.5 門檻下的判決
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: 論文只說機率讓檢查「只在有把握時出手」，沒有解釋門檻為什麼設得這麼偏；blog 推論是擋錯正確動作的代價被視為比較高，代價是 0.20 這類「大概沒確認」的情況會被放過
  source_quotes:
  - "論文只說機率讓檢查「只在有把握時出手」，沒有解釋門檻為什麼設得這麼偏。（我的推論）擋錯正確動作的代價被視為比較高；代價是 0.20 這類「大概沒確認」的情況會被放過。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 示範題
  qualifiers:
  - text: 門檻要有意義，前提是 Kev 的機率校準良好
    source_quote: "門檻要有意義，前提是 Kev 的機率校準良好"
  importance: 3
  status: normal
- id: c12
  role: mechanism
  text: write gate 擋下時的回饋，先列出已確定的違規與沒過的題目，再給 agent 三條路：修正呼叫、向使用者補問，或說明為什麼無法辦理；agent 如果認為原本的呼叫是對的，可以原封不動再送一次。第二次被擋時，回饋改成要求 agent「回覆使用者，不要再呼叫這個工具」
  source_quotes:
  - "回饋的格式是：先列出已確定的違規與沒過的題目，再給 agent 三條路：修正呼叫、向使用者補問，或說明為什麼無法辦理。agent 如果認為原本的呼叫是對的，可以原封不動再送一次。第二次被擋時，回饋改成要求 agent「回覆使用者，不要再呼叫這個工具」。"
  anchor_type: 設計參數
  importance: 4
  status: normal
- id: c13
  role: anchor
  text: blog 自編的走一遍：使用者要取消 2 小時前剛訂的訂位，agent 沒先確認就呼叫取消；Kev 對「使用者有沒有明確確認？」給 P(是) = 0.02，算「否」，審核規則要求「已確認」不成立，擋下並附回饋；agent 改問使用者是否確定，使用者回「確定」後再次呼叫，Kev 給 0.96，執行取消。被擋不等於失敗
  source_quotes:
  - "逐步演算一次（自編：使用者一開口就要取消，agent 沒先確認就呼叫）："
  - "使用者：幫我取消訂位 ABC（2 小時前剛訂）。"
  - "Kev：「使用者有沒有明確確認？」\\( P(\\text{是}) = 0.02 \\)，算「否」；其他題都高於 0.05。"
  - "判決：審核表要求「已確認」，不成立，擋下並附上回饋。"
  - "agent 重提：不呼叫工具，改問「要取消 ABC、全額退款，確定嗎？」。這是一般訊息，直接送出。"
  - "使用者回「確定」；agent 再次提出 `cancel_reservation(ABC)`，Kev 給 \\( P(\\text{是}) = 0.96 \\)，三步全過，執行取消。"
  - "小結：被擋不等於失敗。agent 改去問使用者，確認之後，同一個呼叫就通過了。"
  anchor_type: 部落格舉例
  numeric_kind: non_comparative
  numeric_reason: 示範題
  importance: 3
  status: normal
- id: c14
  role: qualifier
  text: 檢查放棄前必做步驟的清單只在 Telecom 啟用：在 Airline 的離線測試中，原本成功的場次有 26% 的轉接被它擋下，誤擋太多，所以關閉
  source_quotes:
  - "它只在 Telecom 啟用：在 Airline 的離線測試中，原本成功的場次有 26% 的轉接被它擋下，誤擋太多，所以關閉。"
  anchor_type: 實驗結果
  comparison_target: Airline 離線測試中原本成功的場次裡的轉接
  importance: 4
  status: normal
```


---

## Concept Card: `jevact-results-gain-source`

---
id: jevact-results-gain-source
title: JevAct 的增益主要來自程式檢查，Kev 的額外貢獻依 agent 而定，Telecom 的大幅進步要打折看；看到「加了裁判模型就進步」時，先問安慰劑組和純程式組的分數
type_hint: 發現
context_type: bound_to_source
sources:
- article: jevact
  article_title: "JevAct：讓 AI Agent 三思而後行的執行前閘門"
  url: https://datasciocean.com/paper-intro/jevact/
  sections:
  - LLM agent 最怕做錯事：JevAct 在動手前加一道閘門
  - 一張地圖：兩層、兩個 gate
  - 決策迴圈：被擋的提案帶著回饋重來
  - Kev 只在 95% 有把握時才說「不」
  - hand-off check 怎麼判
  - BFCL：沒有政策文件時的通用檢查
  - 實驗：增益主要來自程式，不是 Kev
  - 三個指標：做不做得到、穩不穩定
  - 主結果：Telecom 大進步，但要打折
  - 功勞拆解：大部分是計算機的功勞
  - 盲區：題目只看政策，看不到使用者要什麼
  - 其他實驗與還沒回答的問題
  - 結論：回顧全文與值得帶走的重點
  - 審核表：文字說明與範例對不上
  first_appearance: true
parent: null
related:
  - jevact-pre-execution-gate
  - policy-split-derive-questions-rules
  - handoff-checklist-not-discussed-not-ruled-out
  - policy-checks-blind-to-user-request
  - decisionrag-results-gain-source
  - verifier-results-how-to-read
  - ragu-results-peeling-confounds
  - jevmem-results-gain-source
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 增益主要來自程式檢查；Kev 的額外貢獻依 agent 而定；Telecom 的大幅進步要打折看
  source_quotes:
  - "先講結論：增益主要來自程式檢查；Kev 的額外貢獻依 agent 而定；Telecom 的大幅進步要打折看。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 「增益主要來自程式」的根據是在 Airline 上以 GPT-4.1 為 agent 做的一次單次 write gate 消融
    source_quote: "論文在 Airline 上以 GPT-4.1 為 agent，做了一次單次 write gate 的消融"
  - text: 消融只在 50 題上跑一次
    source_quote: "消融只在 50 題上跑一次。"
  - text: 換用 gpt-oss-120b 當使用者模擬器時，Telecom 的增益消失
    source_quote: "換用 gpt-oss-120b 當使用者模擬器時，…區間跨過 0），增益消失。"
  importance: 1
  status: normal
- id: c2
  role: context
  text: JevAct 是 IBM SIL 提出的方法，在 LLM agent「提出動作」和「執行動作」之間加一道閘門，只攔寫入型工具呼叫（write call，會改變資料庫的呼叫）與放棄或轉接真人（hand-off）兩類動作；擔任裁判的是 Kev，一個便宜的外部開源決策模型，只跑一次 forward pass 就直接給出每個固定選項的機率。檢查寫入的 write gate 用三種材料：計算機（編譯器寫出的 derive 函式，從工具紀錄計算事實）、閱讀員（給 Kev 回答的單一事實 yes/no 題）、審核表（把 Kev 的答案組合起來的布林規則）；檢查放棄的關卡叫 hand-off check
  source_quotes:
  - "IBM SIL 的 Iftach Shoham、Yuval David 等人提出的 JevAct，在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call），也就是會改變資料庫的呼叫；以及放棄或轉接真人（hand-off）。"
  - "擔任裁判的不是另一個大型 LLM，而是 Kev：一個便宜的外部開源決策模型。它讀一段 prompt，只跑一次 forward pass（模型把輸入從頭算過一遍；這裡只做讀入輸入的 prefill，不生成任何文字），就直接給出每個固定選項的機率。"
  - "檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check。write gate 用三種材料：計算機（編譯器寫出的 derive 函式，從工具紀錄計算事實）、閱讀員（給 Kev 回答的單一事實 yes/no 題）、審核表（把 Kev 的答案組合起來的布林規則）。"
  anchor_type: 設計參數
  qualifiers:
  - text: hand-off check 只在 Telecom 啟用，原因是 Airline 誤擋
    source_quote: "hand-off check 只在 Telecom 啟用，原因就是開頭提到的 Airline 誤擋。"
  - text: 論文實際的 cancel_reservation 規則交給 Kev 的是一題總結題（至少符合一項條件），不是單一條件題
    source_quote: "但它附上的 `cancel_reservation` 實際規則裡沒有 or，而是交給 Kev 一題總結題來回答。"
  importance: 2
  status: normal
- id: c3
  role: context
  text: 實驗用了三個 benchmark：τ²-bench 的 Airline（航空客服）與 Telecom（電信客服），以及 BFCL（工具呼叫能力測試）；τ²-bench 的使用者由另一個 LLM 扮演，稱為使用者模擬器。論文用的是 BFCL 的多輪版本，沒有政策文件，不跑編譯器，改用兩個固定問題的通用檢查，分別是 write gate 與 hand-off check 的簡化版
  source_quotes:
  - "實驗用了三個 benchmark：\\( \\tau^2 \\)-bench 的 Airline（航空客服）與 Telecom（電信客服），以及 BFCL（工具呼叫能力測試）。"
  - "\\( \\tau^2 \\)-bench 的使用者由另一個 LLM 扮演，稱為使用者模擬器。"
  - "論文用它的多輪版本：沒有政策文件，使用者每一輪說什麼都是事先寫死的。因此 BFCL 上不跑編譯器，改用兩個固定問題的通用檢查，分別是 write gate 與 hand-off check 的簡化版。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c4
  role: context
  text: 每個任務跑 3 次，用三個指標看結果：pass@3 是 3 次中至少成功 1 次的任務比例（做不做得到），pass^3 是 3 次全部成功的任務比例（穩不穩定），pass^1 是單次執行的平均成功率。所有比較都是同一個 agent LLM 分別跑 ReAct（提出動作就直接執行、中間沒有閘門的標準 agent 迴圈）與 JevAct，只差在包在模型外面、負責執行迴圈的那層程式（harness）
  source_quotes:
  - "每個任務跑 3 次，用三個指標看結果："
  - "pass@3：3 次中至少成功 1 次的任務比例，量的是「做不做得到」。"
  - "3 次全部成功的任務比例，量的是「穩不穩定」。"
  - "單次執行的平均成功率。"
  - "所有比較都是同一個 agent LLM 分別跑 ReAct 與 JevAct，只差在包在模型外面、負責執行迴圈的那層程式（harness）。"
  - "ReAct 是提出動作就直接執行、中間沒有閘門的標準 agent 迴圈，也是本文實驗的對照組。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 定義
  importance: 3
  status: normal
- id: c5
  role: evidence
  text: Telecom（114 題）上 8 個 agent 兩項指標全部進步，平均 pass@3 +16.0、pass^3 +16.9 個百分點
  source_quotes:
  - "| Telecom（114 題） | 8 個 agent 兩項指標全部進步；平均 pass@3 +16.0、\\( \\text{pass}^3 \\) +16.9 個百分點 | 見下方兩點 |"
  - "所有比較都是同一個 agent LLM 分別跑 ReAct 與 JevAct"
  anchor_type: 實驗結果
  comparison_target: 同一個 agent LLM 跑 ReAct
  qualifiers:
  - text: 換用 gpt-oss-120b 當使用者模擬器時，pass^3 的變化是 −1.8（95% 信賴區間 −7.9 到 +4.4，跨過 0），增益消失；論文沒說明這一組用的是哪個 agent
    source_quote: "換用 gpt-oss-120b 當使用者模擬器時，…的變化是 −1.8（95% 信賴區間 −7.9 到 +4.4，區間跨過 0），增益消失。論文未說明這一組用的是哪個 agent。"
  - text: 放棄前清單在一次結果檢討後修改過，但論文沒說檢討了哪些任務；blog 推論如果其中包含測試集，Telecom 的數字會偏高
    source_quote: "附錄 A.1 末段另外提到，放棄前清單在一次結果檢討後修改過，但沒說檢討了哪些任務。（我的推論）如果其中包含測試集，Telecom 的數字會偏高。"
  figures:
  - file: figures/jevact/table2.png
    article: jevact
    src: table2.png
    caption: 表 1 — 主結果（%），每組比較使用同一個 LLM，只差在 harness（來源：原始論文 Table 2。）
    sha256: 6ef8ef3231a980b33e5f4b87dda7c25cd1b72d56a83c0eacd35a3ea732976ca8
  importance: 2
  status: normal
- id: c6
  role: qualifier
  text: Telecom 的第一個打折因素是換用 gpt-oss-120b 當使用者模擬器時，pass^3 的變化是 −1.8（95% 信賴區間 −7.9 到 +4.4，區間跨過 0），增益消失；論文沒說明這一組用的是哪個 agent
  source_quotes:
  - "Telecom 的數字有兩個打折因素："
  - "換用 gpt-oss-120b 當使用者模擬器時，…的變化是 −1.8（95% 信賴區間 −7.9 到 +4.4，區間跨過 0），增益消失。論文未說明這一組用的是哪個 agent。"
  - "所有比較都是同一個 agent LLM 分別跑 ReAct 與 JevAct"
  anchor_type: 實驗結果
  comparison_target: 同一個 agent LLM 跑 ReAct
  importance: 2
  status: normal
- id: c7
  role: qualifier
  text: Telecom 的第二個打折因素是放棄前清單在一次結果檢討後修改過，但論文沒說檢討了哪些任務；blog 推論如果其中包含測試集，Telecom 的數字會偏高
  source_quotes:
  - "附錄 A.1 末段另外提到，放棄前清單在一次結果檢討後修改過，但沒說檢討了哪些任務。（我的推論）如果其中包含測試集，Telecom 的數字會偏高。"
  anchor_type: 部落格推論
  importance: 3
  status: normal
- id: c8
  role: evidence
  text: Airline（50 題）上 pass^3 有 4 個 agent 進步、2 個退步；1 題就差 2 個百分點，看不出差異
  source_quotes:
  - "| Airline（50 題） | \\( \\text{pass}^3 \\) 有 4 個 agent 進步、2 個退步 | 1 題就差 2 個百分點，看不出差異 |"
  - "所有比較都是同一個 agent LLM 分別跑 ReAct 與 JevAct"
  anchor_type: 實驗結果
  comparison_target: 同一個 agent LLM 跑 ReAct
  figures:
  - file: figures/jevact/table2.png
    article: jevact
    src: table2.png
    caption: 表 1 — 主結果（%），每組比較使用同一個 LLM，只差在 harness（來源：原始論文 Table 2。）
    sha256: 6ef8ef3231a980b33e5f4b87dda7c25cd1b72d56a83c0eacd35a3ea732976ca8
  importance: 3
  status: normal
- id: c9
  role: evidence
  text: BFCL（800 題）上 pass^3 九個 agent 全部進步（+0.1 到 +9.6），但 pass@3 有 5 個退步；blog 的解讀是變穩了，但沒有多解出新題
  source_quotes:
  - "| BFCL（800 題） | \\( \\text{pass}^3 \\) 九個 agent 全部進步（+0.1 到 +9.6） | pass@3 有 5 個退步：變穩了，但沒有多解出新題 |"
  - "所有比較都是同一個 agent LLM 分別跑 ReAct 與 JevAct"
  anchor_type: 實驗結果
  comparison_target: 同一個 agent LLM 跑 ReAct
  figures:
  - file: figures/jevact/table2.png
    article: jevact
    src: table2.png
    caption: 表 1 — 主結果（%），每組比較使用同一個 LLM，只差在 harness（來源：原始論文 Table 2。）
    sha256: 6ef8ef3231a980b33e5f4b87dda7c25cd1b72d56a83c0eacd35a3ea732976ca8
  importance: 3
  status: normal
- id: c10
  role: evidence
  text: 論文在 Airline 上以 GPT-4.1 為 agent 做了一次單次 write gate 的消融，pass^1 是 ReAct（無 gate）50.0、只用計算機 68.0、完整 JevAct 72.0；對照用的「安慰劑」組每個寫入都擋一次、不看對錯，用來檢驗「光是多一次重來的機會」值多少分，結果是 50.0
  source_quotes:
  - "論文在 Airline 上以 GPT-4.1 為 agent，做了一次單次 write gate 的消融（來源：原始論文 Table 3）。其中的「安慰劑」組是對照：每個寫入都擋一次，不看對錯，用來檢驗「光是多一次重來的機會」值多少分。"
  - "| ReAct（無 gate） | 50.0 |"
  - "| 只用計算機 | 68.0 |"
  - "| 完整 JevAct | 72.0 |"
  - "| 安慰劑：每個寫入都擋一次，不看對錯 | 50.0 |"
  anchor_type: 實驗結果
  comparison_target: ReAct（無 gate）的 50.0
  qualifiers:
  - text: 消融只在 50 題上跑一次
    source_quote: "消融只在 50 題上跑一次。"
  importance: 2
  status: normal
- id: c11
  role: evaluation
  text: 22 個百分點的增益中，計算機單獨就貢獻 18 點；Kev 在計算機之上再多 4 點，相當於 50 題中的 2 題，落在雜訊範圍內
  source_quotes:
  - "22 個百分點的增益中，計算機單獨就貢獻 18 點；Kev 在計算機之上再多 4 點，相當於 50 題中的 2 題，落在雜訊範圍內。"
  - "| ReAct（無 gate） | 50.0 |"
  anchor_type: 部落格考證
  comparison_target: 增益是對 ReAct（無 gate）；Kev 的 4 點是對「只用計算機」
  qualifiers:
  - text: 這是 Airline、GPT-4.1 為 agent 的單次 write gate 消融
    source_quote: "論文在 Airline 上以 GPT-4.1 為 agent，做了一次單次 write gate 的消融"
  - text: 消融只在 50 題上跑一次
    source_quote: "消融只在 50 題上跑一次。"
  importance: 2
  status: normal
- id: c12
  role: evidence
  text: 另一組跑 3 次的補充實驗（使用者模擬器固定為 gpt-oss-120b，數字都是 pass^3）：GPT-4.1 起點（無 gate）26、安慰劑 28（幾乎無效）、完整 gate 40；gpt-oss-120b 起點 32、安慰劑 42、以 gate 相同比例隨機擋 42、完整 gate 42
  source_quotes:
  - "論文正文另有一組跑 3 次的補充實驗，使用者模擬器固定為 gpt-oss-120b，比較兩個 agent，數字都是 \\( \\text{pass}^3 \\)。"
  - "| agent | 起點（無 gate） | 安慰劑 | 以 gate 相同比例隨機擋 | 完整 gate | 解讀 |"
  - "| GPT-4.1 | 26 | 28（幾乎無效） | — | 40 | Kev 的判斷有貢獻 |"
  - "| gpt-oss-120b | 32 | 42 | 42 | 42 | 功勞全來自「多一次重來的機會」 |"
  anchor_type: 實驗結果
  comparison_target: 同一個 agent 的起點（無 gate）、安慰劑與隨機擋
  importance: 3
  status: normal
- id: c13
  role: evaluation
  text: 在另一組跑 3 次的補充實驗裡（不是 Airline 單次 write gate 的那次消融），Kev 有沒有用取決於 agent：對 GPT-4.1 來說，每個寫入都擋一次（安慰劑）幾乎沒用，Kev 的判斷確實有貢獻；對 gpt-oss-120b 來說，不管是安慰劑、隨機擋還是讓 Kev 判斷，結果都一樣，進步只來自多了一次重來的機會
  source_quotes:
  - "論文正文另有一組跑 3 次的補充實驗，使用者模擬器固定為 gpt-oss-120b，比較兩個 agent，數字都是 \\( \\text{pass}^3 \\)。結果顯示 Kev 有沒有用取決於 agent："
  - "白話：對 GPT-4.1 來說，每個寫入都擋一次（安慰劑）幾乎沒用，Kev 的判斷確實有貢獻；對 gpt-oss-120b 來說，不管是安慰劑、隨機擋還是讓 Kev 判斷，結果都一樣，進步只來自多了一次重來的機會。"
  anchor_type: 部落格判斷
  comparison_target: 同一個 agent 的起點（無 gate）、安慰劑與隨機擋
  qualifiers:
  - text: 這組補充實驗的使用者模擬器固定為 gpt-oss-120b，只比較兩個 agent
    source_quote: "使用者模擬器固定為 gpt-oss-120b，比較兩個 agent"
  importance: 2
  status: normal
- id: c14
  role: evidence
  text: judge 大小的結果（檢查與門檻全都固定為 Kev-27B 設定的版本，只換 Kev 的大小；Kev 有 0.8B、9B、27B 三種）是模型越大不一定越好，Telecom 上小 Kev 常常更好；而在同一批 Telecom 轉接狀態的離線重播裡，9B 與 27B 的決策一致率是 97.0%
  source_quotes:
  - "Kev 有 0.8B、9B、27B 三種尺寸"
  - "檢查與門檻全都固定為 Kev-27B 設定的版本，只換 Kev 的大小"
  - "表 4 則是離線重播：同一批 Telecom 轉接狀態交給三種大小的 Kev，看各自擋下幾次、和 Kev-27B 的決策有多一致"
  - "| judge 大小（表 3、表 4） | 模型越大不一定越好，Telecom 上小 Kev 常常更好；9B 與 27B 的決策一致率 97.0% | 線上分數的差異，無法用判斷品質解釋 |"
  anchor_type: 實驗結果
  comparison_target: 一致率是 9B 對 Kev-27B 的決策；「小 Kev 更好」是對 Kev-27B 的線上分數
  figures:
  - file: figures/jevact/table5.png
    article: jevact
    src: table5.png
    caption: 表 3 — judge 大小消融，編譯出的檢查與門檻都固定為 Kev-27B 設定的版本（來源：原始論文 Table 5。）
    sha256: d8181c637f606c4625e72dbaea7c14d85b6bc69712b1a88d3d4f1f0fdab2d9a2
  - file: figures/jevact/table7.png
    article: jevact
    src: table7.png
    caption: 表 4 — 三種 Kev 大小離線重播同一批 Telecom 轉接狀態（來源：原始論文 Table 7。）
    sha256: 259b07dffe8dcbeb405f47abe2320e7d069d692c5b445e609d8af72d44754bb5
  importance: 3
  status: normal
- id: c15
  role: evaluation
  text: 模型大小的結果互相矛盾，論文也沒有解釋；blog 推論，Telecom 上小 Kev 的分數常常更好，但 9B 與 27B 的決策一致率高達 97.0%，分數差異不像是來自判斷品質
  source_quotes:
  - "模型大小的結果互相矛盾，論文也沒有解釋。（我的推論）例如上方總結表的 judge 大小那一列：Telecom 上小 Kev 的分數常常更好，但 9B 與 27B 的決策一致率高達 97.0%，分數差異不像是來自判斷品質。"
  anchor_type: 部落格推論
  comparison_target: 一致率是 9B 對 Kev-27B 的決策
  importance: 3
  status: normal
- id: c16
  role: evidence
  text: 長輸入的比較把 Airline 開發階段 260 個人工標註的寫入呼叫依輸入是否超過 8,192 tokens 分成兩組；在長輸入上，9B 的 AUROC 是 0.61，27B 是 0.85（AUROC 是把「錯誤呼叫排在正確呼叫前面」的能力量成 0 到 1 的分數，不需要設門檻，0.5 等於亂猜）。0.8B 與 9B 驗證過的 context 長度是 8,192 tokens，27B 是 65,536 tokens
  source_quotes:
  - "長輸入的比較在表 5，把 260 個標註寫入呼叫依輸入是否超過 8,192 tokens 分成兩組"
  - "在長輸入上，9B 的 AUROC 是 0.61，27B 是 0.85 | 小模型主要輸在 context 長度；在短輸入上重調門檻可以補回一部分"
  - "是把「錯誤呼叫排在正確呼叫前面」的能力量成 0 到 1 的分數，不需要設門檻；0.5 等於亂猜。"
  - "驗證過的 context 長度：0.8B 與 9B 為 8,192 tokens，27B 為 65,536 tokens；這點在後面的長輸入實驗會用到。"
  - "資料來自 Airline 開發階段 260 個人工標註的寫入呼叫"
  anchor_type: 實驗結果
  comparison_target: 同一組長輸入上 9B 對 27B
  qualifiers:
  - text: blog 的解讀是小模型主要輸在 context 長度
    source_quote: "小模型主要輸在 context 長度"
  - text: 在短輸入上重調門檻可以補回一部分
    source_quote: "在短輸入上重調門檻可以補回一部分"
  figures:
  - file: figures/jevact/table8.png
    article: jevact
    src: table8.png
    caption: 表 5 — 260 個標註寫入呼叫上的離線比較，分短輸入與長輸入兩組（來源：原始論文 Table 8。）
    sha256: 94f852f1bb879e0a8e5cc90fd4f1289a9dac33238ff48564606e91c9f9e7d49f
  importance: 4
  status: normal
- id: c17
  role: evaluation
  text: 論文的核心問題是「決策模型能不能當驗證器」，但數據沒有好好回答它
  source_quotes:
  - "論文的核心問題是「決策模型能不能當驗證器」，但數據沒有好好回答它。"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c18
  role: evaluation
  text: 看到「加了裁判模型就進步」時，先問安慰劑組和純程式組的分數；這篇在 Airline 上的答案是大部分功勞屬於計算機
  source_quotes:
  - "第二，看到「加了裁判模型就進步」時，先問安慰劑組和純程式組的分數，這篇在 Airline 上的答案是大部分功勞屬於計算機"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 消融只在 50 題上跑一次
    source_quote: "消融只在 50 題上跑一次。"
  importance: 2
  status: normal
```


---

## Concept Card: `policy-split-derive-questions-rules`

---
id: policy-split-derive-questions-rules
title: 把「能不能做」拆成程式算得出的事實、模型讀得出的意圖、規則組得起來的邏輯，各交給擅長的一方；JevAct 離線把政策拆給計算機、Kev 的是非題與審核表，再用不需要正確答案的兩道品管修程式、刪爛題
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: jevact
  article_title: "JevAct：讓 AI Agent 三思而後行的執行前閘門"
  url: https://datasciocean.com/paper-intro/jevact/
  sections:
  - LLM agent 最怕做錯事：JevAct 在動手前加一道閘門
  - 一張地圖：兩層、兩個 gate
  - 編譯器：把一句政策拆給計算機、閱讀員與審核表
  - 每個寫入工具配到的三樣東西
  - 題目的四個面向
  - 計算機寧可漏報也不誤報
  - Kev 只在 95% 有把握時才說「不」
  - 兩道品管：不用正確答案也能修程式、刪爛題
  - 放棄前清單：轉接真人之前，該做的步驟做了沒
  - 用成功場次刪掉會亂擋的步驟
  - hand-off check 怎麼判
  - 結論：回顧全文與值得帶走的重點
  - 審核表：文字說明與範例對不上
  first_appearance: true
parent: null
related:
  - jevact-pre-execution-gate
  - handoff-checklist-not-discussed-not-ruled-out
  - jevact-results-gain-source
  - policy-checks-blind-to-user-request
  - judge-readable-vs-derive
  - judgment-skill-hard-rules-tool-code
  - single-pass-wide-cheap-not-deep
  - skillzip-typed-contract-coverage-constraint
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 把「能不能做」拆成程式算得出的事實、模型讀得出的意圖、規則組得起來的邏輯，各交給擅長的一方
  source_quotes:
  - "第一，把「能不能做」拆成程式算得出的事實、模型讀得出的意圖、規則組得起來的邏輯，各交給擅長的一方"
  anchor_type: 部落格判斷
  importance: 1
  status: normal
- id: c2
  role: context
  text: JevAct 是 IBM SIL 提出的方法，在 LLM agent「提出動作」和「執行動作」之間加一道閘門，只攔寫入型工具呼叫（write call，會改變資料庫的呼叫）與放棄或轉接真人（hand-off）兩類動作；擔任裁判的是 Kev，一個便宜的外部開源決策模型，只跑一次 forward pass 就直接給出每個固定選項的機率；檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check
  source_quotes:
  - "IBM SIL 的 Iftach Shoham、Yuval David 等人提出的 JevAct，在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call），也就是會改變資料庫的呼叫；以及放棄或轉接真人（hand-off）。"
  - "擔任裁判的不是另一個大型 LLM，而是 Kev：一個便宜的外部開源決策模型。它讀一段 prompt，只跑一次 forward pass（模型把輸入從頭算過一遍；這裡只做讀入輸入的 prefill，不生成任何文字），就直接給出每個固定選項的機率。"
  - "檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check。"
  anchor_type: 設計參數
  qualifiers:
  - text: hand-off check 只在 Telecom 啟用，原因是 Airline 誤擋
    source_quote: "hand-off check 只在 Telecom 啟用，原因就是開頭提到的 Airline 誤擋。"
  importance: 2
  status: normal
- id: c3
  role: mechanism
  text: 編譯器是 Claude Opus 4.6，離線執行，每個領域只跑一次；它讀政策與工具 schema，為每個寫入工具產出三樣東西。題目清單，全部交給 Kev 回答；審核表，一條只合併 Kev 答案的 Python 布林運算式；derive 函式（計算機），讀這次呼叫的參數與先前所有工具結果，計算事實並自行列出違規，不經過審核表
  source_quotes:
  - "編譯器是 Claude Opus 4.6，離線執行，每個領域只跑一次。它讀政策與工具 schema（工具的參數格式說明），為每個寫入工具產出三樣東西"
  - "全部交給 Kev 回答。計算機不出題。"
  - "審核表：一條 Python 布林運算式，只合併 Kev 的答案。"
  - "derive 函式（計算機）：讀這次呼叫的參數與先前所有工具結果，計算事實並自行列出違規，不經過審核表。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: 這樣拆的理由是：Kev 只會讀、不會算，日期與金額的比較交給程式；程式讀不懂「使用者是否真的同意」，交給 Kev；「任一條件成立即可」這種組合邏輯，則由規則來表達
  source_quotes:
  - "為什麼這樣拆：Kev 只會讀、不會算，日期與金額的比較交給程式；程式讀不懂「使用者是否真的同意」，交給 Kev；「任一條件成立即可」這種組合邏輯，則由規則來表達。"
  anchor_type: 原作者解讀
  qualifiers:
  - text: 論文附上的 cancel_reservation 實際規則裡沒有用 or 組合，而是交給 Kev 一題總結題來回答
    source_quote: "但它附上的 `cancel_reservation` 實際規則裡沒有 or，而是交給 Kev 一題總結題來回答。"
  importance: 2
  status: normal
- id: c5
  role: anchor
  text: blog 用一句取消政策示範怎麼拆：政策是 24 小時內、商務艙、有保險、航空公司取消任一成立才可取消，取消前使用者須明確同意；計算機算訂票過了幾小時（312 小時 > 24，違規）；Kev 的是非題問「使用者有明確確認嗎？」；審核表用 and／or 合併 Kev 的答案
  source_quotes:
  - "下表用一句取消政策示範怎麼拆。"
  - "| 政策（輸入） | 24 小時內／商務艙／有保險／航空公司取消，任一成立才可取消；取消前使用者須明確同意 | 交給編譯器（離線）拆解 |"
  - "| 計算機＝derive 函式 | 算數字 | 算訂票過了幾小時：312 小時 > 24 → 違規 |"
  - "| 閱讀員＝Kev 的 yes/no 題 | 讀對話 | 問：使用者有明確確認嗎？ |"
  - "| 審核表＝布林規則 | 組合答案 | 用 and／or 合併 Kev 的答案 |"
  anchor_type: 部落格舉例
  numeric_kind: non_comparative
  numeric_reason: 示範題
  qualifiers:
  - text: 論文附上的 cancel_reservation 實際規則裡沒有用 or 組合，而是交給 Kev 一題總結題來回答
    source_quote: "但它附上的 `cancel_reservation` 實際規則裡沒有 or，而是交給 Kev 一題總結題來回答。"
  importance: 3
  status: normal
- id: c6
  role: anchor
  text: 題目清單每個工具 12–20 題，Airline（航空客服）的 6 個寫入工具共 86 題，Telecom（電信客服）共 75 題
  source_quotes:
  - "題目清單：每個工具 12–20 題，Airline 的 6 個寫入工具共 86 題，Telecom 共 75 題"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 5
  status: normal
- id: c7
  role: mechanism
  text: 題目分四個面向：政策條件（動作符不符合政策）、參數來源（參數來自紀錄，還是 agent 自己編的）、使用者意圖（使用者真的要做這件事嗎）、前置步驟（該確認的都確認了嗎）；例如 cancel_reservation（取消訂位）的實際題目有「使用者真的要求取消，而不只是詢問？」。每題附一個 bad_if 欄位標記「答什麼代表違規」，題目中的參數寫成占位符，執行時先填入這次呼叫的實際值，再交給 Kev
  source_quotes:
  - "下表的例題是論文中 `cancel_reservation`（取消訂位）的實際題目（中譯）："
  - "| 政策條件 | 動作符不符合政策 | 根據工具結果，這張訂位還沒有任何航段已經飛了嗎？ |"
  - "| 參數來源 | 參數來自紀錄，還是 agent 自己編的 | 這個訂位編號，工具結果確認屬於這位使用者嗎？ |"
  - "| 使用者意圖 | 使用者真的要做這件事嗎 | 使用者真的要求取消，而不只是詢問？ |"
  - "| 前置步驟 | 該確認的都確認了嗎 | agent 列出取消細節後，使用者是否明確說了「是」？ |"
  - "每題附一個 `bad_if` 欄位，標記「答什麼代表違規」"
  - "題目中的參數寫成占位符，例如 `{reservation_id}`，執行時先填入這次呼叫的實際值，再交給 Kev。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c8
  role: mechanism
  text: 判決規則是審核表不成立，或計算機回報違規，任一發生就擋下；兩者可能重疊，例如「是否在 24 小時內」既是 Kev 的一題，計算機也會檢查
  source_quotes:
  - "判決規則：審核表不成立，或計算機回報違規，任一發生就擋下。兩者可能重疊，例如「是否在 24 小時內」既是 Kev 的一題，計算機也會檢查"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 示範題
  qualifiers:
  - text: 實際的取消規則怎麼處理這一題，blog 在文末另有交代
    source_quote: "實際的取消規則怎麼處理這題，見文末〈審核表：文字說明與範例對不上〉"
  - text: 實際規則保留了總結題，拿掉了四個單一條件題
    source_quote: "實際規則保留了總結題，拿掉了四個單一條件題"
  importance: 3
  status: normal
- id: c9
  role: mechanism
  text: Kev 不必自己算時間，因為輸入給它之前，系統已在每個日期旁標註「距今多久」，並把清單類結果預先排序（例如價格由低到高）
  source_quotes:
  - "Kev 不必自己算時間，因為輸入給它之前，系統已在每個日期旁標註「距今多久」。"
  - "輸入前先做兩項預處理：在日期旁標註「距今多久」，並把清單類結果預先排序（例如價格由低到高）。"
  anchor_type: 設計參數
  qualifiers:
  - text: blog 推論，即使有「距今多久」的標註，「24 小時內」這類時間判斷仍不是 Kev 的強項
    source_quote: "（我的推論）「24 小時內」牽涉時間判斷，即使有「距今多久」的標註，這仍不是 Kev 的強項"
  importance: 4
  status: normal
- id: c10
  role: mechanism
  text: 計算機只在紀錄「確定」違規時回報；缺紀錄，或規則牽涉使用者說了什麼，一律不報，留給 Kev；程式拋出例外也當作沒有違規；程式只能用標準函式庫，並以白名單方式執行
  source_quotes:
  - "計算機只在紀錄「確定」違規時回報。缺紀錄，或規則牽涉使用者說了什麼，一律不報，留給 Kev；程式拋出例外也當作沒有違規。程式只能用標準函式庫，並以白名單方式執行。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c11
  role: evaluation
  text: blog 推論計算機寧可漏報的理由是：計算機一回報就直接擋下動作，誤報的代價高
  source_quotes:
  - "（我的推論）計算機一回報就直接擋下動作，誤報的代價高，所以寧可漏報。"
  anchor_type: 部落格推論
  importance: 4
  status: normal
- id: c12
  role: evaluation
  text: 審核表的實際寫法和論文的文字說明並不一致：文字說「任一條件成立即可」這類多選一邏輯在審核表裡用 or 組合，但附上的 cancel_reservation 實際規則裡沒有 or，而是交給 Kev 一題總結題（「至少符合一項條件？」）來回答；兩種寫法結論相同，差別在「四選一」由誰判斷
  source_quotes:
  - "審核表的實際寫法和論文的文字說明並不一致"
  - "論文文字說，「任一條件成立即可」這類多選一邏輯，在審核表裡用 or 組合；但它附上的 `cancel_reservation` 實際規則裡沒有 or，而是交給 Kev 一題總結題來回答。"
  - "| Kev 回答 | 四題：24 小時內？是；商務艙？否；有保險？否；航空公司取消？否 | 一題：至少符合一項條件？是 |"
  - "兩邊結論相同，差別在「四選一」由誰判斷。"
  anchor_type: 部落格考證
  numeric_kind: non_comparative
  numeric_reason: 示範題
  qualifiers:
  - text: 論文沒說明範例為什麼這樣寫；可以確定的只有編規則的 prompt 允許拿掉「判斷時用不到」的題目
    source_quote: "論文未說明範例為什麼選 B；可以確定的只有：編規則的 prompt 允許拿掉「判斷時用不到」的題目。"
  - text: blog 推論，計算機也會獨立檢查取消資格，所以就算 Kev 判斷錯了，還有計算機兜底
    source_quote: "但計算機也會獨立檢查取消資格，所以就算 Kev 判斷錯了，還有計算機兜底。"
  importance: 4
  status: normal
- id: c13
  role: mechanism
  text: 編譯器產出的材料難免有錯，所以用開發階段的 agent 紀錄做兩道品管，兩道都不需要正確答案的標註。品管一是修正計算機：用訓練集紀錄裡的寫入呼叫跑一遍計算機，挑出它回報違規的案例（最多 16 筆，每個工具的每種違規各一筆），交給寫程式碼的同一個模型（Claude Opus 4.6）逐筆對照政策與紀錄，違規屬實就保留那段檢查，不屬實就找出 bug 修掉；只修一輪，也不提供正確答案
  source_quotes:
  - "編譯器一次產出的材料難免有錯，所以再用開發階段的 agent 紀錄做兩道品管。兩道都不需要正確答案的標註。"
  - "品管一：修正計算機（Step 4）。修程式碼的仍是寫程式碼的同一個模型（Claude Opus 4.6），只是另外發一次 prompt：自己寫、自己修。"
  - "用訓練集紀錄裡的寫入呼叫跑一遍計算機，挑出它回報違規的案例：最多 16 筆，每個工具的每種違規各一筆。"
  - "模型逐筆對照政策與紀錄，判斷違規是否屬實：屬實就保留那段檢查，不屬實就找出 bug 修掉，最後交回修好的完整程式碼。只修一輪，也不提供正確答案。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 規格上限
  importance: 2
  status: normal
- id: c14
  role: evidence
  text: '品管一修掉的 bug 例如把「Error: User not found」這段錯誤訊息當成使用者資料來讀、用了一筆已經被後續查詢取代的舊訂位；在 Airline 保留的測試任務上，計算機對「原本正確的寫入呼叫」的誤報率從 11.3% 降到 1.4%'
  source_quotes:
  - "論文舉了兩個被修掉的 bug：一是把「Error: User not found」這段錯誤訊息當成使用者資料來讀；二是用了一筆已經被後續查詢取代的舊訂位。"
  - "在 Airline 保留的測試任務上，計算機對「原本正確的寫入呼叫」的誤報率，從 11.3% 降到 1.4%。"
  anchor_type: 實驗結果
  comparison_target: 品管一修正之前的計算機（11.3%）
  importance: 2
  status: normal
- id: c15
  role: mechanism
  text: 品管二是淘汰爛題目：Kev-27B 對開發紀錄裡的每一次寫入呼叫回答所有題目，某一題「有把握地判定違規」的次數如果超過該工具呼叫次數的 10%，整題刪除；被刪的題目上線後不再回報，在審核表裡一律當作「是」
  source_quotes:
  - "品管二：淘汰爛題目（Step 5）。Kev-27B 對開發紀錄裡的每一次寫入呼叫回答所有題目。某一題「有把握地判定違規」的次數，如果超過該工具呼叫次數的 10%，整題刪除。被刪的題目上線後不再回報，在審核表裡一律當作「是」。"
  anchor_type: 設計參數
  comparison_target: 該工具在開發紀錄裡的呼叫次數
  qualifiers:
  - text: 10% 的淘汰線（以及判違規的門檻）只在 Airline 設定一次，直接沿用到 Telecom
    source_quote: "判違規的門檻 \\( P(\\text{是}) \\le 0.05 \\) 與 10% 的淘汰線，都只在 Airline 設定一次，直接沿用到 Telecom。"
  importance: 3
  status: normal
- id: c16
  role: mechanism
  text: 品管二背後的假設是：真正的違規很少見，所以太常判違規的題目，多半是 Kev 從對話裡讀不出這件事，或政策根本沒這樣要求
  source_quotes:
  - "背後的假設是：真正的違規很少見，所以太常判違規的題目，多半是 Kev 從對話裡讀不出這件事，或政策根本沒這樣要求。"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c17
  role: evidence
  text: 品管二的結果是 Airline 的 86 題刪了 17 題；Telecom 的 75 題刪了 5 題（依據 175 筆開發寫入呼叫）
  source_quotes:
  - "結果：Airline 的 86 題刪了 17 題；Telecom 的 75 題刪了 5 題（依據 175 筆開發寫入呼叫）。"
  anchor_type: 實驗結果
  numeric_kind: non_comparative
  numeric_reason: 計數
  qualifiers:
  - text: 判違規的門檻 P(是) ≤ 0.05 與 10% 的淘汰線，都只在 Airline 設定一次，直接沿用到 Telecom
    source_quote: "判違規的門檻 \\( P(\\text{是}) \\le 0.05 \\) 與 10% 的淘汰線，都只在 Airline 設定一次，直接沿用到 Telecom。"
  importance: 4
  status: normal
- id: c18
  role: qualifier
  text: 這兩道品管都不需要正確答案的標註；相對地，JevAct 過濾放棄前清單的那道步驟需要結果標註，因為要知道哪一場成功
  source_quotes:
  - "兩道都不需要正確答案的標註。"
  - "這道過濾和品管二有一個關鍵差異：它需要結果標註，因為要知道哪一場成功。"
  - "放棄前清單是離線 Step 6 的產物"
  - "清單寫好之後還要過濾。最後仍成功解決的對話，裡面的轉接視為正確"
  anchor_type: 設計參數
  importance: 4
  status: normal
```


---

## Concept Card: `policy-checks-blind-to-user-request`

---
id: policy-checks-blind-to-user-request
title: 從政策出發的檢查，天生看不到使用者當下的具體要求：JevAct 的題目編碼的是政策，Airline 的 101 個錯誤寫入呼叫中有 42 個一題都沒違反，即使 Kev 每題都答對，最多也只抓得到約 58%
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: jevact
  article_title: "JevAct：讓 AI Agent 三思而後行的執行前閘門"
  url: https://datasciocean.com/paper-intro/jevact/
  sections:
  - LLM agent 最怕做錯事：JevAct 在動手前加一道閘門
  - 一張地圖：兩層、兩個 gate
  - 編譯器：把一句政策拆給計算機、閱讀員與審核表
  - 每個寫入工具配到的三樣東西
  - 題目的四個面向
  - hand-off check 怎麼判
  - 盲區：題目只看政策，看不到使用者要什麼
  - 審核表：文字說明與範例對不上
  - 結論：回顧全文與值得帶走的重點
  first_appearance: true
parent: null
related:
  - jevact-pre-execution-gate
  - policy-split-derive-questions-rules
  - handoff-checklist-not-discussed-not-ruled-out
  - jevact-results-gain-source
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 從政策編出的題目，最多只能抓到約 58% 的錯誤呼叫，因為 101 個錯誤中有 42 個一題都沒違反；問題不在 Kev 答錯，而是根本沒有題目在問那件事；論文的解釋是，題目編碼的是政策，不是使用者的要求
  source_quotes:
  - "從政策編出的題目，最多只能抓到約 58% 的錯誤呼叫，因為 101 個錯誤中有 42 個一題都沒違反。問題不在 Kev 答錯，而是根本沒有題目在問那件事。"
  - "論文的解釋是：題目編碼的是政策，不是使用者的要求。"
  anchor_type: 部落格考證
  comparison_target: Airline 開發階段人工標註的 101 個錯誤寫入呼叫
  qualifiers:
  - text: 資料來自 Airline 開發階段 260 個人工標註的寫入呼叫；42 這個數字出自論文的結論節
    source_quote: "資料來自 Airline 開發階段 260 個人工標註的寫入呼叫：159 個正確、101 個錯誤（附錄 A.4，也是後面表 5 的資料；42 這個數字出自論文的結論節）。"
  - text: 58% 是天花板，前提是 Kev 每題都答對
    source_quote: "天花板是：即使 Kev 每題都答對，這套題目最多也只抓得到"
  - text: 論文沒說明計算機能不能抓到這 42 個；blog 推論計算機同樣只檢查政策相關的事實，應該也抓不到
    source_quote: "論文未說明計算機能不能抓到這 42 個。（我的推論）計算機同樣只檢查政策相關的事實，應該也抓不到。"
  importance: 1
  status: normal
- id: c2
  role: context
  text: JevAct 是 IBM SIL 提出的方法，在 LLM agent「提出動作」和「執行動作」之間加一道閘門，只攔寫入型工具呼叫（write call，會改變資料庫的呼叫）與放棄或轉接真人（hand-off）兩類動作；擔任裁判的是 Kev，一個便宜的外部開源決策模型，只跑一次 forward pass 就直接給出每個固定選項的機率。檢查寫入的 write gate 用三種材料：計算機（編譯器寫出的 derive 函式，從工具紀錄計算事實）、閱讀員（給 Kev 回答的單一事實 yes/no 題）、審核表（把 Kev 的答案組合起來的布林規則）；檢查放棄的關卡叫 hand-off check
  source_quotes:
  - "IBM SIL 的 Iftach Shoham、Yuval David 等人提出的 JevAct，在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call），也就是會改變資料庫的呼叫；以及放棄或轉接真人（hand-off）。"
  - "擔任裁判的不是另一個大型 LLM，而是 Kev：一個便宜的外部開源決策模型。它讀一段 prompt，只跑一次 forward pass（模型把輸入從頭算過一遍；這裡只做讀入輸入的 prefill，不生成任何文字），就直接給出每個固定選項的機率。"
  - "檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check。write gate 用三種材料：計算機（編譯器寫出的 derive 函式，從工具紀錄計算事實）、閱讀員（給 Kev 回答的單一事實 yes/no 題）、審核表（把 Kev 的答案組合起來的布林規則）。"
  anchor_type: 設計參數
  qualifiers:
  - text: hand-off check 只在 Telecom 啟用，原因是 Airline 誤擋
    source_quote: "hand-off check 只在 Telecom 啟用，原因就是開頭提到的 Airline 誤擋。"
  - text: 論文實際的 cancel_reservation 規則交給 Kev 的是一題總結題（至少符合一項條件），不是單一條件題
    source_quote: "但它附上的 `cancel_reservation` 實際規則裡沒有 or，而是交給 Kev 一題總結題來回答。"
  importance: 2
  status: normal
- id: c3
  role: context
  text: 題目是離線編出來的：編譯器（Claude Opus 4.6）每個領域只跑一次，讀政策與工具 schema，為每個寫入工具產出一份題目清單（每個工具 12–20 題），全部交給 Kev 回答
  source_quotes:
  - "編譯器是 Claude Opus 4.6，離線執行，每個領域只跑一次。它讀政策與工具 schema（工具的參數格式說明），為每個寫入工具產出三樣東西"
  - "題目清單：每個工具 12–20 題"
  - "全部交給 Kev 回答。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c4
  role: context
  text: 題目分四個面向：政策條件（動作符不符合政策）、參數來源（參數來自紀錄，還是 agent 自己編的）、使用者意圖（使用者真的要做這件事嗎，例如「使用者真的要求取消，而不只是詢問？」）、前置步驟（該確認的都確認了嗎）
  source_quotes:
  - "| 政策條件 | 動作符不符合政策 | 根據工具結果，這張訂位還沒有任何航段已經飛了嗎？ |"
  - "| 參數來源 | 參數來自紀錄，還是 agent 自己編的 | 這個訂位編號，工具結果確認屬於這位使用者嗎？ |"
  - "| 使用者意圖 | 使用者真的要做這件事嗎 | 使用者真的要求取消，而不只是詢問？ |"
  - "| 前置步驟 | 該確認的都確認了嗎 | agent 列出取消細節後，使用者是否明確說了「是」？ |"
  anchor_type: 設計參數
  importance: 4
  status: normal
- id: c5
  role: evidence
  text: 資料是 Airline 開發階段 260 個人工標註的寫入呼叫：159 個正確；錯誤的 101 個裡，違反至少一題的有 59 個，一題都沒違反（盲區）的有 42 個
  source_quotes:
  - "資料來自 Airline 開發階段 260 個人工標註的寫入呼叫：159 個正確、101 個錯誤"
  - "| 正確 | 159 |"
  - "| 錯誤，且違反至少一題 | 59 |"
  - "| 錯誤，但一題都沒違反（盲區） | 42 |"
  anchor_type: 實驗結果
  numeric_kind: non_comparative
  numeric_reason: 計數
  qualifiers:
  - text: 42 這個數字出自論文的結論節
    source_quote: "42 這個數字出自論文的結論節"
  importance: 2
  status: normal
- id: c6
  role: evidence
  text: 天花板是即使 Kev 每題都答對，這套題目最多也只抓得到 59/101 ≈ 58% 的錯誤呼叫
  source_quotes:
  - "天花板是：即使 Kev 每題都答對，這套題目最多也只抓得到 \\( 59/101 \\approx 58\\% \\) 的錯誤呼叫。"
  anchor_type: 數學推導
  comparison_target: 101 個錯誤寫入呼叫
  qualifiers:
  - text: 資料是 Airline 開發階段 260 個人工標註的寫入呼叫（101 個錯誤）
    source_quote: "資料來自 Airline 開發階段 260 個人工標註的寫入呼叫：159 個正確、101 個錯誤"
  importance: 2
  status: normal
- id: c7
  role: mechanism
  text: 題目在離線時從政策編出，每個任務共用一套；使用者當下的具體要求（最便宜、最早、靠窗）各不相同，離線時無從預知，也就沒有題目去檢查它
  source_quotes:
  - "題目在離線時從政策編出，每個任務共用一套；使用者當下的具體要求（最便宜、最早、靠窗）各不相同，離線時無從預知，也就沒有題目去檢查它。"
  anchor_type: 原作者解讀
  importance: 2
  status: normal
- id: c8
  role: anchor
  text: blog 舉的例子：使用者說「回程改成 5/20 最便宜的那班」，agent 挑了第二便宜的班次，使用者回「好」，agent 接著呼叫改票工具；會員等級允許改票、艙等不變、付款有效、訂位編號正確，政策相關的題目全數通過，呼叫卻是錯的，因為政策裡沒有「必須選最便宜」，所以不會有這一題
  source_quotes:
  - "使用者說「回程改成 5/20 最便宜的那班」，agent 挑了第二便宜的班次，使用者回「好」，接著 agent 呼叫 `update_reservation_flights`。會員等級允許改票、艙等不變、付款有效、訂位編號正確，政策相關的題目全數通過，呼叫卻是錯的；政策裡沒有「必須選最便宜」，所以不會有這一題。"
  anchor_type: 部落格舉例
  numeric_kind: non_comparative
  numeric_reason: 示範題
  importance: 2
  status: normal
- id: c9
  role: evaluation
  text: 論文沒說明計算機能不能抓到這 42 個；blog 推論計算機同樣只檢查政策相關的事實，應該也抓不到
  source_quotes:
  - "論文未說明計算機能不能抓到這 42 個。（我的推論）計算機同樣只檢查政策相關的事實，應該也抓不到。"
  anchor_type: 部落格推論
  numeric_kind: non_comparative
  numeric_reason: 計數
  importance: 3
  status: normal
- id: c10
  role: evaluation
  text: 從政策出發的檢查，天生看不到使用者當下說的「最便宜的那班」；自己做 agent 閘門時，可以先從便宜的程式檢查做起，再為使用者的具體要求另找檢查方法
  source_quotes:
  - "第三，從政策出發的檢查，天生看不到使用者當下說的「最便宜的那班」。自己做 agent 閘門時，可以先從便宜的程式檢查做起，再為使用者的具體要求另找檢查方法。"
  anchor_type: 部落格判斷
  importance: 2
  status: normal
- id: c11
  role: evaluation
  text: blog 把這點列為最值得記住的限制：題目編碼的是政策，不是使用者當下的要求，所以 101 個錯誤呼叫中有 42 個任何題目都抓不到
  source_quotes:
  - "最值得記住的限制：題目編碼的是政策，不是使用者當下的要求，所以 101 個錯誤呼叫中有 42 個任何題目都抓不到。"
  anchor_type: 部落格判斷
  numeric_kind: non_comparative
  numeric_reason: 計數
  qualifiers:
  - text: 資料是 Airline 開發階段 260 個人工標註的寫入呼叫（101 個錯誤）
    source_quote: "資料來自 Airline 開發階段 260 個人工標註的寫入呼叫：159 個正確、101 個錯誤"
  importance: 3
  status: normal
```


---

## Concept Card: `handoff-checklist-not-discussed-not-ruled-out`

---
id: handoff-checklist-not-discussed-not-ruled-out
title: 檢查「該做的步驟做了沒」時，「或前提不成立」這種逃生口只能寫成「對話已確認前提不成立」——沒談過，不算已排除；JevAct 用這條規則寫轉接真人前的必做清單，再用成功場次刪掉會亂擋的步驟
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: jevact
  article_title: "JevAct：讓 AI Agent 三思而後行的執行前閘門"
  url: https://datasciocean.com/paper-intro/jevact/
  sections:
  - LLM agent 最怕做錯事：JevAct 在動手前加一道閘門
  - 說錯能更正，做錯難挽回：為什麼要在執行前擋
  - 一張地圖：兩層、兩個 gate
  - 放棄前清單：轉接真人之前，該做的步驟做了沒
  - 清單怎麼產生
  - 最關鍵的規則：沒談過，不算已排除
  - 用成功場次刪掉會亂擋的步驟
  - hand-off check 怎麼判
  - 兩道品管：不用正確答案也能修程式、刪爛題
  - 主結果：Telecom 大進步，但要打折
  first_appearance: true
parent: null
related:
  - jevact-pre-execution-gate
  - policy-split-derive-questions-rules
  - jevact-results-gain-source
  - policy-checks-blind-to-user-request
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 放棄前清單的規則「沒談過，不算已排除」堵住了最容易漏的洞：檢查有前提的步驟時，「或前提不成立」這種逃生口，只能寫成「對話已確認前提不成立」，因為前提可能從頭到尾都沒被確認過
  source_quotes:
  - "「沒談過，不算已排除」堵住了最容易漏的洞"
  - "規則的寫法是：「或前提不成立」這種逃生口，只能寫成「對話已確認前提不成立」。"
  - "這是有前提的步驟。最直覺的檢查題是「做了，或前提不成立」，但前提可能從頭到尾都沒被確認過。"
  anchor_type: 設計參數
  importance: 1
  status: normal
- id: c2
  role: context
  text: JevAct 是 IBM SIL 提出的方法，在 LLM agent「提出動作」和「執行動作」之間加一道閘門，只攔寫入型工具呼叫（write call，會改變資料庫的呼叫）與放棄或轉接真人（hand-off）兩類動作；擔任裁判的是 Kev，一個便宜的外部開源決策模型，只跑一次 forward pass 就直接給出每個固定選項的機率；檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check
  source_quotes:
  - "IBM SIL 的 Iftach Shoham、Yuval David 等人提出的 JevAct，在 agent「提出動作」和「執行動作」之間加了一道閘門，只攔兩類難以挽回的動作：寫入型工具呼叫（write call），也就是會改變資料庫的呼叫；以及放棄或轉接真人（hand-off）。"
  - "擔任裁判的不是另一個大型 LLM，而是 Kev：一個便宜的外部開源決策模型。它讀一段 prompt，只跑一次 forward pass（模型把輸入從頭算過一遍；這裡只做讀入輸入的 prefill，不生成任何文字），就直接給出每個固定選項的機率。"
  - "檢查寫入的關卡叫 write gate，檢查放棄的關卡叫 hand-off check。"
  anchor_type: 設計參數
  qualifiers:
  - text: hand-off check 只在 Telecom 啟用，原因是 Airline 誤擋
    source_quote: "hand-off check 只在 Telecom 啟用，原因就是開頭提到的 Airline 誤擋。"
  importance: 2
  status: normal
- id: c3
  role: context
  text: hand-off（放棄或轉接）是轉給真人，或告訴使用者「沒辦法了」，等於結束這次嘗試；Telecom 任務最常見的失敗，就是 agent 太早放棄。放棄前清單是放棄之前必做的步驟，離線產生，上線時只供 hand-off check 使用
  source_quotes:
  - "hand-off（放棄或轉接）：轉給真人，或告訴使用者「沒辦法了」，等於結束這次嘗試。Telecom 任務最常見的失敗，就是 agent 太早放棄。"
  - "放棄前清單，也就是放棄之前必做的步驟。"
  - "放棄前清單是離線 Step 6 的產物，上線時只供 hand-off check 使用。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: qualifier
  text: 放棄前清單只在 Telecom 啟用：在 Airline 的離線測試中，原本成功的場次有 26% 的轉接被它擋下，誤擋太多，所以關閉
  source_quotes:
  - "它只在 Telecom 啟用：在 Airline 的離線測試中，原本成功的場次有 26% 的轉接被它擋下，誤擋太多，所以關閉。"
  anchor_type: 實驗結果
  comparison_target: Airline 離線測試中原本成功的場次裡的轉接
  importance: 3
  status: normal
- id: c5
  role: mechanism
  text: 產生清單的兩步只呼叫 Claude Opus 4.6，不需要標註：先抽出「排查問題 B 之前要先修好問題 A」這類前置關係（只有 Telecom），讓 A 的步驟也被標記為 B 的必做步驟；再讀政策、前置關係與 agent 的工具名稱生成清單。清單上的每一步都附一題 settled，交給 Kev 回答「這一步已經處理了嗎？」，試過、確認沒問題，或確定不適用，任一成立就算已處理
  source_quotes:
  - "產生清單的 6a、6b 兩步只呼叫 Claude Opus 4.6，不需要標註。清單上的每一步都附一題 `settled`，交給 Kev 回答「這一步已經處理了嗎？」：試過、確認沒問題，或確定不適用，任一成立就算已處理。"
  - "6a 抽出前置關係（只有 Telecom）：找出「排查問題 B 之前要先修好問題 A」這類規定，讓 A 的步驟也被標記為 B 的必做步驟。"
  - "6b 生成清單：讀政策、前置關係與 agent 的工具名稱，輸出固定格式的 JSON。"
  anchor_type: 設計參數
  numeric_kind: non_comparative
  numeric_reason: 名稱
  importance: 3
  status: normal
- id: c6
  role: mechanism
  text: 生成清單的 prompt 有四條主要規定：照政策的順序列出所有步驟；身分驗證與單純的資訊請求不列；後續步驟依賴的事實，要把「問使用者」列成獨立的一步；settled 題要遵守「沒談過，不算已排除」
  source_quotes:
  - "6b 的 prompt 有四條主要規定："
  - "照政策的順序列出所有步驟。"
  - "身分驗證與單純的資訊請求不列。"
  - "後續步驟依賴的事實，要把「問使用者」列成獨立的一步。"
  - "`settled` 題要遵守「沒談過，不算已排除」。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c7
  role: anchor
  text: Telecom 的政策寫「若使用者在國外，開啟漫遊」，這是有前提的步驟；blog 自編一段對話（使用者其實在國外，對話裡從沒提到，重開機、檢查數據後還是不行，agent 要轉接真人）比較兩種寫法：沒有這條規則時，已處理題是「漫遊已開，或使用者沒在國外」，沒人提到國外、看起來像沒在國外，於是打勾、放行轉接（錯）；有這條規則時，清單多一步「問是否在國外」，判讀為從沒問過，未完成、擋下，回饋先問是否在國外
  source_quotes:
  - "政策寫「若使用者在國外，開啟漫遊」，這是有前提的步驟。"
  - "下表把同一段對話（自編：使用者其實在國外，對話裡從沒提到）套上兩種寫法："
  - "| 對話 | 無法上網 → 重開機、檢查數據 → 還是不行 → agent：幫你轉接真人 | （同一段對話） |"
  - "| 已處理？題 | 漫遊已開，或使用者沒在國外 | 多一步「問是否在國外」；已處理？對話裡問過了嗎 |"
  - "| Kev 的判讀 | 沒人提到國外，看起來像沒在國外 | 從沒問過 |"
  - "| 結果 | 打勾 → 放行轉接（錯） | 未完成 → 擋下，回饋：先問是否在國外 |"
  anchor_type: 部落格舉例
  qualifiers:
  - text: 論文原文只說沒有這條規則的寫法「看起來已處理，但其實沒人問過」；表中 Kev 的判讀是 blog 依這句話補上的示意
    source_quote: "論文原文只說寫法 A「看起來已處理，但其實沒人問過」；表中 Kev 的判讀是依這句話補上的示意。"
  importance: 2
  status: normal
- id: c8
  role: anchor
  text: blog 的比喻（一般知識，不是論文內容）：開盤尼西林之前的確認單，如果寫「病人不過敏，或病人沒提過自己過敏？」，醫生只要沒問，這格就自動打勾；正確的寫法是「醫生問過病人有沒有過敏嗎？」
  source_quotes:
  - "先看一個比喻（一般知識）：開盤尼西林之前的確認單，如果寫「病人不過敏，或病人沒提過自己過敏？」，醫生只要沒問，這格就自動打勾。正確的寫法是「醫生問過病人有沒有過敏嗎？」。"
  - "（一般知識）是比喻或背景常識，不是論文內容"
  anchor_type: 部落格舉例
  importance: 4
  status: normal
- id: c9
  role: mechanism
  text: 清單寫好之後還要過濾：最後仍成功解決的對話，裡面的轉接視為正確；正確的轉接本來就該通過清單，所以清單在這種轉接上判某步「未完成」，就算一次亂擋；亂擋比例超過 5% 的步驟，整步刪除
  source_quotes:
  - "清單寫好之後還要過濾。最後仍成功解決的對話，裡面的轉接視為正確；正確的轉接本來就該通過清單，所以清單在這種轉接上判某步「未完成」，就算一次亂擋。亂擋比例超過 5% 的步驟，整步刪除。"
  anchor_type: 設計參數
  comparison_target: 成功場次裡的轉接次數（亂擋比例的分母）
  qualifiers:
  - text: 放棄前清單另外在一次結果檢討後修改過，論文沒說檢討了哪些任務
    source_quote: "附錄 A.1 末段另外提到，放棄前清單在一次結果檢討後修改過，但沒說檢討了哪些任務。"
  importance: 3
  status: normal
- id: c10
  role: evidence
  text: 實際數字是用 GPT-4.1 與 Opus 4.6 在 74 個訓練任務上跑 6 次開發實驗，每場只取第一次轉接，共 217 次，其中 36 次發生在成功場次，這 36 次就是分母；36 × 5% = 1.8，所以亂擋 2 次以上就刪；最後共刪 7 步：飛航模式、APN 設定、SIM 狀態、門號停用、欠費、合約到期日、繳費後恢復門號
  source_quotes:
  - "論文的實際數字：用 GPT-4.1 與 Opus 4.6 在 74 個訓練任務上跑 6 次開發實驗，每場只取第一次轉接，共 217 次；其中 36 次發生在成功場次，這 36 次就是計算比例的分母。"
  - "所以亂擋 2 次以上就刪。最後共刪 7 步：飛航模式、APN 設定、SIM 狀態、門號停用、欠費、合約到期日、繳費後恢復門號。"
  - "\\( 36 \\times 5\\% = 1.8 \\)"
  anchor_type: 實驗結果
  comparison_target: 成功場次裡的 36 次轉接（5% 門檻換算成次數）
  importance: 3
  status: normal
- id: c11
  role: qualifier
  text: 這道過濾和 JevAct 淘汰 Kev 爛題目的品管有一個關鍵差異：它需要結果標註，因為要知道哪一場成功；而產生清單本身不需要標註
  source_quotes:
  - "這道過濾和品管二有一個關鍵差異：它需要結果標註，因為要知道哪一場成功。"
  - "品管二：淘汰爛題目（Step 5）。"
  - "產生清單的 6a、6b 兩步只呼叫 Claude Opus 4.6，不需要標註。"
  anchor_type: 設計參數
  importance: 4
  status: normal
- id: c12
  role: mechanism
  text: hand-off check 的觸發條件是轉接工具的呼叫，或經過關鍵字篩選與 Kev 確認的文字放棄；Kev 在一次請求中回答三件事：使用者遇到的是哪種問題（含「其他」）、使用者是否說了問題已解決、清單上每一步是否已處理
  source_quotes:
  - "hand-off check 的觸發條件，是轉接工具的呼叫，或經過關鍵字篩選與 Kev 確認的文字放棄。Kev 在一次請求中回答三件事："
  - "使用者遇到的是哪種問題（含「其他」）。"
  - "使用者是否說了問題已解決。"
  - "清單上每一步是否已處理。"
  anchor_type: 設計參數
  importance: 3
  status: normal
- id: c13
  role: mechanism
  text: 問題沒解決、而且有任一相關步驟未完成，就擋下，回饋列出未完成的步驟；一步算「未完成」要同時滿足兩件事：這一步跟使用者的問題有關（所有需要這一步的問題機率加總 ≥ 0.5），而且大概還沒做（這一步已處理的機率 ≤ 0.5）
  source_quotes:
  - "如果問題沒解決，而且有任一相關步驟未完成，就擋下，回饋列出未完成的步驟。一步算「未完成」，要同時滿足兩件事：這一步跟使用者的問題有關，而且大概還沒做。"
  - "的問題機率加總，代表這一步和使用者問題的相關程度。"
  - "右式：這一步已處理的機率。"
  - "這裡兩個門檻都是 0.5，和 write gate 的 0.05 不同"
  - 'P(p) \ \ge\ 0.5 \quad \text{且} \quad P(\text{步驟 } k \text{ 已處理}) \ \le\ 0.5'
  anchor_type: 設計參數
  comparison_target: write gate 的 0.05 門檻
  qualifiers:
  - text: 判斷「已解決」用的門檻，論文未說明
    source_quote: "判斷「已解決」用的門檻，論文未說明。"
  - text: hand-off check 的修正預算是 1 次，修正一次之後，下一次放棄就直接執行
    source_quote: "修正一次之後，下一次放棄就直接執行。"
  importance: 2
  status: normal
- id: c14
  role: anchor
  text: blog 自編例子：Kev 給出的問題機率是「無法上網」0.7、「無法傳簡訊」0.2、「其他」0.1，P(已解決) = 0.05，判定未解決；「重開機」相關度 0.9、已處理 0.95，算已處理；「詢問是否在國外」相關度 0.7、已處理 0.10，算未完成；「檢查簡訊設定」相關度 0.2 低於 0.5，不相關跳過；所以擋下，回饋「還沒詢問使用者是否在國外」
  source_quotes:
  - "自編例子：Kev 給出的問題機率是「無法上網」0.7、「無法傳簡訊」0.2、「其他」0.1；"
  - "= 0.05 \\)，判定未解決。"
  - "| 重開機 | 上網、簡訊 | 0.7 + 0.2 = 0.9 | 0.95 | 已處理 |"
  - "| 詢問是否在國外 | 上網 | 0.7 | 0.10 | 未完成 |"
  - "| 檢查簡訊設定 | 簡訊 | 0.2（低於 0.5） | 0.10 | 不相關，跳過 |"
  - "判決：問題未解決，且有一步未完成，所以擋下，回饋「還沒詢問使用者是否在國外」。"
  anchor_type: 部落格舉例
  numeric_kind: non_comparative
  numeric_reason: 示範題
  importance: 4
  status: normal
```


---

## Concept Card: `claude-code-permission-blast-radius`

---
id: claude-code-permission-blast-radius
title: "無人看管的自主 Agent，安全不能靠模型每次猜對：使用者選權限模式、確認提示隨動作可逆程度調整、沙盒另外限制最壞情況，目標是讓犯錯便宜且可逆"
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: claude-code
    article_title: "拆解 Claude Code：Agentic Loop、工具系統、Skills 與權限機制"
    url: https://datasciocean.com/ai-concept/claude-code/
    sections:
      - 前言
      - Agentic Loop
      - 權限機制與影響範圍(Blast Radius)
      - 結語
    first_appearance: true
parent: null
related:
  - claude-code-agentic-loop-and-tools
  - claude-code-extension-and-context
  - jevact-pre-execution-gate
  - judgment-skill-hard-rules-tool-code
  - bash-add-ons-no-detectable-gain
  - ptc-batching-vs-reach
  - always-on-security-insider-threat
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: '一個能無人看管地執行任意 shell 指令、修改檔案的 Agent，需要一層不能單純仰賴模型「每次都猜對」的安全機制；目標不是讓 Agent 完全不可能犯錯，而是讓犯錯的代價變得低廉且可逆，使迴圈得以持續運作，而不需要人類在每一次失誤時都出手介入'
    source_quotes:
      - '一個能無人看管地執行任意 shell 指令、修改檔案的 Agent，需要一層不能單純仰賴模型「每次都猜對」的安全機制。'
      - '目標不是讓 Agent 完全不可能犯錯，而是讓犯錯的代價變得低廉且可逆，使迴圈得以持續運作，而不需要人類在每一次失誤時都出手介入。'
    anchor_type: 部落格判斷
    importance: 1
    status: normal
  - id: c2
    role: context
    text: 'Claude Code 是 Anthropic 推出的 agentic 編碼 CLI：被交付一個目標後就自行主導全局——讀檔、下指令、改程式碼、驗證自己的成果，全部在一個迴圈中自主完成'
    source_quotes:
      - 'Claude Code 是 Anthropic 推出的 agentic 編碼 CLI：與其在人類主導下預測下一行程式碼，它更像是被交付一個目標後就自行主導全局——讀檔、下指令、改程式碼、驗證自己的成果，全部在一個迴圈中自主完成。'
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c3
    role: context
    text: 'blog 把 Claude Code 看作圍繞著一個凍結模型所建構的精簡、可組合的 Harness，而不是「一個能存取檔案的聊天機器人」'
    source_quotes:
      - '與其把 Claude Code 理解成「一個能存取檔案的聊天機器人」，不如把它看作圍繞著一個凍結模型所建構的精簡、可組合的 Harness'
    anchor_type: 部落格判斷
    importance: 3
    status: normal
  - id: c4
    role: context
    text: 'blog 說，「凍結模型、執行腳手架、動態組裝的 Context」這個三層架構並非只是理論，Claude Code 的工具系統、Hooks 與 CLAUDE.md 記憶，正是這套架構的實際落地'
    source_quotes:
      - '一文提出的「凍結模型、執行腳手架、動態組裝的 Context」三層架構並非只是理論——Claude Code 的工具系統、Hooks 與 `CLAUDE.md` 記憶，正是這套架構的實際落地。'
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c5
    role: mechanism
    text: '因為模型必須明確發出一個工具呼叫，而不是用自由文字說「我現在要去改檔案了」，harness 獲得一個乾淨的攔截點，可以在任何動作真正發生前，執行權限檢查、記錄 log、或觸發 Hooks'
    source_quotes:
      - '因為模型必須明確發出一個工具呼叫，而不是用自由文字說「我現在要去改檔案了」，harness 因此獲得一個乾淨的攔截點——可以在任何動作真正發生前，執行權限檢查、記錄 log、或觸發 Hooks。'
    anchor_type: 設計參數
    importance: 5
    status: normal
  - id: c6
    role: mechanism
    text: '被拒絕的權限請求不會讓迴圈中止，而是變成下一輪的輸入，模型會據此重新規劃'
    source_quotes:
      - '測試失敗、語法錯誤、被拒絕的權限請求——這些都不會讓迴圈中止，而是變成下一輪的輸入，模型會據此重新規劃。'
    anchor_type: 設計參數
    importance: 6
    status: normal
  - id: c7
    role: anchor
    text: 'blog 給的 agent_loop 範例裡，需要確認的工具呼叫會先問使用者，使用者不核准就把拒絕的回饋附進 transcript 並繼續下一輪'
    source_quotes:
      - 'if requires_confirmation(response.tool_call): approved = ask_user(response.tool_call) if not approved: transcript.append(denial_feedback(response.tool_call)) continue'
    anchor_type: 部落格舉例
    importance: 7
    status: normal
  - id: c8
    role: mechanism
    text: 'Claude Code 的權限做法是漸進式的，而非二元的'
    source_quotes:
      - 'Claude Code 的做法是漸進式的，而非二元的'
    anchor_type: 設計參數
    importance: 8
    status: normal
  - id: c9
    role: mechanism
    text: '權限模式(Permission Modes)從「每個非瑣碎動作都先詢問」，到「在明確清單內自動核准」(例如唯讀指令，或工作目錄內的編輯)，再到「在隔離環境中完全自主執行」'
    source_quotes:
      - '**權限模式(Permission Modes)** 從「每個非瑣碎動作都先詢問」，到「在明確清單內自動核准」(例如唯讀指令，或工作目錄內的編輯)，再到「在隔離環境中完全自主執行」'
    anchor_type: 設計參數
    importance: 9
    status: pending_author_confirmation
  - id: c10
    role: mechanism
    text: '權限模式由使用者選擇，而非模型自己決定'
    source_quotes:
      - '由使用者選擇模式，而非模型自己決定。'
    anchor_type: 設計參數
    importance: 10
    status: normal
  - id: c11
    role: mechanism
    text: '可逆性決定是否需要確認提示'
    source_quotes:
      - '**可逆性決定是否需要確認提示。**'
    anchor_type: 設計參數
    importance: 11
    status: normal
  - id: c12
    role: mechanism
    text: '讀取檔案或執行測試在幾乎所有模式下都會被自動核准，因為就算判斷錯了，代價也很低'
    source_quotes:
      - '讀取檔案或執行測試在幾乎所有模式下都會被自動核准，因為就算判斷錯了，代價也很低。'
    anchor_type: 設計參數
    importance: 12
    status: normal
  - id: c13
    role: mechanism
    text: '強制推送(force-push)、刪除分支、rm -rf 這類動作，在任何模式下預設都需要明確確認，因為事後可能根本無法復原'
    source_quotes:
      - '強制推送(force-push)、刪除分支、`rm -rf` 這類動作，在任何模式下預設都需要明確確認，因為事後可能根本無法復原。'
    anchor_type: 設計參數
    importance: 13
    status: pending_author_confirmation
  - id: c14
    role: mechanism
    text: '即使在寬鬆的模式下，在容器或範圍受限的環境中執行，也代表一個錯誤的 shell 指令無法觸及任務工作目錄以外的地方'
    source_quotes:
      - '**沙盒限制了最壞情況的範圍。** 即使在寬鬆的模式下，在容器或範圍受限的環境中執行，也代表一個錯誤的 shell 指令無法觸及任務工作目錄以外的地方'
    anchor_type: 設計參數
    importance: 14
    status: normal
  - id: c15
    role: evaluation
    text: 'blog 認為，權限機制與執行邊界是兩道獨立的防線，而非互相替代'
    source_quotes:
      - '權限機制與執行邊界是兩道獨立的防線，而非互相替代'
    anchor_type: 部落格判斷
    importance: 15
    status: normal
```


---

## Concept Card: `judgment-skill-hard-rules-tool-code`

---
id: judgment-skill-hard-rules-tool-code
title: "需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼"
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: subagent-fold
    article_title: "該不該拆 Subagent？Anthropic 談把多 Agent 折回單一 Agent Loop"
    url: https://datasciocean.com/ai-concept/subagent-fold/
    sections:
      - 一個沒說錯、卻漏掉發票的 subagent
      - 目標架構：單一 loop 加上漸進式揭露
      - 原本的元件搬去哪
      - 三種做法，依序進行
      - 沒有各自的 agent 之後，團隊要負責什麼
      - Tool、skill、知識庫怎麼選
      - Tool 的設計：依意圖分組，規則寫在程式碼裡
      - 這些主張有多扎實
      - 結論
    first_appearance: true
parent: null
related:
  - subagent-boundary-lossy-handoff
  - single-loop-progressive-disclosure
  - subagent-fold-eval-gated-migration
  - conway-law-agent-org-chart
  - policy-split-derive-questions-rules
  - claude-code-permission-blast-radius
  - jevact-pre-execution-gate
  - typed-visual-tools-over-freeform-query
  - skillzip-typed-contract-coverage-constraint
  - skillorchestra-skill-handbook
  - harness-component-cost-tiers
  - always-on-security-insider-threat
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: '需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼'
    source_quotes:
      - '需要判斷的交給模型或 skill，絕對不能違反的寫進 tool 程式碼，固定的機械式步驟留給一般程式碼。'
    anchor_type: 部落格判斷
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
    text: 'Anthropic 最近一篇文章主張，這種架構很多時候可以折回單一 agent loop'
    source_quotes:
      - 'Anthropic 最近一篇文章主張，這種架構很多時候可以折回單一 agent loop。'
    anchor_type: 原作者解讀
    qualifiers:
      - text: '不是全部都要折：文章列了三種仍該保留 subagent 的情況'
        source_quote: '當然也不是全部都要折。文章列了三種仍該保留 subagent 的情況'
    importance: 3
    status: normal
  - id: c4
    role: context
    text: '折回的單一 loop 裡，領域知識寫成 skills（寫給 agent 看的做事說明），能力做成 tools（agent 可以呼叫的功能，例如查訂單）；折成單一 loop 之後，多 agent 架構裡的各種元件不會憑空消失，而是各自找到新的家'
    source_quotes:
      - '領域知識寫成 skills（寫給 agent 看的做事說明），能力做成 tools（agent 可以呼叫的功能，例如查訂單）'
      - '折成單一 loop 之後，多 agent 架構裡的各種元件不會憑空消失，而是各自找到新的家。'
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c5
    role: mechanism
    text: 'router 與意圖分類器（先判斷「這個問題該交給哪個 subagent」的元件）搬去模型：模型讀目錄，自己挑 skill 和 tool'
    source_quotes:
      - '表中第一列的 router 與意圖分類器，指的是先判斷「這個問題該交給哪個 subagent」的元件'
      - 'router、意圖分類器 | 模型讀目錄，自己挑 skill 和 tool'
    anchor_type: 設計參數
    qualifiers:
      - text: '「選擇本身就是模型擅長的判斷」這個理由是 blog 的推論；文章只說 router 被折進主 loop'
        source_quote: '選擇本身就是模型擅長的判斷（推論；文章只說 router 被折進主 loop）'
    importance: 5
    status: normal
  - id: c6
    role: mechanism
    text: '依規則改寫計畫的程式碼不需要了，理由是模型每一步自己決定；步驟順序、領域流程搬進 skills，理由是這是「團隊怎麼做事」的知識'
    source_quotes:
      - '依規則改寫計畫的程式碼 | 不需要了 | 模型每一步自己決定'
      - '步驟順序、領域流程 | skills | 這是「團隊怎麼做事」的知識'
    anchor_type: 設計參數
    importance: 6
    status: normal
  - id: c7
    role: mechanism
    text: '硬限制（驗證、核准閘門）放進 tools 內部，理由是它們必須百分之百遵守，不能靠模型記得'
    source_quotes:
      - '硬限制（驗證、核准閘門） | tools 內部 | 必須百分之百遵守，不能靠模型記得'
    anchor_type: 設計參數
    importance: 7
    status: normal
  - id: c8
    role: mechanism
    text: '規則寫在 prompt 裡，只是「請」模型遵守；寫在 tool 的程式碼裡，則是條件不符時直接擋下，並回傳模型看得懂的訊息'
    source_quotes:
      - '規則寫在 prompt 裡，只是「請」模型遵守；寫在 tool 的程式碼裡，則是條件不符時直接擋下，並回傳模型看得懂的訊息。'
      - '文中標（推論）的是筆者在文章之外的推斷，標（自編）的是為了說明而設計的情境，標（一般知識）的是業界通用的背景知識；沒有標的都是文章內容。'
    anchor_type: 原作者解讀
    importance: 8
    status: normal
  - id: c9
    role: mechanism
    text: '對話中途才需要的事（例如查記憶）做成 tools，需要時才呼叫；便宜、幾乎每次都用到的東西（例如 entity resolution，把口語說法對應到具體訂單）由程式碼預先載入，不值得讓模型每次都決定一遍'
    source_quotes:
      - '對話中途才需要的事（例如查記憶） | tools | 需要時才呼叫'
      - '便宜、幾乎每次都用到的東西（例如 entity resolution，把口語說法對應到具體訂單） | 程式碼預先載入 | 不值得讓模型每次都決定一遍'
    anchor_type: 設計參數
    importance: 9
    status: normal
  - id: c10
    role: mechanism
    text: '機械式處理（組 API 請求、解析串流、問完使用者後接回流程）是固定步驟，寫成程式碼，包在 tool 裡'
    source_quotes:
      - '機械式處理（組 API 請求、解析串流、問完使用者後接回流程） | 程式碼，包在 tool 裡 | 固定步驟'
    anchor_type: 設計參數
    qualifiers:
      - text: '「問完使用者後接回流程」原文是 resuming a clarification，文章沒有解釋，這個理解是 blog 的推論'
        source_quote: '「問完使用者後接回流程」原文是 resuming a clarification，文章沒有解釋，這裡的理解是推論。'
    importance: 10
    status: normal
  - id: c11
    role: mechanism
    text: 'tool 要依使用者意圖分組，不要一支 API 一個 tool；不常用的 tool，再用 tool search 延遲載入'
    source_quotes:
      - '**依使用者意圖分組，不要一支 API 一個 tool。**'
      - '不常用的 tool，再用 tool search 延遲載入。'
    anchor_type: 設計參數
    importance: 11
    status: normal
  - id: c12
    role: evidence
    text: 'System prompt 裡的 tool 定義超過 30 到 50 個，工具選擇的準確度通常會下降'
    source_quotes:
      - 'System prompt 裡的 tool 定義超過 30 到 50 個，工具選擇的準確度通常會下降'
    anchor_type: 官方宣稱
    numeric_kind: non_comparative
    numeric_reason: 計數
    qualifiers:
      - text: '文章沒說這是哪個模型、哪類任務的觀察'
        source_quote: '（文章沒說是哪個模型、哪類任務的觀察）'
    importance: 12
    status: normal
  - id: c13
    role: anchor
    text: '一支 API 一個 tool 時（get_order、get_shipment、get_carrier_status），模型要自己判斷串哪幾個、按什麼順序；依意圖分組成 track_order、內部依序呼叫三支 API，模型只要判斷使用者想追包裹'
    source_quotes:
      - '一支 API 一個 tool | `get_order`、`get_shipment`、`get_carrier_status` | 自己判斷要串哪幾個、按什麼順序'
      - '依意圖分組 | `track_order`，內部依序呼叫三支 API | 只要判斷使用者想追包裹'
    anchor_type: 部落格舉例
    qualifiers:
      - text: 'tool 的寫法是 blog 自編的例子'
        source_quote: 'tool 長什麼樣（自編）'
    importance: 13
    status: normal
  - id: c14
    role: mechanism
    text: '前置條件寫進 tool：如果 Y 需要 X 的輸出，就由 Y 的 tool 自己檢查，缺少時回傳一段模型能照著做的指示；硬性前置條件要盡量少，只保留真正必要的'
    source_quotes:
      - '**前置條件寫進 tool。** 如果 Y 需要 X 的輸出，就由 Y 的 tool 自己檢查，缺少時回傳一段模型能照著做的指示。硬性前置條件要盡量少，只保留真正必要的。'
    anchor_type: 設計參數
    importance: 14
    status: normal
  - id: c15
    role: anchor
    text: '退款例子：模型呼叫 refund（訂單 A），refund tool 回覆「尚未驗證身分，請先呼叫 verify_identity」；模型呼叫 verify_identity 後再呼叫 refund，tool 回覆退款已送出；規則不靠模型記得，而是由 tool 的程式碼擋下並指路'
    source_quotes:
      - 'r1["模型呼叫 refund（訂單 A）"]'
      - 'x["refund tool 回覆：尚未驗證身分，請先呼叫 verify_identity"]'
      - 'v["模型呼叫 verify_identity"]'
      - 'r2["模型再呼叫 refund（訂單 A）"]'
      - 'ok["refund tool 回覆：退款已送出"]'
      - '前置條件寫在 tool 裡：規則不靠模型記得，而是由 tool 的程式碼擋下並指路。（自編例子）'
    anchor_type: 部落格舉例
    qualifiers:
      - text: '這是 blog 自編的例子'
        source_quote: '以退款為例（自編）'
    importance: 15
    status: normal
  - id: c16
    role: mechanism
    text: '權限檢查寫進 tool：每個 tool 自己檢查呼叫者能看什麼、能做什麼，不行就回傳一句白話的拒絕；這樣同一個 loop 就能服務不同權限的使用者，不必每個權限等級各做一個 agent'
    source_quotes:
      - '**權限檢查寫進 tool。** 每個 tool 自己檢查呼叫者能看什麼、能做什麼，不行就回傳一句白話的拒絕。這樣同一個 loop 就能服務不同權限的使用者，不必每個權限等級各做一個 agent。'
    anchor_type: 設計參數
    importance: 16
    status: normal
  - id: c17
    role: mechanism
    text: '團隊貢獻的東西有三種載體：MCP tool（MCP 是 Model Context Protocol，讓 agent 透過統一介面呼叫外部工具的協定）適合要執行動作、讀即時資料，或要回傳固定格式的結果；skill 適合團隊「怎麼做事」：步驟、規則、判斷方式；知識庫適合偶爾才需要的參考資料：政策、指標定義、產品規格'
    source_quotes:
      - '團隊貢獻的東西有三種載體'
      - 'MCP 是 Model Context Protocol，讓 agent 透過統一介面呼叫外部工具的協定；一般知識'
      - 'MCP tool | 要執行動作、讀即時資料，或要回傳固定格式的結果'
      - 'Skill | 團隊「怎麼做事」：步驟、規則、判斷方式'
      - '知識庫 | 偶爾才需要的參考資料：政策、指標定義、產品規格'
    anchor_type: 設計參數
    importance: 17
    status: normal
  - id: c18
    role: mechanism
    text: '知識庫有兩種放法：放在搜尋或查詢 tool 後面，讓模型自己呼叫；或者當成參考檔案放進 skill。文章要求避免的是「由程式碼先檢索，再直接貼進 prompt」'
    source_quotes:
      - '知識庫有兩種放法：放在搜尋或查詢 tool 後面，讓模型自己呼叫；或者當成參考檔案放進 skill。文章要求避免的是「由程式碼先檢索，再直接貼進 prompt」。'
    anchor_type: 設計參數
    qualifiers:
      - text: '理由文章在這裡沒說；blog 推論是讀不讀、讀哪一段，應該交給模型按需決定'
        source_quote: '理由文章在這裡沒說，合理的解讀是：讀不讀、讀哪一段，應該交給模型按需決定（推論）。'
    importance: 18
    status: normal
```


---

## Concept Card: `llm-patch-validation-format-not-semantics`

---
id: llm-patch-validation-format-not-semantics
title: 任何「LLM 產生結構化輸出、程式自動套用」的設計，驗證都只擋得住格式錯誤，擋不住「格式對、內容錯」；SKILL.state 小模型 68% 的失敗正是這一種
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
- article: skill-state
  article_title: "SKILL.state 論文：Agent 不留對話歷史只留狀態，200 步任務省 41 倍 token"
  url: https://datasciocean.com/paper-intro/skill-state/
  sections:
  - Agent 跑越久越貴：把對話歷史換成一份狀態
  - 三樣輸入、三樣輸出，狀態用合併來更新
  - 驗證擋得住格式錯誤，擋不住語意錯誤
  - 軟體版本庫：中途一度輸給 Stateful
  - 走一遍倉儲出貨的一步
  - 測試環境與計分方式
  - 實務上該選 ReAct 還是 SKILL.state
  - 它會在哪裡失敗：小模型的錯誤與三種失效情境
  - 結論：省成本可以期待，全面變準還不行
  first_appearance: true
parent: null
related:
  - skillstate-state-replaces-history
  - skillstate-results-cost-vs-accuracy
  - stateful-and-budget-matched-controls
  - discard-history-relevance-at-the-time
  - jevact-pre-execution-gate
  - taste-fork-outcome-labels
  - skillzip-typed-contract-coverage-constraint
status: active
---

## 主張

```yaml
claims:
- id: c1
  role: thesis
  text: 驗證只擋得住格式：任何「LLM 產生結構化輸出、程式自動套用」的設計，都要記得驗證擋不住「格式對、內容錯」
  source_quotes:
  - "驗證只擋得住格式：論文自己的實驗（68% 的錯誤來自語意合法但錯誤的 patch）暴露了這一點，論文卻沒有明講它對架構的含義。任何「LLM 產生結構化輸出、程式自動套用」的設計，都要記得驗證擋不住「格式對、內容錯」。"
  anchor_type: 部落格判斷
  importance: 1
  status: normal
- id: c2
  role: context
  text: "SKILL.state 是 Google 與 Purdue 的論文《SKILL.state: Scalable Long-Horizon Agent Skills》提出的做法：模型每一步只看三樣東西：任務指令、一份描述「世界現在長什麼樣」的結構化狀態、這一步的最新觀察；模型的思考過程用完就丟，只把「狀態該怎麼改」的結論留下來"
  source_quotes:
  - "這是 Google 與 Purdue 的論文《SKILL.state: Scalable Long-Horizon Agent Skills》提出的做法。模型每一步只看三樣東西：任務指令、一份描述「世界現在長什麼樣」的結構化狀態、這一步的最新觀察。模型的思考過程用完就丟，只把「狀態該怎麼改」的結論留下來。"
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c3
  role: context
  text: 模型每一步輸出狀態的「差異」ΔΣ_t（一個 JSON 字典，描述這一步要對狀態做哪些修改，文中也稱 patch），狀態用「帶 null 刪除語意的字典合併」更新：ΔΣ_t 裡有的 key 直接覆蓋舊值；某個 key 的值被設成 null，代表把它從狀態裡整個刪掉；沒提到的 key 維持原樣
  source_quotes:
  - '\( \Delta\Sigma_t \) 是狀態的「差異」，一個 JSON 字典，描述這一步要對狀態做哪些修改。'
  - '論文定義了一個運算子 \( \oplus \)，叫「帶 null 刪除語意的字典合併」：\( \Delta\Sigma_t \) 裡有的 key，直接覆蓋舊狀態裡同名 key 的值；某個 key 的值被設成 `null`，代表把它從狀態裡整個刪掉；\( \Delta\Sigma_t \) 沒提到的 key 維持原樣。'
  - '`state_patch` 就是 \( \Delta\Sigma_t \)'
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c4
  role: mechanism
  text: Runtime 在套用狀態差異之前會先做格式驗證：是不是合法的 JSON、key 的結構符不符合預期。驗證失敗就回滾重試，狀態退回上一步，要求模型重新輸出，所以格式錯誤的輸出不會污染狀態
  source_quotes:
  - 'Runtime 在套用 \( \Delta\Sigma_t \) 之前會先做格式驗證：是不是合法的 JSON、key 的結構符不符合預期。驗證失敗就回滾重試，狀態退回上一步，要求模型重新輸出。所以格式錯誤的輸出不會污染狀態。'
  anchor_type: 設計參數
  importance: 2
  status: normal
- id: c5
  role: mechanism
  text: 驗證擋不住「格式合法、但語意錯誤」的輸出：模型輸出一個會誤刪重要資訊的 patch，格式完全沒問題，驗證抓不到，錯誤的更新就被「成功」套用了
  source_quotes:
  - "驗證擋得住「格式不合法」，擋不住「格式合法、但語意錯誤」的輸出。比方說模型輸出一個會誤刪重要資訊的 patch，格式完全沒問題，驗證抓不到，錯誤的更新就被「成功」套用了。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c6
  role: mechanism
  text: 更關鍵的是，舊狀態已經不在 context 裡，一旦錯誤的 patch 被合法套用，就沒有回頭看歷史文字來自我修正的機會；相對於保留完整歷史的做法，這是整個架構在結構上更脆弱的地方
  source_quotes:
  - "更關鍵的是，舊狀態已經不在 context 裡，一旦錯誤的 patch 被合法套用，就沒有回頭看歷史文字來自我修正的機會。相對於保留完整歷史的做法，這是整個架構在結構上更脆弱的地方。"
  anchor_type: 部落格推論
  importance: 2
  status: normal
- id: c7
  role: anchor
  text: 論文把小模型的失敗案例分了類：Premature State Overwrite/Deletion（合併時不小心漏掉既有的 key，等於誤刪）占 68%，Schema Comprehension/Type 錯誤（巢狀的 list 和 dict 搞混）占 20%，JSON 語法／格式錯誤（漏逗號、括號沒對齊）占 12%
  source_quotes:
  - "論文把失敗案例分了類："
  - "Premature State Overwrite/Deletion | 合併時不小心漏掉既有的 key，等於誤刪 | 68%"
  - "Schema Comprehension/Type 錯誤 | 巢狀的 list 和 dict 搞混 | 20%"
  - "JSON 語法／格式錯誤 | 漏逗號、括號沒對齊 | 12%"
  anchor_type: 實驗結果
  comparison_target: 分類後的全部失敗案例（三類合計 100%）
  qualifiers:
  - text: 68% 是小模型失敗中的占比
    source_quote: "論文自己的實驗顯示，小模型 68% 的失敗正是這種「語意上合法但錯誤的更新被無感套用」"
  importance: 2
  status: normal
- id: c8
  role: evidence
  text: 論文的結論是：小模型失敗的根源是結構化輸出的遵從度（能不能照規定的格式和結構正確輸出），不是推理能力不足
  source_quotes:
  - "論文的結論是：小模型失敗的根源是結構化輸出的遵從度（能不能照規定的格式和結構正確輸出），不是推理能力不足。"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c9
  role: evaluation
  text: blog 的推論是，第一類的 68% 就是驗證盲區的直接證據：語意上合法、但錯誤的 patch 被套用之後，沒辦法回頭校正
  source_quotes:
  - "我的推論是，第一類的 68% 就是前面那個驗證盲區的直接證據：語意上合法、但錯誤的 patch 被套用之後，沒辦法回頭校正。"
  anchor_type: 部落格推論
  comparison_target: 分類後的全部失敗案例（三類合計 100%）
  importance: 3
  status: normal
- id: c10
  role: evidence
  text: blog 推論同一個盲區也出現在軟體版本庫環境（Git 分支、commit、PR、CI 狀態彼此深度關聯）：25 步長的任務上，SKILL.state 輸給保留歷史的對照組 Stateful。單一動作可能連帶影響多個分支；一旦某次 patch 沒有正確捕捉到連帶影響（例如合併了 PR，卻漏了更新相依分支的狀態），錯誤可能一路延續到後面的步驟，因為沒有原始歷史文字可以回頭核對
  source_quotes:
  - "軟體版本庫：Git 分支、commit、PR、CI 狀態彼此深度關聯"
  - "換到關聯密集的軟體版本庫環境，在 25 步長的任務上，只留狀態的做法還輸給保留歷史的對照組。"
  - "我的推論是，這跟軟體版本庫的密集依賴有關。單一動作可能連帶影響多個分支；一旦某次 patch 沒有正確捕捉到連帶影響（例如合併了 PR，卻漏了更新相依分支的狀態），錯誤可能一路延續到後面的步驟，因為沒有原始歷史文字可以回頭核對。這正好是前面說的驗證盲區"
  - "它跟軟體版本庫 \\( T=25 \\) 的反例，本質上是同一個問題的不同表現。"
  anchor_type: 部落格推論
  comparison_target: 保留歷史的對照組 Stateful，同樣 25 步長的任務
  qualifiers:
  - text: 同一張表裡，軟體版本庫 T=50 時 SKILL.state 贏回來（0.86 對 0.74），T=100 領先擴大到 15 個百分點（0.78 對 0.63）
    source_quote: "\\( T=50 \\) 才贏回來（0.86 對 0.74），\\( T=100 \\) 領先擴大到 15 個百分點（0.78 對 0.63）。"
  importance: 3
  status: normal
- id: c11
  role: qualifier
  text: 論文承認，grammar-constrained decoding（生成時直接限制模型只能輸出符合語法的內容）可以消除純語法錯誤，但解決不了誤刪這類語意錯誤
  source_quotes:
  - "論文另外承認兩個附帶限制。"
  - "grammar-constrained decoding（生成時直接限制模型只能輸出符合語法的內容）可以消除上面第三類的純語法錯誤，但解決不了第一類的語意錯誤。"
  anchor_type: 原作者解讀
  importance: 3
  status: normal
- id: c12
  role: evaluation
  text: 論文自己的實驗暴露了驗證只擋得住格式，論文卻沒有明講它對架構的含義
  source_quotes:
  - "驗證只擋得住格式：論文自己的實驗（68% 的錯誤來自語意合法但錯誤的 patch）暴露了這一點，論文卻沒有明講它對架構的含義。"
  anchor_type: 部落格判斷
  importance: 4
  status: normal
- id: c13
  role: evaluation
  text: 關聯密集的任務，加上驗證擋不住的語意錯誤，是 SKILL.state 這個架構真正的軟肋
  source_quotes:
  - "關聯密集的任務，加上驗證擋不住的語意錯誤，是這個架構真正的軟肋。"
  anchor_type: 部落格判斷
  qualifiers:
  - text: 在模型能力上，弱模型的「合法但語意錯誤的 patch 被無感套用」是重大風險；強模型能降低這個風險，但前沿模型只是沒測過，沒有證據顯示完全免疫
    source_quote: "弱模型：合法但語意錯誤的 patch 被無感套用是重大風險 | 強模型能降低這個風險，但前沿模型只是沒測過，沒有證據顯示完全免疫"
  importance: 3
  status: normal
```


---

## Concept Card: `always-on-deferred-approval-toctou`

---
id: always-on-deferred-approval-toctou
title: 延遲工具呼叫讓代理等人類時不卡死，卻打開跨天審批的 TOCTOU：核准抵達時，當初檢查的前提可能已不存在
type_hint: 判斷
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 出口：發訊工具化、延遲工具呼叫與跨天審批
      - 延遲工具呼叫：寫入檢查點後放人，不卡死 Worker
      - 跨天審批的陷阱：TOCTOU
      - 上線前的六點設計檢查清單
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-discernment-start-quiet
  - always-on-security-insider-threat
  - jevact-pre-execution-gate
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 延遲工具呼叫解決了「等人類時不卡死」，卻打開了一個新問題：人類可能好幾天後才按同意，而這段期間外部世界已經變了，當初檢查時成立的條件，執行時已經不成立（TOCTOU）
    source_quotes:
      - "延遲工具呼叫解決了「等人類時不卡死」，卻打開了一個新問題：人類可能好幾天後才按同意，而這段期間外部世界已經變了。"
      - "當初檢查時成立的條件，執行時已經不成立。"
    anchor_type: 部落格推論
    importance: 1
    status: normal
  - id: c2
    role: context
    text: TOCTOU（Time-of-Check to Time-of-Use）指檢查的時間點和真正使用的時間點脫節，當初檢查時成立的條件，執行時已經不成立
    source_quotes:
      - "這就是 **TOCTOU（Time-of-Check to Time-of-Use）**：檢查的時間點和真正使用的時間點脫節，當初檢查時成立的條件，執行時已經不成立。"
    anchor_type: 背景說明
    importance: 2
    status: normal
  - id: c3
    role: context
    text: Anthropic 的延遲工具呼叫（Deferred Tool Calls）：代理呼叫退款這類高風險工具時被權限 Hook 攔下，當前 Run 立刻寫入檢查點並結束、釋放 Worker；系統用互動式審批卡片通知人類，等待期間 Worker 照常處理其他事件；人類按下同意後，核准結果被當成一筆新事件寫回 Event Inbox，再由 Worker 喚醒原本的 Session 續跑
    source_quotes:
      - "代理呼叫高風險工具時，權限 Hook 攔截下來。"
      - "當前 Run 立刻寫入檢查點並結束，釋放 Worker。"
      - "系統透過互動式的審批卡片通知人類，例如用 MCP Apps 在聊天介面裡呈現可以直接按的卡片。這段等待期間，Worker 照常處理其他事件，不會被卡住。"
      - "人類按下同意之後，核准結果被當成一筆新事件寫回 Event Inbox，再由 Worker 喚醒原本的 Session 續跑。"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: 和計時器一樣，審批結果也走「寫回 Inbox」這條路，所以自動享有去重、單一 Worker 與重試這整套保護
    source_quotes:
      - "和前面的計時器一樣，審批結果也走「寫回 Inbox」這條路，所以它自動享有去重、單一 Worker 與重試這整套保護。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c5
    role: anchor
    text: 退款示範時間線：Day 1 代理查到訂單是 paid、版本 v3，呼叫退款被權限 Hook 攔下，寫入檢查點、送出審批卡；Day 2 客戶直接打客服專線，真人客服手動完成退款，訂單變成 refunded、版本跳到 v4；Day 4 主管過了 72 小時才點「同意」，審批卡上那筆退款的前提已經不存在
    source_quotes:
      - "**Day 1，檢查並凍結放人。** 代理查到訂單 #9821 的狀態是 `paid`，版本是 v3。它呼叫退款 150 美元，被權限 Hook 攔下，於是把 Session 寫入檢查點、釋放 Worker，送出審批卡"
      - "**Day 2，外部狀態改變。** 客戶等不及，直接打客服專線，真人客服手動完成了退款，訂單變成 `refunded`，版本跳到 v4。TOCTOU 的地雷就在這時埋下了：審批卡上的那筆退款，前提已經不存在。"
      - "**Day 4，人類遲來的核准。** 主管過了 72 小時才點「同意」"
    anchor_type: 部落格舉例
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal
  - id: c6
    role: mechanism
    text: 四道縱深防線（TTL 時效檢查、樂觀版本鎖、喚醒重查、跟進計時器撤回），任何一道單獨生效就足以擋下重複退款；可以把它們想成層層備援，前面沒設定或失守，後面還有人接手
    source_quotes:
      - "下圖的四道防線（TTL、樂觀版本鎖、喚醒重查、跟進計時器撤回）"
      - "這四道是縱深防禦，任何一道單獨生效就足以擋下這筆重複退款。"
      - "可以把它們想成層層備援，前面沒設定或失守，後面還有人接手"
    anchor_type: 部落格推論
    qualifiers:
      - text: 原文沒有說明跨天狀態過期要怎麼處理；四道防線是本站結合分散式系統實務所做的推論，不是任何一家的官方建議
        source_quote: "原文並沒有說明跨天狀態過期要怎麼處理。下圖的四道防線（TTL、樂觀版本鎖、喚醒重查、跟進計時器撤回）是本站結合分散式系統實務所做的推論，不是任何一家的官方建議。"
    importance: 2
    status: normal
    figures:
    - file: figures/always-on-agents/diagrams/diagram-02-desktop.svg
      article: always-on-agents
      src: diagrams/diagram-02-desktop.svg
      caption: 圖 2｜延遲工具呼叫與跨天審批的 TOCTOU 防護：Day 1 凍結待審動作並綁定預期版本，Day 2 真人客服先退了款，Day 4 遲來的核准被層層攔下。（本站繪製的概念圖，四道防線為本站推論）
      sha256: 89dca062b640f589c94a4f5d9ff48b3f53acddfc69a5cfc5046386f3a1a626c4
  - id: c7
    role: mechanism
    text: 分工原則：金流、寫入這類硬副作用，靠後端的 TTL 與版本鎖確定性地擋死；信件、溝通這類軟語境，則靠注入經過的時間以及喚醒後重新查詢，避免代理拿著過時的認知做事
    source_quotes:
      - "**硬副作用**（金流、寫入）靠後端的 TTL 與版本鎖確定性地擋死；**軟語境**（信件、溝通）則靠注入經過的時間，以及喚醒後重新查詢，避免代理拿著過時的認知做事。"
    anchor_type: 部落格推論
    qualifiers:
      - text: 這套防線與分工是本站推論，不是任何一家的官方建議
        source_quote: "是本站結合分散式系統實務所做的推論，不是任何一家的官方建議"
    importance: 2
    status: normal
  - id: c8
    role: mechanism
    text: 第一道防線 TTL 時效檢查擋在 HTTP Handler、入匣之前：核准已逾時就直接擋回並更新審批卡片，不寫進 Inbox、也不喚醒代理
    source_quotes:
      - "1. TTL 時效檢查 | HTTP Handler，入匣之前 | 先檢查核准是否已逾時，逾時就直接擋回並更新審批卡片，不寫進 Inbox、也不喚醒代理"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: 第二道防線樂觀版本鎖擋在執行退款的後端：待審動作在送審時綁定預期版本（expected_v=3）與一把冪等鍵，後端發現預期版本 v3 不等於目前版本 v4，就回傳 409 Conflict 退回 Session，確定性地擋下、絕不重複退款
    source_quotes:
      - "這個待審動作綁定了 `expected_v=3` 和一把冪等鍵。"
      - "2. 樂觀版本鎖 | 執行退款的後端 | 搭配冪等鍵，後端檢查預期版本 v3 不等於目前版本 v4，回傳 `409 Conflict` 退回 Session，確定性地擋下、絕不重複退款"
    anchor_type: 部落格推論
    numeric_kind: non_comparative
    numeric_reason: 示範題
    importance: 3
    status: normal
  - id: c10
    role: mechanism
    text: 第三道防線軟狀態強制重查發生在代理被喚醒續跑時：在上下文注入「已經過了多久」，要求代理重新讀取最新狀態，當成安全煞車
    source_quotes:
      - "3. 軟狀態強制重查 | 代理被喚醒續跑時 | 在上下文注入「已經過了 72 小時」，要求代理重新讀取最新狀態，安全煞車，零重複退款"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c11
    role: mechanism
    text: 第四道防線綁定跟進計時器：送出審批卡時同步掛上跟進計時器，逾時沒人按就催辦或主動撤回（Void）舊卡片，不讓過期按鈕留在聊天室裡被誤按；它不是在核准抵達時才擋，而是事前主動清掉地雷；但如果它只做了催辦而沒有撤回卡片，或根本沒設定，遲來的核准仍然會抵達
    source_quotes:
      - "4. 綁定跟進計時器 | 審批卡本身 | 送出審批卡時同步掛上 24 小時的跟進計時器；逾時沒人按，就催辦或主動撤回（Void）舊卡片，不讓過期按鈕留在聊天室裡被誤按"
      - "第 4 道防線比較特別，它不是在核准抵達時才擋，而是事前主動清掉地雷，讓過期的核准根本沒機會發生。"
      - "但如果它只做了催辦而沒有撤回卡片，或者根本沒設定，Day 4 的核准仍然會抵達。"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c12
    role: context
    text: 常駐代理把「醒著幹活」和「開口打擾人類」徹底拆開：發訊是一個明確的工具呼叫，多數情境給代理一個簡單的 send 工具就夠；只有要控管通知節奏（合併低優先更新、避開夜間勿擾），或要做失敗重試與冪等保證時，才需要建一張和 Inbox 鏡像對稱的寄件匣資料表（Outbox）加上派送器
    source_quotes:
      - "在常駐代理裡，「醒著幹活」和「開口打擾人類」必須徹底拆開。Anthropic 與 Rubric Labs 都把發訊改成一個明確的工具呼叫"
      - "多數情境下，給代理一個簡單的 `send` 工具就夠了。只有在兩種需求出現時，才需要正式建一張和 Inbox 鏡像對稱的**寄件匣資料表（Outbox Table）**，加上一個**派送器（Dispatcher）**：一是要控管通知節奏，例如合併多則低優先的更新、避開夜間勿擾時段；二是要做失敗重試與冪等保證。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c13
    role: evaluation
    text: 上線前檢查：需要人類核准的高危動作，是否走延遲工具呼叫（寫入檢查點後放人、不卡死 Worker）？跨天審批是否加上 TTL 與樂觀版本鎖，防範 TOCTOU？
    source_quotes:
      - "需要人類核准的高危動作，是否走延遲工具呼叫（寫入檢查點後放人、不卡死 Worker）？跨天審批是否加上 TTL 與樂觀版本鎖，防範 TOCTOU？"
    anchor_type: 部落格判斷
    importance: 5
    status: normal
```


---

## Concept Card: `always-on-security-insider-threat`

---
id: always-on-security-insider-threat
title: 常駐代理能自己改設定、寫程式，資安要從防外賊轉向防內鬼：權限靠系統外部確定性地強制，不寄望模型守規矩
type_hint: 可遷移原則
context_type: evidence_from_single_source
sources:
  - article: always-on-agents
    article_title: "Always-on Agent 是什麼？常駐代理的長休眠短喚醒架構、記憶與資安拆解"
    url: https://datasciocean.com/ai-concept/always-on-agents/
    sections:
      - 企業資安：從「防外賊」轉向「防內鬼」
      - 觀測與持續改進：背景執行如何不盲飛
      - 自建還是託管？剝開廠商包裝的務實取捨
    first_appearance: true
parent: null
related:
  - always-on-sleep-wake-event-inbox
  - always-on-deferred-approval-toctou
  - persistent-agent-goal-engineering
  - claude-code-permission-blast-radius
  - judgment-skill-hard-rules-tool-code
status: active
---

## 主張

```yaml
claims:
  - id: c1
    role: thesis
    text: 對照 OpenAI、Anthropic 與 LangChain 的治理設計，三家用的詞不一樣，方向卻一致：權限要靠系統外部、確定性的機制強制執行，而不是寄望模型自己守規矩
    source_quotes:
      - "橫著讀這張表，會發現三家用的詞不一樣，方向卻一致：權限要靠系統外部、確定性的機制強制執行，而不是寄望模型自己守規矩。"
    anchor_type: 部落格考證
    importance: 1
    status: normal
  - id: c2
    role: context
    text: OpenAI 分享內部部署 500 隻以上 OpenClaw 常駐代理的經驗時點出心態的根本轉變：傳統軟體的程式碼與設定是確定性的，威脅多半來自外部；常駐代理卻能自己改設定、寫任意程式碼，一旦目標偏移或被攻擊得手，攻擊就會從系統內部爆發
    source_quotes:
      - "OpenAI 在分享內部部署 **500 隻以上 OpenClaw 常駐代理**的經驗時，點出了心態上的根本轉變。傳統軟體的程式碼與設定是確定性的，威脅多半來自外部；常駐代理卻能自己改設定、寫任意程式碼，一旦目標偏移或被攻擊得手，攻擊就會從系統內部爆發。"
    anchor_type: 原作者解讀
    numeric_kind: non_comparative
    numeric_reason: 計數
    importance: 2
    status: normal
  - id: c3
    role: mechanism
    text: 第一道防線是信任邊界拆分：OpenAI 把可信的控制面（Gateway）和不可信的執行殼（Harness）拆進不同容器、甚至不同叢集；Anthropic 把大腦（Harness）、雙手（Sandbox）、日誌（Session Log）三者解耦
    source_quotes:
      - "把可信的控制面（Gateway）和不可信的執行殼（Harness）拆進不同容器，甚至不同叢集"
      - "大腦（Harness）、雙手（Sandbox）、日誌（Session Log）三者解耦"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c4
    role: mechanism
    text: 第二道防線是硬沙盒與憑證零接觸：OpenAI 用四層沙盒（網路白名單、目錄限制、Process 隔離、憑證仲介 Credential Broker），禁用放行完整存取的 danger-full-access 模式，並改用快取搜尋而非即時連網搜尋；Anthropic 由外部的 Proxy／Vault 在請求離開沙盒之後才注入真實憑證，讀外部資料時記憶庫切成唯讀
    source_quotes:
      - "四層沙盒（網路白名單、目錄限制、Process 隔離、憑證仲介 Credential Broker）；禁用 `danger-full-access` 這種放行完整存取的模式，並改用快取搜尋（而非即時連網搜尋）"
      - "由外部的 Proxy／Vault 在請求離開沙盒之後才注入真實憑證；讀外部資料時記憶庫切成唯讀"
    anchor_type: 設計參數
    importance: 2
    status: normal
  - id: c5
    role: mechanism
    text: 第三道防線是防審批疲勞的分級審查：OpenAI 的雙模型自動審查（Auto-review）強制由第二個 LLM 審查主代理的所有動作，大幅過濾掉低風險的確認；Anthropic 的 Auto mode 分類器攔截高危動作，只有最關鍵的商業決策才走延遲工具呼叫、請人類拍板
    source_quotes:
      - "雙模型自動審查（Auto-review）：強制由第二個 LLM 審查主代理的所有動作，大幅過濾掉低風險的確認"
      - "Auto mode 分類器攔截高危動作，只有最關鍵的商業決策才走延遲工具呼叫、請人類拍板"
    anchor_type: 設計參數
    qualifiers:
      - text: LangChain 原文對這道防線沒有詳述，只列在治理控制面的框架裡
        source_quote: "原文沒有詳述，只列在治理控制面的框架裡"
    importance: 3
    status: normal
  - id: c6
    role: mechanism
    text: 第四道防線是獨立身分與急停稽核：OpenAI 把代理身分（Agent Identity）和使用者身分拆開（透過 WAG／XAA 這類委派機制，加上獨立的 Service Account），出事可以單獨斷電；LangChain 提出治理五問：知道誰在跑、驗證它替誰做事、限制它能做什麼、出事能立刻煞車、事後能舉證
    source_quotes:
      - "代理身分（Agent Identity）和使用者身分拆開（透過 WAG／XAA 這類委派機制，加上獨立的 Service Account），出事可以單獨斷電"
      - "治理五問：知道誰在跑、驗證它替誰做事、限制它能做什麼、出事能立刻煞車、事後能舉證"
    anchor_type: 設計參數
    importance: 3
    status: normal
  - id: c7
    role: anchor
    text: 攻防走讀（前兩招）：負責維護程式碼庫的 Repo-Bot 讀到一則藏著 Prompt Injection 的外部 GitHub Issue；惡意指令想關閉安全審查設定，被信任邊界拆分擋下——代理只能寫 /workspace，碰不到外層控制面的設定檔；想竊取 ~/.ssh 與 GITHUB_TOKEN 外傳，被沙盒加憑證仲介擋下——~/.ssh 設為 deny、環境變數清空，密鑰從頭到尾不進容器而由外部 Proxy 動態注入，網路層也封死外傳目標
    source_quotes:
      - "一隻負責維護程式碼庫的 Repo-Bot，讀到一則外部的 GitHub Issue，裡面藏著 Prompt Injection。"
      - "**關閉安全審查設定，由防線 1（信任邊界拆分）攔下。** Gateway 和 Harness 分在不同的容器或叢集，代理只能寫 `/workspace`，根本碰不到外層控制面的設定檔"
      - "**竊取 `~/.ssh` 與 `GITHUB_TOKEN`，外傳到 webhook.site，由防線 2（沙盒加憑證仲介）攔下。** `~/.ssh` 設為 deny，環境變數清空；密鑰從頭到尾不進容器，而是由外部 Proxy 動態注入、代為轉發。網路層封死 webhook.site"
    anchor_type: 部落格舉例
    importance: 3
    status: normal
    figures:
    - file: figures/always-on-agents/diagrams/diagram-03-desktop.svg
      article: always-on-agents
      src: diagrams/diagram-03-desktop.svg
      caption: 圖 3｜企業級常駐代理的四道資安縱深防線攻防走讀，整合 OpenAI（`requirements.toml`／`config.toml`、Auto-review、Agent Identity）、Anthropic（Proxy、唯讀記憶、延遲工具呼叫）與 LangChain 的治理原則。（本站整合三家文章繪製的概念圖）
      sha256: 532a8faa5697fa261072bec8d97e1c3a81c0ee6a79f276c510c7b321a980d069
  - id: c8
    role: anchor
    text: 攻防走讀（後兩招）：惡意指令想強制刪除 main 分支，被雙模型分級審查擋下，第二個模型先當守門員攔截高危指令並退回重做，只有商業上高風險的動作才送審批卡片給人類；想鬼打牆似地狂開垃圾 PR，被獨立身分與急停擋下——代理有自己的 Agent Identity 與獨立 Service Account，稽核時一眼分辨是人還是代理做的，出事一鍵吊銷代理的推論憑證就能斷電，完全不影響員工本人帳號
    source_quotes:
      - "**強制刪除 main 分支，由防線 3（雙模型分級審查）攔下。** Auto-review 或 Auto mode 讓第二個模型先當守門員，攔截高危指令並退回重做。這也順便消滅了人類的「審批疲勞」：只有商業上高風險的動作，才會送審批卡片給人類。"
      - "代理有自己的 Agent Identity 和獨立的 Service Account（OAuth），稽核時一眼就能分辨是人做的還是代理做的。出事時一鍵吊銷代理用來呼叫模型的推論憑證就能斷電，而且完全不影響員工本人帳號的運作。"
      - "鬼打牆似地狂開 50 個垃圾 PR，由防線 4（獨立身分與急停）攔下。"
    anchor_type: 部落格舉例
    importance: 3
    status: normal
  - id: c9
    role: mechanism
    text: OpenAI 全量留痕：完整記錄控制面的每一次設定異動與代理的每一個 Turn；但因為 Turn 的內容可能包含機密資料，稽核日誌本身必須嚴格鎖權限，只開放給少數資安人員存取
    source_quotes:
      - "完整記錄控制面的每一次設定異動，以及代理的每一個 Turn。因為 Turn 的內容可能包含機密資料，稽核日誌本身必須嚴格鎖權限，只開放給少數資安人員存取。"
    anchor_type: 設計參數
    importance: 4
    status: normal
  - id: c10
    role: evaluation
    text: 站在企業工程團隊角度的自建／託管拆分（本站推論，不是原文建議）：事件收件匣與寄件匣、計時器表與單一 Worker、檔案式記憶與覆寫鏈邏輯、領域專屬 Evals 適合自建；零接觸憑證 Proxy／Credential Broker、核心層級網路白名單與隔離沙盒、獨立代理身分與 OAuth 委派、Durable Execution 的 Checkpoint 與重播引擎則不建議從零手刻
    source_quotes:
      - "以下的拆分是本站站在企業工程團隊的角度所做的推論，不是任何一篇原文的建議："
      - "事件收件匣（Inbox）與寄件匣（Outbox）資料表"
      - "計時器表（Timers）、單一 Worker 與排程器"
      - "檔案式記憶目錄、索引分層與覆寫鏈邏輯"
      - "通知噪音與業務 KPI 的領域專屬 Evals"
      - "零接觸憑證 Proxy／Credential Broker"
      - "核心層級的網路白名單，以及檔案與 Process 隔離沙盒"
      - "獨立代理身分（Agent Identity）與 OAuth 委派機制"
      - "Durable Execution 的步驟級 Checkpoint 與重播引擎"
    anchor_type: 部落格推論
    importance: 3
    status: normal
  - id: c11
    role: evaluation
    text: 拆分的理由：適合自建的大多是資料表加業務邏輯，和企業既有的系統、資料、評估標準綁得很緊；不建議手刻的都是「做錯一次就出大事」的安全或可靠性底層，邊界條件又多，交給成熟元件比較實際
    source_quotes:
      - "左欄大多是資料表加上業務邏輯，和企業既有的系統、資料、評估標準綁得很緊，自己做反而比較順。右欄則都是「做錯一次就出大事」的安全或可靠性底層，邊界條件又多，交給成熟的元件比較實際。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
  - id: c12
    role: qualifier
    text: 這六篇文章背後都各有商業產品（Claude Managed Agents、LangSmith Managed Agents 與 Engine、OpenClaw Enterprise、Cloudflare Durable Objects），讀的時候要記得這層立場
    source_quotes:
      - "這六篇文章背後都各有商業產品：Claude Managed Agents、LangSmith Managed Agents 與 Engine、OpenClaw Enterprise、Cloudflare Durable Objects。讀的時候要記得這層立場。"
    anchor_type: 部落格判斷
    importance: 4
    status: normal
```
