The **Sitemaps** table shows each URL checked and its HTTP status. **In sitemap** reads `yes` for a confirmed listing and `no` for a page absent from a complete set of valid sitemaps. Missing, malformed, truncated or unchecked sitemaps leave other pages `unknown` (JSON `null`). For a nested page, pass the project's same-origin sitemap with `--sitemap URL`. The audit reads up to three sitemaps.

**Sitemaps** 表列出查過的網址與 HTTP 狀態。**In sitemap** 的 `yes` 表示查到該頁，`no` 表示已讀完有效地圖且未列入。地圖讀取失敗、格式錯誤、遭截斷或有遺漏時，尚未查到的頁面標為 `unknown`（JSON 為 `null`）。檢查子目錄時，可用 `--sitemap URL` 指向專案的同源網站地圖。每次最多讀取三份地圖。
