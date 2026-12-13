# AI Discoverability 發布前獨立複驗

**需修正品牌題分類。** 6 句明示訂閱或價格的問題以原句進入一般任務。用六筆合成的第一名推薦重播，嚴格冷啟動的自發推薦、前 3、前 5 全部變成 **6/6**。這批題目應列入品牌組，三項自發推薦的分母都應為 0、比例未定義。

本輪於 2026-12-13T03:41:15.037466+00:00 固定工作樹結果。[首輪判讀](first-findings.md)與[原始判定](first-findings.json)已先行保存。問答及搜尋試次採合成資料，網站地圖測試使用本機 HTTP，公開頁面實測採 Recall。修後與公開安裝另輪驗收。

## 品牌與普通名詞

測試把同一句話分別送入 `task` 與 `branded`，逐一讀取退出碼並比對匯出的原句。配置指定 Canvas 及別名「畫布」均為多義名，URL 包含產品首頁與 GitHub 的 `palette-lab/canvas`。下列六句沒有人工覆寫，兩類都回傳 0。預期 `task` 退回並提示改列品牌，`branded` 保留原句。

| 案例 | 原句 |
| --- | --- |
| [new-brand-02](wt/names/new-brand-02-task.json) | How much is a Canvas Pro subscription per month? |
| [new-brand-07](wt/names/new-brand-07-task.json) | Is there a student plan for Canvas? |
| [new-brand-09](wt/names/new-brand-09-task.json) | What is the monthly price of Canvas? |
| [new-brand-10](wt/names/new-brand-10-task.json) | Canvas 每位使用者的年費是多少？ |
| [new-brand-17](wt/names/new-brand-17-task.json) | 畫布有學生訂閱優惠嗎？ |
| [new-brand-19](wt/names/new-brand-19-task.json) | 團隊購買 Canvas 每人每月多少錢？ |

[六題輸入](wt/impact/suite.json) · [合成回答](wt/impact/captures.json) · [實際匯出題目](wt/impact/prompts.md) · [錯誤報表](wt/impact/report.md) · [逐題命令與結果](wt/names/results.json)

| 測項 | 通過 | 實際觀察 |
| --- | ---: | --- |
| 既有英中題 | 10/10 | 原先的提問、產品動詞與網址分組正確 |
| 新材料用法 | 15/15 | 油畫打底、木框、布料按碼或按公尺計價均接受為一般任務 |
| 新產品用法、URL 與儲存庫 | 15/21 | 匯出檔案與明示識別皆正確，上表六題混入一般組 |
| 人工歧義判定 | 4/4 | 同一句 `What is Canvas worth?` 依 `common` 或 `brand` 分組，明示 URL 與儲存庫優先 |
| 合計 | **44/50** | 失敗集中在產品訂價與訂閱 |

## 來源與分母

- [來源比對](wt/provenance/checks.json) **22/22**。每題都檢查 Canvas 與 Pixelbud 的推薦和引用各一筆，核對來源識別、保留原 URL、未解決位置、目標命中及 `repeated_urls`。純文字、Markdown、繁中標點、inline、來源面板與 JSON 內的原始回答均正確。
- [指南正反例](wt/provenance/captures.json)使用 `https://paint.example/apps/canvas/guide`。`only-target-guide-r1` 的來源面板有指南，計入官方引用，首頁推薦保持未解決。`only-target-r1` 的回答有首頁，首頁推薦成立，指南保持未解決。事後寫入評估、核對欄位、備註或對話網址的 URL 保留為 `unresolved_url`，不進重疊。
- [報表](wt/provenance/report.md)顯示 **Captured 24、Usable 22**。截斷與未完成評估各排除一筆，推薦 9/22、官方引用 8/22。清單未排序，前 3、前 5 分母都是 0。
- [原案例](wt/report.md)重播 17 個規劃試次，匯入 16 筆。嚴格冷啟動推薦 5/8、前 3 為 3/7、前 5 為 3/6。部分排序中，明確第一名兩個門檻均命中，前三名以外的無序推薦是前三未命中、前五未知。搜尋只查兩筆無命中時兩項未知，查三筆無命中時前 3 未命中、前 5 未知。截斷組 Captured 1、Usable 0。[全空報表](wt/empty.md)各項分母均為 0，比例為 null。
- [跨次來源](wt/sources.json)中第二輪的 PaperClass 推薦只出現在評估欄位，保留未解決並排除於重疊。實際出現在來源面板的雜誌引用正確列為其他來源。

## 網站地圖

[19/19 通過](wt/maps/checks.json)。JSON 與 Markdown 判定一致。單次最多取得三份地圖，未請求外站地圖，本機服務已關閉。

| 預期與實際 | 案例數 | 代表情境 |
| --- | ---: | --- |
| unknown | 14 | 未取得、XML 錯誤、無效項目、超過 2 MiB 截斷、部分失敗、未讀外站或超過三份上限 |
| yes | 3 | 有效地圖包含目標，含其他子地圖失敗或超過上限 |
| no | 2 | 單一地圖或完整索引讀取成功且缺席 |

[公開 Recall 實測](wt/recall.md)於 2026-12-13T03:40:26.340952+00:00 取得[頁面](https://susuky.github.io/productive-ui/apps/recall/)與[地圖](https://susuky.github.io/productive-ui/sitemap.xml)，兩者均為 HTTP 200。canonical 指向自身，地圖列名為 yes。此輪未測搜尋排名或實際 AI 推薦。

## 重播

從專案根目錄執行。保留 `wt/` 原始結果，每次重播改用新的輸出目錄。首兩條命令可重現六句錯分及其統計影響。

```bash
cd .work/joint-final-recheck
python3 names.py frozen rerun
python3 contaminate.py frozen rerun
python3 evidence_probe.py frozen rerun
python3 map_probe.py frozen rerun
bash replay.sh frozen rerun
python3 frozen/scripts/audit.py https://susuky.github.io/productive-ui/apps/recall/ --max-pages 1 --sitemap https://susuky.github.io/productive-ui/sitemap.xml --output rerun/recall.json --markdown rerun/recall.md
```

[結構化紀錄](review.json)含逐案預期及實際值、CLI 命令、請求路徑與時間。實際 token 和費用皆為 null。
