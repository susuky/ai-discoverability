# AI Discoverability 獨立發布審查

**df548767 的公開安裝、實際使用與既有後測可重現。建議修正三個會影響判斷的問題，再複驗評測器。** 競品事後補上的網址會被列為原回答來源，歧義品牌題會誤入或誤出分母，猜測的 sitemap 無法取得時會被判為未收錄。另有一項報表用字需要調整。公開後測的核心數字不受這些案例影響。

## 範圍與時序

- 2026-12-13 UTC，WebCodex ll1 任務 b0896cfff42d4e0883060511a000f47f。專案 /home/nvidia/ping/ai-discoverability，main、origin/main 都是 df548767c4b7c734769512f53b2a628378b95bcc。所有交付留在 .work/joint-release-review/。
- 事前只顯示原任務的專案名稱、任務狀態、執行是否結束、待處理動作及輸出欄位名稱。未展開原任務的摘要、計畫、過往命令內容或交接結論。另讀 WebCodex 接續指引、專案 AGENTS.md、WORKING_PLAN.md 的共用計畫連結與舊資料所在說明、公開 README 的安裝與操作段、安裝後 SKILL.md、measurement.md、strategy.md、CLI 說明及相關計分程式。
- 03:21:04 UTC 先寫入 [first-findings.md](first-findings.md)，保留初版。此後才讀 examples/strategies/after/README.md、評測資料、研究決策及匿名判決。sitemap 問題來自後段的公開入口複驗。
- 公開安裝用空白目錄與專案內暫時 HOME，未更動系統設定。Node 24.15.0、npm 11.12.1、Python 3.12.12。後段保留原系統 HOME。瀏覽器初次找不到指定版本，另一次 Chrome 暫存路徑過長，保留 journey-01.txt、journey-02.txt，改用現有 Chromium headless shell 完成。瀏覽器與測試伺服器均已關閉，暫存及測試副本已清理。實際 token 和費用均為 null。

## 問題與可驗收結果

