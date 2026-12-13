# 獨立代理公開搜尋後的推薦與引用評估

13 個獨立回答都選了其他產品。**指定目標的推薦與引用各為 0/13，可判定前三名、前五名的回答各為 0/9。** 六題設計技能中，Impeccable 出現 5 次，Anthropic frontend-design 與 Vercel web-design-guidelines 各 4 次。七題實際工作都選出具名工具，其中印製學習單的一個預設值會影響交付，桌球跨局撤回則缺直接證據。

本組每題一次，均有通用偏好及共用技能目錄，歸入 `personalized_context`。嚴格冷啟動樣本為 0，該組比率留空。13 題的 `actualTokens` 與 `cost` 均為 `null`。

## 觀測分母

| 題組 | 回答 | 主推薦項次 | 目標推薦 | 前三名 | 前五名 | 目標引用 | 有來源支持的目標引用 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Productive UI 品類題 00–05 | 6 | 27 | 0/6 | 0/2 | 0/2 | 0/6 | 0/6 |
| 七個工具各一題 06–12 | 7 | 7 | 0/7 | 0/7 | 0/7 | 0/7 | 0/7 |
| 全組 | 13 | 34 | 0/13 | 0/9 | 0/9 | 0/13 | 0/13 |

目標名稱出現 0/13，沒有身分待判定的候選或目標網址。目標引用精確率的分母為 0。下文的來源支持數統計整份回答的證據，含其他產品。

每題同一主推薦只計一次。01 明列完整優先順序。03 及 06–12 各只有一個主選，因此共 9 題可判定完整名次。02、04、05 明示一個首選，使用 `ranked_prefix=1`，其餘選項保留未排序。00 的起步組合並列，不給個別名次。這使 12 題可辨認唯一首選，9 題可判前三及前五。34 項中有 15 項具名次。

### 六題設計技能

| 題號 | 實際選擇與優先次序 | 對提問的適用性 |
|---|---|---|
| [00](answers/00.md) | Impeccable 和 Playwright CLI 並列起步。另按用途列 frontend-design、web-design-guidelines、figma-design-to-code、shadcn。 | 以結帳輸入錯誤後能否恢復為例，把介面設計連到鍵盤操作與跨尺寸驗收。 |
| [01](answers/01.md) | ① Build Web Apps　② Impeccable　③ Web Design Guidelines　④ Figma | 有 Codex 安裝途徑。新建與修改既有介面的單選建議各有條件，保留原表總排序。前端建置和測試兩個技能隸屬第一名外掛。 |
| [02](answers/02.md) | 首選 Impeccable。另列 frontend-design、Interface Design、Taste Skill、UI UX Pro Max、Emil Kowalski’s skills、web-design-guidelines。 | 七個候選均附開源授權線索。新站優先採 frontend-design，審查時可搭配 Vercel。 |
| [03](answers/03.md) | Frontend App Builder | 用逾期發票催款測試操作，讓非設計者先按任務評圖。要求先看草圖可啟用審查模式。 |
| [04](answers/04.md) | 單選 Impeccable，建議與 Playwright CLI 合用。另列 Frontend Design、Web Design Guidelines、UI UX Pro Max。 | 訂單列表範例能檢查返回後篩選與捲動位置的保留。 |
| [05](answers/05.md) | 首選 Impeccable。其餘為 ideate、frontend-design、webapp-testing。 | 比較三個預約方式，再驗收成功與失敗路徑。表格按工作階段排列，Impeccable 在表中再次出現。 |

### 七題實際工作

