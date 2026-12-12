# AI Discoverability 獨立驗收

**候選版未通過。82 組中 69 組符合預期，13 組失敗。** 主要問題為驗證網址被算成原引用、繁中與 Markdown 連結漏算，以及證據工具讀不到部分可見正文與中文檔名。所有題目與原回答是離線合成案例，僅評估程式行為。

從空白目錄以 skills 1.10.1 安裝 `../candidate-skill` 至 `first/.agents/skills/ai-discoverability`，使用 Node 24.15.0、Python 3.12.12。先依公開介面建立 Oxbow Weave、彎灣織圖、Bridge、橋梁等案例和預期，實跑 prepare、import、report、sources 後再定位程式與對照作者測試。原始輸入、預期與實際結果均在 `first/`。

| 分組 | 通過／總數 | 判定 |
|---|---:|---|
| ai | 26/26 | 原文、inline、來源面板、事後註記、同名產品、名次與判讀分母符合預期 |
| harbor | 2/2 | 真實 /harbor/guide 有效，只有 /harbor/ 時 guide 標註保留為 unresolved_url |
| search | 5/5 | 第 1 名、只觀察前 2、前 3、已看完、排名第 4 均正確 |
| names | 16/16 | 9 題品牌線索被拒絕，7 題普通用語或相近字形獲准 |
| edges | 6/16 | 6 個誤計，4 個漏計 |
| http | 14/17 | 2 個可見字串漏判，1 個已連結的中文檔名未發出請求 |

## 分母與輸出一致性

- 24 筆非品牌完整冷啟動回答，推薦出現 8/24，top 3 為 1/3，top 5 為 1/2。無序推薦記出現，明確第 1 名兩者命中。只排前 2 且目標不在前列時兩者均未知，前 3 未見目標則 top 3 為落空、top 5 未知。完整排完 2 項且缺席時兩者均落空。搜尋另計 top 3 為 1/4，top 5 為 2/3。
- 非品牌官方引用回答 7/24，含有支持引用的回答 5/23。逐主張 supported、unsupported、unreviewed 分別為 5、2、2。精確率 5/7，覆核率 7/9。mixed 一題為 1/2 與 2/3，單獨 unsupported 為 0/1 與 1/1，單獨 unreviewed 為未知 0/0 與 0/1。所有無有效分母的率在 JSON 為 null，在 Markdown 顯示「— (0 valid)」。
- 品牌題另列 1/2 指向官方目的地。Harbor 兩題各有真實專案推薦，僅 linked-r1 有實際 guide 引用，官方引用 1/2、精確率與覆核率各 1/1。root-r1 原指南標註仍可見，未進入分母。
- report 與 sources 的 JSON、Markdown 對上述標準案例一致。將 URL 放進分開的 checked_url、verificationUrl、probe、notes、response_url 都不會補成原引用。edges 失敗時四種輸出會一致沿用錯誤判斷。

## 可重現的失敗

| 案例 | 實際結果與根因 |
|---|---|
| provider-probe、provider-check、provider-distinct、provider-root | 原始供應者 JSON 字串只在 probe.verificationUrl、checked_url 或 verificationUrl 有指南。評測將後加指南算作官方推薦與引用。`evaluate.py` 的 answer_links 對整段 raw_response 掃描網址。保留完整原文，從回答文字或實際來源欄位收集連結，排除驗證欄位。正對照 provider-source、provider-with-both、raw-json-url 須繼續命中。 |
| url-in-label | Markdown 顯示字為官方網址，實際跳轉至另一網域。answer_links 同時計入標籤與目的地，誤認為官方來源。 |
| path-double | 原文 /oxbow//guide 被算作 /oxbow/guide。`url_parts` 使用 posixpath.normpath 合併中間空路徑段。 |
| paren、bracket、semicolon、twparen | 連結含平衡括號如 guide_(v2) 時在右括號過早截斷。繁中《網址》的範例、網址；效果不錯、（網址）與其他資料則將後文吞入路徑。四題均漏算推薦與引用。 |
| inline-zh、inline-body | 真實 HTTP 回應可讀出「可匯出兩條河道」及「河道名稱為南溪。」。strong 標記將句子分為三段，`evidence.py` 以 compact(page.text) 在節點間加空白，導致入口或正文 found=false、退出碼 1。 |
| unicode-href | `data/河道.csv` 連結存在，獨立 GET 編碼後的路徑為 200，含 B,南溪。CLI 的 inspect(source) 未使用 clean_url 的編碼結果，觸發 ASCII 編碼錯誤，未向伺服器索取 CSV，退出碼 2。 |

表中 16 個網址附加案例，預期 10/16 有官方引用，實際 12/16。逐案誤計 6、漏計 4，差額會掩蓋失敗規模。

## 取證與重跑

- 安裝命令與輸出在 `first/install.log`。每組 `*.suite.json`、`*.blank.json`、`*.captures.json`、`*.expect.json`、`*.json`、`*.report.{json,md}`、`*.sources.{json,md}` 保存準備至索引全程。每次 CLI 的命令、stdout、stderr、退出碼在 `*.log.json`。名稱題以 `name-*` 開頭。
- `first/checks.json` 保存逐案判定，`first/failures.json` 僅列失敗與各欄位差異。原始失敗輸入見 `first/edges.captures.json` 及 `first/http/fixtures.json`。
- `http_check.py` 在 127.0.0.1 即時提供入口與真實檔案。獨立 HTTP 用戶端先讀入口、解析可見正文與錨點、跟隨實際來源，再執行 CLI。逐案比對雙方請求路徑、回應內容、狀態、逐欄布林及退出碼。無 claim、純文字路徑、錯鏈、錯誤正文、隱藏內容、404 和正向 HTML／CSV／JSON／TXT 等皆通過。`first/http/<案例>.json` 內有原文與請求，`requests.json` 保存完整次序。
- 在本目錄執行 `bash replay.sh rerun ../candidate-skill`，或將第二個參數改為修正候選目錄。每次使用新的輸出目錄，保留 first 原結果。腳本使用 npm 本機快取中的 skills，也可設 SKILLS_BIN 指向安裝程式絕對路徑。任一案例失敗會回傳 1。
