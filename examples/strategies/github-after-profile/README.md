# GitHub 公開產品描述修改後觀測

兩個授權 Repository 已更新產品描述與相關 topics；[遠端前後值](../repository-profile/release-2026-12-13.json)逐項保存名稱、描述、topics、官網與時間，修改後再讀取確認。Productive UI 描述明示新建／改善完整產品、可用工具與匿名 Arena，AI Discoverability 描述明示來源研究、頁面改善及結果測量。原有 topics 與官網連結保留。

使用與 [修改前](../github-before/) 完全相同的 20 個問題，透過 GitHub repository search API 的預設 best match 取得第一頁 20 筆。固定問題、方法、全數有序結果、原始回應及 CLI prepare/import/report/sources 產物均保存。這次收集緊接描述修改，網站新版部署另作一組觀測。

| 指標 | 修改前 | 修改後 |
| --- | ---: | ---: |
| 已觀測 | 20/20 | 20/20 |
| 官方入口出現 | 2/20 | 2/20 |
| Productive UI 品牌問題 | 2/2 | 2/2 |
| Productive UI 類別問題 | 0/12 | 0/12 |
| Scope、Recall、Loomlet | 各 0/2 | 各 0/2 |
| productive ui 排名 | 20 | 20 |
| productive-ui 排名 | 14 | 14 |

本次未觀察到排名改善。研究紀錄保留這個結果，下一次在公開頁面改版及有可比較索引狀態時重測。[comparison.json](comparison.json)逐題對照，平台排名維持 GitHub API 的獨立系列。

重做時使用新的輸出目錄：

```bash
python3 examples/strategies/github-search.py --output .work/github-next --source-directory examples/strategies/before --label next
```