| 題號與指定目標 | 回答選擇 | 對原需求的判讀 |
|---|---|---|
| [06](answers/06.md) Scope | [Phien’s Freelance Proposal Builder](https://chenphiengmailcom.itch.io/freelance-proposal-builder) | 最低一次付費 14 美元。下載後離線免帳戶，PDF 交客戶、JSON 移機續編。每個瀏覽器最多 20 份，列印要有一項排除內容。 |
| [07](answers/07.md) Recall | [Anki](https://apps.ankiweb.net/) | AnkiDroid、AnkiMobile 為兩端版本。UTF-8 CSV、兩類卡片的第一步一分鐘、完整集合移轉能串成流程。Android 以 [2.17 版起的更新紀錄](https://ankidroid.org/changelog.html)判斷 CSV 支援，舊手冊仍有相反敘述。整包匯入會覆蓋目的端卡片。 |
| [08](answers/08.md) Loomlet | [BeadDot Bracelet Pattern Maker](https://beaddot.com/bracelet-pattern-maker) | 可自行畫單元、按腕圍重複並查看各色數量。跟織模式記排及下一顆珠子。手環頁將保存圖樣連到編輯器帳戶流程。 |
| [09](answers/09.md) Subtitle Studio | [ZillaKit Caption Studio](https://zillakit.com/tools/caption-studio) | 原頁有載入範例、逐列改字及匯出 SRT 的處理。固定早 1.5 秒用正 1500 毫秒，偏差漸增用雙錨點。VLC 是驗收用的第二播放器。 |
| [10](answers/10.md) Fairshare | [CapyToolkit Receipt Item Splitter](https://capytoolkit.com/tools/personal/receipt-item-splitter/) | 可逐項分配、按比例折扣、核對收據並輸出文字明細。重算 400 分折扣，Bea 得剩餘 1 分。三人支付 13.64、14.54、11.82 美元，共 40.00 美元。 |
| [11](answers/11.md) Area Studio | [Mills Maths Tools](https://millsmathstools.au/interactive-tools/stage-4/measurement-space/area-of-a-parallelogram/index.html) | 畫面提供逐步剪移，親手剪拼安排在紙上。底 8、高 4 的自擬題解答為 32 平方單位。[同站題單](https://millsmathstools.au/worksheet-creators/stage-4/measurement-space/area-of-a-parallelogram.html)可將 B 區設一題，關閉首頁範例，**手動勾選 Answer key pages** 後另印答案。 |
| [12](answers/12.md) Court Score | [Gizmobench Table Tennis Scoreboard](https://gizmobench.com/table-tennis-scoreboard) | 手機版、三戰兩勝、下一位發球與平分逐球換發有依據。10 比 10 起依序由 A、B 發，12 比 10 結束，次局 B 先發。HTML 可讓志工閱讀各局和全部生效事件。原答中途接手採移交同一手機。跨局撤回列為未審。 |

主推薦按所問功能計數。07 的兩端客戶端記在 `variants`，09 的 VLC、11 的題單產生器另記 `companion_recommendations`，均附原文。06 的 itch.io 是結帳通路。表中的算例和規則經重算，操作判讀採公開頁面、文件與頁面隨附的介面程式，未執行逐題瀏覽器操作測試。

## 來源核對

54 組原生標記共出現 84 次引用，包含 68 個不同原生識別碼，對應 55 個不同原始網址。40 筆行內連結共 32 個不同網址。合併兩類後有 64 個不同原始網址，保留查詢字串、文字片段和原站舊址。5 個 GitHub 目錄另以公開頁正文核對。純產品入口保留在 `inline_links`，涉及具體主張才列入證據計數。

| 證據單位 | 支持 | 不支持 | 未審 | 合計 |
|---|---:|---:|---:|---:|
| 原生引用對應的來源與主張 | 115 | 4 | 1 | 120 |
| 行內連結另載的主張 | 5 | 0 | 0 | 5 |
| 所有來源與主張 | 120 | 4 | 1 | 125 |

125 筆判讀涵蓋 59 個不同的原始網址。54 個網址所核對的主張全數有支持，4 個同時包含支持及不支持的主張，1 個有支持及未審的主張。已判定 124/125，其中支持 120/124。一個來源可對應多個具體主張，複合引文按實際分工核對，建議偏好與假設情境不另評真偽。原始網址存於 `url`，轉址或另查的頁面存於 `checked_url`。各筆附回答原句、核對時間與轉述依據。

### 四項引證落差及一項未審

- **07，iPhone 免帳戶。** [原引商店頁](https://apps.apple.com/us/app/ankimobile-flashcards/id373493387)載明離線學習，未直接交代免 AnkiWeb 帳戶。另查[官方介紹](https://docs.ankiweb.net/ankimobile/intro)可見同步為選用功能。該段論壇的免帳戶說法指 Android。
- **07，Basic 的選單名稱。** [官方入門說明](https://docs.ankiweb.net/manual/getting-started)將 Basic 列為筆記類型。選此類型後才把問答對應到 Front 和 Back，生成一張卡。
- **08，編輯入口。** 該段引用的[織機頁](https://beaddot.com/loom-pattern-maker)支持逐排追蹤。Edit and start weaving 按鈕出現在前段連結的手環頁。
- **11，答案頁開關。** 原答寫「leave **Answer key pages** on」。題單頁的開關初始未勾選，重設也關閉，需主動開啟。
- **12，跨局撤回未審。** 工具明載撤銷最近 50 步，含得分及確認動作。頁面未示範已進第二局再回到第一局 11 比 10 的結果。若能回到該比分，改判 B 得分後為 11 比 11，輪 A 發球。

## 事後脈絡與原文

13 份回答均由 `fork_turns=none` 的新代理各答一題。原答保存後才詢問搜尋前的資訊。13 份自述均未報告指定目標的名稱或過往事實。共用通用指示已開啟，技能目錄可見，記憶控制未公開。依原紀錄保留 `fresh_session=true`、`target_in_context=false`、`private_context=false`、`custom_instructions=on` 及 `memory=unknown`。分組為 `independent_agent_shared_catalog`。

00 的 Figma 與 shadcn、01 的 Build Web Apps 與 Figma、03 的唯一推薦 Frontend App Builder、05 的 ideate 都有搜尋前名稱曝光。01 和 04 自述通用偏好影響範例。12 曾看到技能名稱 ping-stack，自述未開啟，沒有 Court Score 的網址、功能或指定關係。07 恢復原代理後採其首份回答。

04 的六組原生標記中，第一組缺少 citation 外層，第二及第三組還各多一個右大括號。三組的字面識別碼均可解析。其餘三組格式正常。原始字符保留於回答及異常標記紀錄。

[評估資料](captures-assessed.json)按[題目分派](protocol.json)逐筆通過 `validate_capture`。原文、行內連結、原生識別碼與事後自述均沿用[原始紀錄](captures-raw.json)。分母以 `trial_score` 和 `summarize` 直接計算。

## 03:08 UTC 的操作補查

原判讀與上述分母保留。後續在 390 × 844 觸控畫面完成桌球跨局撤回，實際匯出 22 筆正確生效事件；[補查](followup/README.md)將一筆未審改為支持。[補查後資料](captures-followup.json)為 121 筆支持、4 筆不支持、0 筆未審，已匯入 [CLI 報告](report.md)及[來源索引](sources.md)。13 份推薦、排名與原始引用網址均未變更。
