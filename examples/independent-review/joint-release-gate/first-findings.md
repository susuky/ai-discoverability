# 首次獨立實測

本輪先讀 README 的操作段落、凍結版 SKILL.md 和 references/measurement.md，再自訂虛構雙語排版工具 Fold／摺頁，入口為 folio.haus.example/kit/sheets/ 和 GitHub cherry-smith/papercut。下列結果在查閱任何作者測試及歷史研究前寫下。所有 AI、搜尋題均為人工合成。

- 23 個單題 prepare 對照全符。缺普通義標記或把品牌放在一般題會被擋。中英文題文逐字保留，common、brand、branded 未送入填答用文件。網址切換 HTTP、中文貼合裸網域與獨立 owner/repo 仍揭露身份，其他 host、旁支路徑、外站相同 owner/repo 均放行。
- 21 個 AI 試次及四個搜尋試次正常走 prepare、import、report、sources、重新 prepare。英語 task 收錄 11、可用 9、推薦 4/9、Top 3 為 1/7、Top 5 為 2/6。繁中 task 三筆收錄一筆可用，無排序，兩項分母皆為零。繁中 category 一筆中斷，零分母均為 null。搜尋為 1/4 和 2/3。
- 完整確認網址涵蓋原答、inline 和 panel。來源僅見 root 時 guide 不成立。後補目標與競品網址均列 unresolved_url，重複網址無污染。兩個目標同名無網址列 unresolved_name，其他無網址名稱列 other 且 URL 留空。英語引用 3/9、支持 1/8、精確 1/2、覆核 2/3。另用 15 筆試次逐一檢驗含中文字、Markdown、相似 host/path、HTTP 協定、checked_url 等來源邊界，推薦和引用均與手判一致。
- 公開 Recall 真實入口 200，推測地圖 404 對應 null／unknown，指定專案地圖 200 對應 true／yes。
- 自建核對器首輪 144/146，誤把 --kind 篩選後的套件與全 25 題相較。直接按 kind 比對原始 21/4 題，內容逐一相同。修正核對器後 146/146。原始核對失敗留於 actual/local/comparisons-before-scope.json，首輪核對器留於 commands/check-before-scope.py。產品無可重現錯誤。
- 下一步由公開安裝版走同批驗收，另執行三項發布測試。
