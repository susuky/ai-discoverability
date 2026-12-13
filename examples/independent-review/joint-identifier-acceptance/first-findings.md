# 獨立首輪判決

**暫緩發布。** 使用凍結版最初取得的 60 題自行驗收，57 題符合起初分類，兩題可重現的非目標外站路徑誤擋，另有一題預期需要調整。無其他審查報告或既有測試輸出作為本判斷依據。

- 官方站為 https://plankyard.example/ 和 https://catalogue.example/apps/board/ 。儲存庫為 https://github.com/fogmill/joinery 和 https://gitlab.com/fogmill/handoff，商品名為 Cedar／雪松。
- 正常識別獨立的 fogmill/joinery、繁中緊鄰英文、裸網域、官網子路徑及材料義。兩個誤擋分別為「Does https://catalogue.example/fogmill/joinery accept discounts?」以及「我在mirror.example/fogmill/joinery找不到報價單。」首題是同一目錄站下的其他路徑，第二題的 host 是外站。兩者的 /fogmill/joinery 都屬該網址本身，並非裸 owner/repo。
- 預期 prepare 可保留原題。實際兩題各 exit 2，合併另四個可用問題也整批退出，沒有建立 run.json 或 prompts.md。若手動將受阻兩題誤列 branded，合成資料的嚴格冷啟動率變成 0/4，依原定分層應為 2/6。外站兩題為唯二有目標推薦的回答。0/4 是這項操作造成的偏差，prepare 本身輸出錯誤並退出。
- http://plankyard.example 明確露出產品網域，準備非品牌題時擋下符合需求。原本按 scheme 分開的預期完整留存，對判決不扣分。
- 另一路獨立合成測試保留 34 題、匯入 33 筆觀測。完整執行 prepare、import、report、sources 以及重新 prepare。部分排序 10 筆的 top 3 為 3/9，top 5 為 5/7，繁中只有不完整回答時顯示零分母。原始輸入與輸出均保留於 frozen/。
- 本輪標記凍結版，指令均在 .work/joint-identifier-acceptance 內，無需參照修訂中的檔案。未發生付費呼叫，actualTokens、costUSD 均為 null。
