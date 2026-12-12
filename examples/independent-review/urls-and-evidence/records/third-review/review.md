# AI Discoverability 獨立複核

**通過。** 自製「潮縫圖誌 Tideseam Atlas」雙語合成測資，八筆回答按預期計分。兩筆網址後緊接全形冒號與繁中文字的回答都命中。另三組正反例各自只計入正例。這次量測的是離線評分行為。

## 報表與來源

| 分組 | 命中回答 | 支持／不支持／未審 | 引用精確率 | 審查覆蓋率 |
|---|---:|---:|---:|---:|
| 繁中任務 | 1/1 | 3／1／2 | 3/4（75.0%） | 4/6（66.7%） |
| 英文任務 | 1/1 | 1／2／1 | 1/3（33.3%） | 3/4（75.0%） |
| 任務合計 | 2/2 | 4／3／3 | 4/7（57.1%） | 7/10（70.0%） |
| 品牌正反例 | 3/6 | 3／0／0 | 3/3（100.0%） | 3/3（100.0%） |

以手算分子、分母對照 report.json 和 report.md 的分組結果。任務合計取自 JSON 的 spontaneous_recommendation。sources.json、sources.md 共核對 8 筆推薦和 16 筆主張，逐筆命中狀態一致。

- 繁中用 `/shore：這一頁列出觀測功能。`，英文用 `/salinity：鹽度觀測功能詳見此處。`。推薦與來源都保留實際網址。
- ASCII 括號正例保留 `/survey(rock)` 內的括號並排除句外右括號。負例的真實網址多了 `/appendix`，原標記的短網址列為 unresolved。
- Markdown 將外站及官方網址互換標籤與 href，只有 href 指向官方網址的回答命中。
- JSON 的 sources 中有官方連結才命中。只有 review.url 和 review.checked_url 補登官方網址的回答列為 unresolved。
- 三筆負例仍列於六筆品牌回答的分母。它們的推薦與引用均未計入官方命中、重複連結或引用精確率與覆蓋率。

## 本機 HTTP

evidence.py 跨行內 strong 比對「海岸調查可離線繪製樣帶。」，循中文檔名「離線調查紀錄.html」命中「潮池區在無網路時完成六條樣帶。」。兩次 HTTP 200，entry.found、linked、document.found 均為 true，結束碼 0。

## 檔案

原始輸入在 suite.json、captures.json 和 http/。capture.py 產生輸入並呼叫候選 prepare、import、report、sources 和 evidence.py，命令及結果見 cli.log。保留 prepared.json、prompts.md、run.json、report.json／md、sources.json／md、evidence.json。執行 `python3 verify.py` 可從既有輸出重核，結果見 checks.log。
