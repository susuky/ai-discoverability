# 獨立初查

在閱讀 after、過往評審與研究決策前，以公開安裝、README、安裝後的 Skill 與程式、自製題組及 Recall 公開頁觀察。2026-12-13 UTC。基準為 main 與 origin/main 同指 df548767c4b7c734769512f53b2a628378b95bcc。

## 有實際影響的問題

1. **競品連結誤判，中高影響。** cases/followup-capture.json 的第一則原文只有 PaperClass 與來源 [1]，來源面板僅有 magazine.example/pen-review。分析員填進 recommendations[0].url 的 class.example/canvas/ 只出現在另一則搜尋；cases/followup-sources.md 卻列為 Exact URLs in search results and AI answers。這會把查核時補進的競品官網當成原回答使用的來源，影響選擇改善方向。套件 scripts/evaluate.py 內 answer_identity 先把非目標判成 other，sources 再把其 URL 放入重複連結表。建議先看網址是否在原始回答，再判目標歸屬。目標本身通過相同測試。
2. **普通名詞與品牌名誤分，中影響。** cases/classify.txt 的 Canvas 與畫布都已宣告為歧義詞。「我想在畫布上寫書法，用哪一種筆？」與英文從紙張轉印到畫布遭拒，查詢「Canvas 的月費是多少？」及英文詢問學生折扣則可匯入未具名任務。cases/class-tw-score.md 證明前者月費題會進入冷啟動分母。建議將不確定的詞組列出供覆核，允許保留原句與使用者指定的用途。清楚的網址、英文匯出或中文比較題都會攔下。
3. **部分回答的表格用字，低影響。** cases/report.md 中標為 Complete non-brand answers 的 category/cold_session 列顯示 Observed 1，此筆是中斷的 cut-r1。各比率正確排除該筆，最末 Eligibility 可回查。建議用「已擷取／可用」拆開，避免把觀察筆數看成完整筆數。

## 已確認

- install.log 記錄從空白 public 目錄，以新 HOME 公開安裝至 .agents/skills/ai-discoverability。Node 24.15.0、npm 11.12.1、Python 3.12.12，測試均從安裝版執行。
- cases/ 為自製測試資料，非真實搜尋或模型結果。17 筆計畫、16 筆匯入，錯題和重複匯入都結束於 2，之後原始欄位逐筆保留，second-run 重新取得 17 筆未觀察。冷啟動有推薦 5/8，Top 3 為 3/7，Top 5 為 3/6。無序只採推薦，第一名部分排序命中兩門檻，前三有序但目標在後段的 Top 5 留空。搜尋深度 3 只判前三未中。零分母為 null。
- 只有事後 checked_url、verificationUrl 或根頁搭配子頁註記的目標不算確認。英文組一筆支持、一筆不支持、一筆未審，精確率 1/2、覆核 2/3。繁中組不支持與未審各一，精確率 0/1、覆核 1/2。相同 mock 名下冷啟動、私有及未知分組獨立。
- README 的 evidence.py 以 HTTP 200 找到 Recall 的法文卡說明與 CSV。實際從 Import CSV 的 Example CSV 下載兩張，桌機 1280×800 用鍵盤確認首張，備份中的隔日 2026-12-14 與第二張未讀正確。另一個 320×568 觸控瀏覽器匯入、重新整理、翻面得到 la clairière／林間空地。Undo 及再次重整回到 le sentier／小徑和 0/2。證據見 journey-09.txt、progress.json、download.csv 與桌機、手機截圖。journey-01、02 保留環境啟動失敗，改用既有 headless shell 完成。
