# 公開安裝後首次使用的獨立複驗

**兩項修正都通過。** 依 [公開 README](https://github.com/susuky/ai-discoverability/blob/839655c154ed7ac7b2bf4c66ea28f01aad799471/README.md)，我在空白專案安裝 Codex 版，從兩份原始觀察分別取出題組與作答資料。先用 `prepare` 產生 1 筆及 5 筆未觀察試次，再用 `import` 匯入。共 8 次 CLI 指令均正常結束，詳見 [逐次輸出](raw/cli.json) 與 [核對結果](checks.json)。

## 直接使用同一份 run

Loomlet 匯入完成後，我先產生[報告](raw/report.md)，接著將相同的 `.work/evaluation/run.json` 傳給 `sources`。[來源索引](raw/sources.md) 列出 Threadologie、Biser Studio 和 4 筆引用。當時第二份 run 尚未建立，所用工具全來自專案下的 `.agents/skills/ai-discoverability`。

## 從合併輸出辨認產品與來源

[雙產品報告](raw/both.report.md) 和 [雙產品來源索引](raw/both.sources.md) 都在標題並列原始 run ID 與產品名，下一行標明來源。兩份 [報告 JSON](raw/both.report.json) 與 [索引 JSON](raw/both.sources.json) 的 `target`、`suite_id`、`run_id`、`method` 和試次 ID 均與原始輸入一致。逐列核對的 10 筆推薦和 12 筆引用保留原順序與網址，包括 Google Play 的 `hl=en` 和 `hl=en_NZ`。

| 區段標題 | 觀察來源 | 非品牌推薦 | Top 3 | Top 5 |
| --- | --- | ---: | ---: | ---: |
| independent-answers · Loomlet | Gemini 網頁版，登出狀態 | 0/1 | 0 筆有效 | 0 筆有效 |
| independent-synthetic · Oriole Deck | 離線合成案例 | 2/3 | 1/2 | 1/1 |

Loomlet 的回答只排出第一名，兩個排名門檻都缺少判定依據。Oriole Deck 的英文回答只列出前三名，其餘推薦未排序。繁中回答明列晨鶯卡第一名，故兩個門檻都命中。另兩題品牌問題分開統計，官方連結命中 1/2。繁中任務同一網址有三筆主張，引用精確率為 1/2，審查覆蓋率為 2/3。

## 重播

在本目錄執行 `python3 replay.py /tmp/discovery-repair-replay`，指定尚未建立的目錄。[重播程式](replay.py) 讀取 [Loomlet](../independent/original/loomlet/answers.json) 和 [Oriole Deck](../independent/original/synthetic/synthetic.json) 原始觀察，以公開安裝指令取得當時的版本，輸出到新目錄內的 `results/`。

本次使用 Node.js 24.15.0 和 Python 3.12.12。[原始安裝記錄](install.stdout) 顯示 Gen Safe、Socket 0 alerts、Snyk Critical Risk 3 issues。安裝結束碼為 0。
