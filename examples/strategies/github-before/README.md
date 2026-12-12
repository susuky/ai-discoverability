# GitHub Repository 搜尋：發布前基準

使用原四產品的 20 個固定問題，以 GitHub REST `search/repositories` 的預設 best match 順序取得第一頁，每頁最多 20 筆。各次真實回傳、時間、查詢和完整 API 資料均保留。這組資料屬於 GitHub Repository 搜尋。

## 觀察結果

| 產品 | 問題數 | 官方入口命中 | 已觀測到的位置 | Top 3 | Top 5 |
|---|---:|---:|---|---:|---:|
| Productive UI | 14 | 2/14 | `productive ui` 第 20；`productive-ui` 第 14 | 0/14 | 0/14 |
| Scope | 2 | 0/2 | 兩題回傳完整空集合 | 0/2 | 0/2 |
| Recall | 2 | 0/2 | 兩題回傳完整空集合 | 0/2 | 0/2 |
| Loomlet | 2 | 0/2 | 兩題回傳完整空集合 | 0/2 | 0/2 |

Productive UI 的兩題品牌檢索皆找到 Repository，品牌命中率為 2/2；12 題類別查詢在前 20 筆未找到官方入口。整組共 280 筆 Repository 結果，20 題都有成功觀測。14 題非空結果只記錄第一頁；其餘六題的 API `total_count` 為零。

[逐題報告](report.md) · [JSON 報告](report.json) · [原始來源索引](sources.json) · [收集方法](method.json) · [當時的 Repository 描述與 topics](repository-profile.json)

## 重播

在 Repository 根目錄，以已設定的 GitHub CLI 執行。每次使用新的輸出目錄：

```bash
python3 examples/strategies/github-search.py \
  --output .work/github-new-observation \
  --label repeated
```

程式先從既有題組產生空白 run，再逐題呼叫實際 API，將真實回傳匯入評測器，輸出 report 與 sources。發生 API 錯誤時保留失敗，後續觀測使用另外的 run。

## 下一個比較時點

兩個 Skill、Work 產品及公開證據正式發布後，使用同一程式、同一組問題和相同第一頁深度重測。Repository 描述與 topics 的改動保存成公開介入紀錄。比較時分別呈現品牌命中、已知位置、Top 3／Top 5 及有效分母。