| 級別 | 問題與影響 | 原始輸入及實際結果 | 修正後應看到 |
| --- | --- | --- | --- |
| P2 | 競品網址被誤當原回答使用的來源，影響要追查的頁面。evaluate.py 的 answer_identity 先把非目標 URL 判成 other，sources 又把它列入跨試次的共同網址。 | [原文](cases/followup-capture.json)只推薦 PaperClass，來源面板唯一網址是 magazine.example/pen-review。分析註記的 class.example/canvas/ 在另一筆搜尋出現，[輸出](cases/followup-sources.md)卻把它列為 Exact URLs in search results and AI answers。 | 保留分析者註記、原引用及產品名稱。網址在原始回答或連結中無從確認時標為 unresolved_url，排除共同網址。 |
| P2 | Canvas 和畫布都列入 ambiguous_names，仍存在雙向誤判。evaluate.py 的 leaked_prompt 及 validate_suite 會讓原句無法使用，或把具名問句加入冷啟動。 | [十一組實測](cases/classify.txt)中，「我想在畫布上寫書法，用哪一種筆？」與 How do I transfer a drawing from paper to canvas? 兩題被拒。Does Canvas offer a student discount? 與「Canvas 的月費是多少？」可當未具名任務，後者[實際進入 0/1 分母](cases/class-tw-score.md)。 | 能原句保留一般材料的用法。明示產品的問題進品牌組。歧義未決時提供可讀的重疊提示與判定方式。 |
| P2 | audit.py 在猜測的 sitemap 讀取失敗時，仍以 no 表示沒有列入。站主可能誤排修復工作。 | 同一 [Recall 入口](https://susuky.github.io/productive-ui/apps/recall/)，03:26:31 讀到 /productive-ui/apps/recall/sitemap.xml 的 404，[輸出 no](recall-audit.md)。03:26:41 指定 [專案網站地圖](https://susuky.github.io/productive-ui/sitemap.xml)，[輸出 yes](recall-sitemap.md)。 | 沒讀到有效網站地圖時標示未知及嘗試位置，實際讀到列入資料時為 yes。 |
| P3 | Complete non-brand answers 表格裡的 Observed 包含中斷回答。 | [模擬報表](cases/report.md)中 mock / cold_session 的英文 category 列為 Observed 1，唯一一筆是中斷的 cut-r1。實際比率已排除該筆。 | 標題或欄位區分觀察筆數及可用完答筆數，保留原始失敗與各項分母。 |

四項的輸入、輸出及期望對應見 [cases/expectations.json](cases/expectations.json)。P2 表示已有可重現的錯誤決策或分母風險，P3 表示數值正確、讀者容易誤解。

## 十面向

| 面向 | 判定 | 實測 | 證據 |
| --- | --- | --- | --- |
| 實際價值 | 通過 | 從公開範例下載卡片、排程、跨裝置接手，再修正一筆資料，重開後可核對實際結果。 | journey-09.txt、corrected-3.log |
| 原功能與原資料 | 通過 | 匯入 16 筆模擬資料後每個原始欄位皆保留。後測的搜尋排序、AI 原文、連結、失敗與重試均可回查。 | cases/run.json、replay/supplement.txt |
| 介面與輸出 | 需修正 | 來源索引把未出現的競品連結列為共同來源。缺少 sitemap 證據時寫成 no。完整回答區的 Observed 包含截斷紀錄。 | cases/followup-sources.md、recall-audit.md、cases/report.md |
| 首次使用 | 需修正 | 照 README 可安裝、準備與匯入。使用 Canvas 和畫布時，兩個普通句型被擋，兩個品牌題則能混入未具名組。 | cases/classify.txt、cases/class-tw-score.md |
| 大小畫面 | 通過 | 1280×800 的桌機預覽可直接核對兩張卡。320×568 的觸控視窗重開第二張、翻面及復原，文件寬度均為 320。 | desk-03.png、phone-04.png、phone-06.png |
| 鍵盤與觸控 | 通過 | Tab 五次到 Import CSV，以 Enter 開啟，預覽、匯入、翻面、確認及匯出可用鍵盤。手機以觸控匯入、翻面與復原。檔案交給瀏覽器的選檔介面。 | journey.py、journey-09.txt |
| 修訂、撤回與恢復 | 通過 | 改題與覆寫匯入各回傳 2，允許另開 17 筆空白重測。卡片的 Undo 重整後維持 0/2。另一輪只改小徑為小路，隔日到期、等級、待複習順序與第二張不變。 | cases/log.txt、progress.json、progress-revised.json |
| 公開安裝與入口 | 通過 | 空白 public 目錄由公開 GitHub 安裝唯一 Skill。Recall 入口與下載檔均為 HTTP 200，頁內 Example CSV 可實際下載。 | install.log、recall-evidence.txt、download.csv |
| 證據可重現性 | 已發表後測通過，評測器需修正 | 七組後測的 Markdown 及 JSON 重新計算相符。已發布題組與網址未出現本次兩種誤判，評測器對新案例仍會錯。 | replay/summary.txt、replay/audit.json、cases/expectations.json |
| 程式、文件與交付 | 通過既有測試，需加回歸案例 | 公開安裝版通過 80 項單元測試，受控 HTTP 站的七類缺陷都可重播修正。最小輸入、實際輸出與期望已保存。 | test.log、fixture.log、cases/expectations.json |

## 公開研究重算

以已安裝的 CLI 重播各組 report 及 sources，再由原始搜尋列、題目、回答、連結、上下文及各筆判斷獨立加總。下列數字均來自保存的實際觀察。新製作的 cases/ 為評測器測試資料，另列於後。

| 組別 | 實際查核 |
| --- | --- |
| 原四產品搜尋 | 前後各 20 題，方法與套件相同，前 194 列、後 186 列，各為 0/20。後測 186 列的名次、標題及網址逐列相符。 |
| 原四產品 Gemini | 9/9 冷啟動完答，前後確認推薦與目標引用都為 0/9。Top 3 和 Top 5 前各 0/3，後各 0/2。Scope 只有首選與無序備選。目標主張為零，精確率及審查覆蓋率為 null。 |
| GitHub | 前後各 20 份 API 原始資料與結果順序相符。Productive UI 兩題品牌詞各第 20、14，合計 2/14。其他三產品 0/6。舊版前測報表與重播的差異只有新增 target 欄位及標題，排名、分母不變。 |
| 新產品 | 八個搜尋共 67 列，0/8。Gemini 第一輪 4 份中 3 份完整，推薦 0/3、Top 3 及 5 各 0/2。Court Score 中斷原文留下，同題重試另列 0/1。 |
| 獨立代理 | 13 筆回答與 13 份事後背景原文對應。個人指示開啟、記憶設定未知，13 筆皆歸 personalized_context，嚴格冷啟動為 0 筆。推薦及引用 0/13，Top 3 及 5 各 0/9。六題設計題的三個常見選擇依序為 5、4、4 次。 |
| 引用 | 前測 31 支持、4 不支持、3 未審。後測、上市、重試共 53、6、3。代理 125 筆從 120、4、1 改為 121、4、0，唯一補查是第 13 題第 7 筆。跨局修正的 CSV 第 22 筆為第一局 B 得分至 11 比 11。每個推薦及原引用網址保留。 |
| 平台阻擋 | Google 流量驗證時正式名次為 null。Consumer ChatGPT 回傳 403，送題數為零。系統聚合搜尋和 GitHub 排名各自保留平台名稱。 |

- 七組已發表的後測、上市、重試、獨立代理和 GitHub 後測，JSON 與 Markdown 的 report 及 sources 都與本次重播相符。[重算紀錄](replay/summary.txt)、[欄位對照](replay/supplement.txt)、[逐組結果](replay/audit.json)。搜尋的 source_ref 留在原始 search-captures。代理早期的 source_groups 是空陣列，後續以原生識別碼補足 54 組面板，共 68 個原生識別碼，13 題逐題對應。
- 前後測、上市、重試及代理完整回答中的推薦與引文網址都能在原文、行內連結或來源面板找到相同路徑。相同題庫逐題檢查未見具名問題混入未具名量測。擴查另一份歷史先導研究，examples/discovery-study/productive-ui/agent-pilot.json 有 [6 個引用網址](replay/all-examples-unmatched.json) 對應原生標記，但該 run 沒有可還原其網址的面板。應保留原記錄，來源索引將未可核對連結另列。
- [匿名首交排序](replay/first-orders.json)對照身分表。首輪對正式版 0/3、對無 Skill 1/3。第二輪兩者各 2/3，三項功能門檻通過，Court Score 排最後的首交仍保留。研究決策採用第二輪指引，有相符的事前條件及重算結果。公開 Recall 的 CSV 衝突、交接與再次修訂實測能支撐產品改善的說明。固定曝光觀察維持原來的零命中。

## 自製測試與重播

17 筆合成計畫、16 筆匯入。僅在驗證欄位的目標網址、只有根頁卻註記子頁、同名異站都未得分。無序只計出現，明示首位的部分排序計兩個門檻，排名前三以外的未排序項目在 Top 5 為未知。嚴格冷啟動出現 5/8、Top 3 為 3/7、Top 5 為 3/6。英文組一筆支持、一筆不支持、一筆未審，精確率 1/2，覆核 2/3。繁中一筆不支持、一筆未審，精確率 0/1，覆核 1/2。搜尋只看到三筆且未命中可判前三未中，前五維持未知。零分母在 JSON 為 null，在 Markdown 顯示 0 valid。

從專案根目錄執行以下指令，將公開安裝版的輸出寫入全新重播目錄。測修訂版本時把 E 改為專案內的 skills/ai-discoverability/scripts/evaluate.py。

```bash
R="$PWD/.work/joint-release-review"
E="$R/public/.agents/skills/ai-discoverability/scripts/evaluate.py"
D="$(mktemp -d "$R/verify-XXXXXXXX")"
python3 "$E" prepare --suite "$R/cases/followup.json" --provider synthetic --surface fixture --run-id followup --output "$D/run.json"
python3 "$E" import --run "$D/run.json" --capture "$R/cases/followup-capture.json"
python3 "$E" sources "$D/run.json" --output "$D/sources.json" --markdown "$D/sources.md"
for id in tw-generic-verb en-generic-prep tw-branded-noun en-branded-verb; do
  python3 "$E" prepare --suite "$R/cases/class-$id.json" --run-id "$id" --provider synthetic --surface fixture --output "$D/$id.json"
done
python3 "$E" report "$R/cases/run.json" --output "$D/report.json" --markdown "$D/report.md"
ENTRY=https://susuky.github.io/productive-ui/apps/recall/
python3 "$(dirname "$E")/audit.py" "$ENTRY" --max-pages 1 --output "$D/implicit.json" --markdown "$D/implicit.md"
python3 "$(dirname "$E")/audit.py" "$ENTRY" --max-pages 1 --sitemap https://susuky.github.io/productive-ui/sitemap.xml --output "$D/explicit.json" --markdown "$D/explicit.md"
```

公開研究重播指令保存在 [replay-readme.sh](replay-readme.sh)，整批重算在 [study-review.py](study-review.py) 與 [supplement.py](supplement.py)。瀏覽器實際流程分別在 [journey.py](journey.py) 及 [corrected.py](corrected.py)，本次採用既有的 Playwright 和 Chromium，畫面與檔案在本目錄。

