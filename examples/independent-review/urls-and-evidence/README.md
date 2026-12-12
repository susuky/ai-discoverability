# 英文與繁體中文引用判定：三輪獨立審查

這組公開資料保存新代理在未閱讀作者結論前提出的輸入、預期判定、首次失敗與修正後結果。測試回答與品牌皆為**人工建立的測試資料**；真實搜尋與推薦觀測另見 [曝光策略研究](../../strategies/)。

## 已觀察的結果

| 審查 | 首次結果 | 找到的問題 | 修正與重驗 |
|---|---:|---|---|
| 第一輪 | 69/82 通過 | JSON 的後續驗證網址混入回答引用；Markdown 顯示文字冒充連結；括號、繁中標點與雙斜線路徑；行內繁中文字及未編碼中文 href | 同一套 82 項全部通過 |
| 第二輪 | 25/26 引用案例通過 | 全形冒號後的中文句子被算入網址 | 修正網址結束位置；保留首次失敗 |
| 第三輪 | 8/8 新回答判定通過 | 新的英／繁中網址正反案例與不同分母 | 4 個支持、3 個不支持、3 個未審查引用，正確率 4/7、覆蓋率 7/10；中文連結 HTTP 操作通過 |

第一輪另含來源檢查及 HTTP 的多個斷言，因此 82 是該輪比較器記錄的檢查數。第二、三輪使用新內容重驗，保留各自的分母。

判定改變的實際含義：

- 回答中的實際引用連結決定來源身分。後續探測的 `checked_url`、`verificationUrl` 與 `probe` 留在原始觀測中。
- Markdown 連結以實際 href 判定，顯示文字保持原樣。
- 根目錄與指南頁維持各自的網址。Harbor Kit 正向案例使用真正的 `/harbor/guide`。
- `report`、`sources`、JSON 與 Markdown 使用相同的產品身分判定。
- 已審查引用進入引用正確率分母；所有引用進入審查覆蓋率分母。未審查項目保留獨立狀態。

## 重播

在 Repository 根目錄執行：

```bash
python3 examples/independent-review/urls-and-evidence/replay.py
```

程式將目前 Skill 放入新的暫存工作目錄，重做 CLI 的 prepare、import、report、sources 與本機 HTTP 證據流程，保留每段輸出。只使用 Python 標準函式庫；本機測試伺服器隨程序結束。

也可指定已安裝的 Skill：

```bash
python3 examples/independent-review/urls-and-evidence/replay.py \
  --skill /path/to/installed/ai-discoverability \
  --output /tmp/independent-review-new
```

查看原始失敗版本：

```bash
python3 examples/independent-review/urls-and-evidence/replay.py \
  --round first \
  --skill examples/independent-review/urls-and-evidence/versions/initial
```

此命令應重現失敗並回傳非零狀態。第二份歷史版本 `versions/urls-repaired` 保留全形冒號修正前的程式。

## 原始證據

- [第一輪審查](first-review.md)、[首次結果](records/first/checks.json)、[原始失敗](records/first/failures.json)、[修正後結果](records/repaired/checks.json)。
- [第二輪審查](second-review.md)、[完整輸入](records/second-review/captures.json)、[預期值](records/second-review/predictions.json)、[首次輸出](records/second-review/independent.log)。
- [第三輪審查](third-review.md)、[完整輸入](records/third-review/captures.json)、[JSON 報告](records/third-review/report.json)、[逐項檢查](records/third-review/checks.log)。
- [可重播的獨立測試](drivers/)與[兩個修正前版本](versions/)。

審查原文保留當時的工作路徑與描述；上列連結是公開資料的位置。原始輸入、回答與首次失敗均未回寫。
