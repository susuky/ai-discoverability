# 第九輪發布後兩題品牌搜尋的獨立複核

**通過。** 兩題合計 18 筆結果，官方入口命中 0/2。Top 3 與 Top 5 各為 0/2，確切名次已知比例為 0/2。原始清單、正式 CLI 重播、歷史對照及公開版本相符。

先讀取 `examples/strategies/brand-after-ninth/` 內的計畫、兩份 provider 紀錄、captures 及原始固定題庫，將[獨立判斷](initial.json)寫入後，才讀匯入檔、報表、比較表與說明。此輪沿用原始觀測，全程未重新發出搜尋。

## 兩題逐項核對

| 固定題號 | 輸入原文 | 回傳位置 | 官方命中 | 前三名 | 前五名 | 確切名次 |
| --- | --- | ---: | ---: | --- | --- | --- |
| query-1 | `productive ui` | 1–8 | 0 | 未命中 | 未命中 | 未知 |
| query-7 | `productive-ui` | 1–10 | 0 | 未命中 | 未命中 | 未知 |

- 固定題庫共 14 題搜尋、6 題推薦。兩題均屬英語品牌搜尋，逐字符合原題。2026-12-15 00:07:47 UTC 同時開始，連字號題於 00:07:58 結束，空格題於 00:07:59 結束。兩次均採 ChatGPT system1，每次單題，時間參數為 365 天，長回應。
- 兩份 provider 記錄中的原始清單、結構化結果、captures 與匯入檔逐列相符。原始位置、標題與 URL 均保留，包含空格題前兩列 UI Lane 的 www 與裸網域。依[官方儲存庫](https://github.com/susuky/productive-ui)及[官網](https://susuky.github.io/productive-ui/)的主機與專案路徑判定。Ripplix 同名標題、productive.io 與其他作者的 GitHub 專案均未命中。
- 每題完整保留本次回傳，搜尋服務未宣告結果耗盡。兩題均已看到前五個位置，故前 3 及前 5 各有兩筆有效觀測。兩題確切名次皆為 `null`。
- 本輪限搜尋聚合的顯示順序。另 12 題搜尋及 6 題推薦未測。Google 搜尋頁、GitHub 搜尋、AI 推薦與引用均未新增觀測。報表推薦分母為 0，比率為 `null`。

## 同題歷史與重播

| 時點 | 空格題 | 連字號題 | 回傳合計 | 官方命中題數 |
| --- | ---: | ---: | ---: | ---: |
| 改版前 | 10 | 9 | 19 | 0/2 |
| 原四產品後測 | 10 | 9 | 19 | 0/2 |
| 第九輪發布後 | 8 | 10 | 18 | 0/2 |

逐一讀取三份 `productive-ui-search.json`，比對兩題原文、實際時間、方法、目標、順序、官方命中與擷取狀態，皆符合 `comparison.json`。兩份歷史檔仍各含 14 題，相對評測器基線，原資料及固定題庫未變，`after/README.md` 追加四行導覽。三次均未見官方入口，未能分離單項網頁修改的成效。

使用原評測器執行 `evaluate.py report`，退出碼 0。JSON 與 Markdown 均逐檔符合既存報表。[機器可讀結果](review.json)列出完整指令與判讀。

## 公開版本

[Pages 部署工作](https://github.com/susuky/productive-ui/actions/runs/49406858760/job/152075113021)於 2026-12-14 22:23:45 UTC 完成，GitHub 於下一秒寫入成功狀態。核對[部署收據](https://github.com/susuky/productive-ui/blob/1b39d4bd29a4ef37ca1935b6475add057b302dcc/arena/transfer-ninth/publication/release-a0c3/deployment.json)與部署紀錄，觀測前最新網站為 `a0c3a94`。當時 Productive UI 遠端 main 為 `1b39d4b`，AI Discoverability 遠端 main 及 v0.1.0 均為 `5b4a174`，與計畫一致。
