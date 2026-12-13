# AI Discoverability 獨立首輪判讀

以公開 main 861762428cbcd792ef780f930618fe2cbd95dc88、Node 24.15.0 及 Python 3.12.12 在空白專案安裝。此份紀錄先於閱讀既有驗收報告、執行作者測試。題目、回答與搜尋列表均為自行構造，公開 Recall 與本機 HTTP 為直接擷取。

- 公開安裝與操作通過。安裝目錄與凍結版本一致。17 題混合題庫完整匯入，英／繁中未品牌推薦均 1/3，品牌 AI 8/8，搜尋獨立。20 個未判詞義或帶入產品識別的反例均阻擋。另 15 個材料、緊鄰中文字及網址反例依預期處理。每題原句保留，詞義與目標設定未進入受測端題目。
- 來源與計數通過。12 組成對目標／競品 URL 測試的推薦與引用各 5/12，精準率 3/4、覆核比例 4/5。只有根路徑、驗證連結、事後補註、不同路徑及不同協定均未建立 guide 命中。15 個中英文標點、嵌套網址與格式案例全數符合。前綴排名 Top 3 為 1/5，Top 5 為 2/4。無排序兩項分母都是 0。狀態組 Captured 3 與 Usable 1。搜尋 Top 3 為 1/5，Top 5 為 2/4。
- 14 個本機 HTTP 情境通過。沒有送出任何外站請求。公開 Recall HTTP 200，預設子路徑 sitemap 回 404，列入狀態 unknown。指定專案 sitemap 回 200，列入狀態 yes。
- 已判讀的 reader.json 通過重播，重複匯入 exit 2，原始資料無變動。另以相同 17 題建立省略 ambiguous_name_usage 的舊格式 legacy.json。report、sources 可讀，原始資料不變。prepare --suite legacy.json 另開新觀測會要求先判讀 cloth 的詞義並退出 2，屬舊格式重新採集的操作限制，符合詞義未決時停止新收集的要求。需核對是否為公開指示的缺口。
- 僅競品名 Pleat 且 URL 為 null 的 source identity 為 other，沒有來源網址或引用。未被當成目標，來源索引保留原始名稱。具體 URL 已後補時則標記 unresolved_url。

重現入口為 exercise.py、measures.py、more.py、words.py、local_sites.py。各步命令在 operations.jsonl。實際 token 與費用皆 null。
