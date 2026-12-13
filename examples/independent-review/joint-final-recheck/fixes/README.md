# 歧義詞義在收題前固定

新 Reviewer 的[原始判決](../review.md)保留 50 句陌生與既有案例、六句訂價問題的錯誤結果及當時程式快照。六句合成推薦被誤算為非品牌 6／6。

## 修改與使用

`prepare` 收到含普通詞產品名的非品牌問題時，要求評測者先讀完整原句。普通詞義在題庫標記 `ambiguous_name_usage: "common"`；產品問題放入 branded。混合兩種詞義也歸 branded。指引要求代理自己完成這項判讀，問題原文保持不變；輸出給回答者的 prompts 檔只包含問題本身。明示產品 URL 和 repository 仍優先識別品牌。

原有 run 的重播維持原始分類與資料；建立下一輪 run 時，詞義判定隨題庫固定。這項修改補上六個陌生句型暴露的共同缺口，不以追加訂價關鍵字決定未知句義。

## 實際重播

- [50 句原文及各自凍結後的題目](meaning-results.json)：一般材料問題可保存於非品牌組，產品問題保存於 branded，未做判定的非品牌重疊先返回明確操作方式。
- [六個原合成回答](corrected-run.json)全部匯入；[修後報表](corrected-report.md)將它們留在品牌觀測，非品牌出現／前三／前五的分母皆為 0。原 6／6 錯誤報表保留在 `../wt/impact/`。
- 89 個測試、HTTP benchmark、既有獨立重播及十組歷史觀測重算通過。[命令、時間與退出碼](checks.json)。原先七組公開後測的 JSON 數值保持不變。
- 程式與公開安裝接續由新的獨立代理驗收。本頁記錄作者重播結果。

從儲存庫根目錄執行：

```bash
python3 examples/independent-review/joint-final-recheck/fixes/verify-meaning.py
python3 examples/independent-review/joint-release/fixes/verify-fixes.py
python3 -m unittest discover -s tests -v
python3 tests/run_fixture_benchmark.py
python3 examples/independent-review/recheck/replay.py
```
