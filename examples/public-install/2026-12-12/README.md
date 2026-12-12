# 公開 Skill 安裝與完整 CLI 驗收

公開安裝後的 `prepare → import → report → sources` 流程已完成獨立驗收與修正後複驗。

| 受測版本 | 來源與結果 |
| --- | --- |
| `aabd0df1255ae26c676403cdcf6cd412e1093d58` | [第一位獨立 Reviewer](independent/review.md)：10 次核心 CLI 通過，發現 README 的 sources 範例指向未隨 Skill 安裝的研究檔案，以及混合產品報告缺少產品名稱。保留首次失敗。 |
| `839655c154ed7ac7b2bf4c66ea28f01aad799471` | [另一位 Reviewer 的公開安裝複驗](repair-independent/review.md)：8 次 CLI 全部通過，使用同一份匯入檔完成 sources；雙產品報告與來源索引均保留名稱、來源、完整網址和原始分母。 |

真實 Loomlet 觀察與新造的英文、繁體中文 Oriole Deck 案例分開呈現。首次判決、安裝輸出、實際命令、匯出與重播程式均在各目錄中。未提供的 Host Token 與成本保留為 `null`。
