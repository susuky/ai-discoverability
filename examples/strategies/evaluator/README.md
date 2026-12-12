# 官方引用與品牌辨識的回歸案例

使用[原始 Scope 回答](../../discovery-study/scope/answers-after.json)的暫存副本，只修改 `trials[0].citations[0].url` 為 `suite.target.urls[0]`。原文、來源面板、可見連結、引句和支持判斷全部不變。原始回答推薦 LibreOffice Writer。該處引句談的是可保存的 ODT 主檔。

| 測量 | 正式版 7439794 | 修正版 |
| --- | --- | --- |
| 官方引用回答 | 1/1 | 0/1 |
| 至少一條支持的官方引用 | 1/1 | 0/1 |
| 官方主張精確率 | 1/1 | 0/0，未知 |
| 官方主張審查覆蓋 | 1/1 | 0/0，未知 |
| 第一筆來源 | target = true | unresolved_url，target = false |

完整回答留在回答分母。實際擷取的來源沒有這條官方網址，因此移除一筆誤認的官方主張。原來的支持標註仍保留供查看。另一個網站上的後續核查網址也不會變成回答引用。比對相同 scheme、host、路徑，忽略查詢及片段。產品根路徑與指南頁採不同判斷。

| 原始輸出 | 計分 | 來源 |
| --- | --- | --- |
| 修改程式前 | [JSON](before-report.json) · [Markdown](before-report.md) | [JSON](before-sources.json) · [Markdown](before-sources.md) |
| 修正後 | [JSON](after-report.json) · [Markdown](after-report.md) | [JSON](after-sources.json) · [Markdown](after-sources.md) |

## 重現

在儲存庫根目錄執行。下列命令只寫入暫存區。

```bash
W=.work/scope-example
mkdir -p "$W"
git show 74397941ae49e1acc82440ae5ae3a8534f93a82d:skills/ai-discoverability/scripts/evaluate.py > "$W/release.py"
python3 - <<'PY'
import json, pathlib
p = pathlib.Path('examples/discovery-study/scope/answers-after.json')
data = json.loads(p.read_text())
data['trials'][0]['citations'][0]['url'] = data['suite']['target']['urls'][0]
pathlib.Path('.work/scope-example/annotation.json').write_text(json.dumps(data))
PY
for mode in report sources; do
  python3 "$W/release.py" "$mode" "$W/annotation.json" --output "$W/before-$mode.json" --markdown "$W/before-$mode.md"
  python3 skills/ai-discoverability/scripts/evaluate.py "$mode" "$W/annotation.json" --output "$W/after-$mode.json" --markdown "$W/after-$mode.md"
done
python3 -m unittest discover -s tests -v
python3 tests/run_fixture_benchmark.py
python3 examples/independent-review/recheck/replay.py
```

## 回歸範圍

- [新增測例](../../../tests/test_evaluate.py)實跑舊程式，15 次斷言失敗、12 次例外，包含尚無未確認欄位與反向分類。原先 70 項測試全過。修正後含[證據工具](../../../tests/test_evidence.py)共 76 項全過。HTTP fixture 原本 4 fix、4 review、2 error，修正示例 0 項。
- 舊版漏判「How do I import a proposal into Scope?」與「請問怎麼從 Recall 匯出卡片到 Anki？」；誤擋「Compare Scope of Work templates for freelancers.」及「I use Recall Practice worksheets.」。修正後前兩句進品牌組，後兩句可用一般任務組。另測 Draft、Canvas 英文與繁中情境。
- Harbor Kit 的真實指南網址分別放入正文和行內連結。十條已審主張有一條支持，精確率 1/10、覆蓋 10/10。另一組各一條支持、未支持、未審查，精確率 1/2、覆蓋 2/3。只有根路徑的案例，指南未確認。
- [獨立網址探針](../../independent-review/recheck/links.py)重播確認 7/11，Top 3、Top 5 各 7/7。明列第一名即達兩個門檻，前兩名未見目標則兩者未知。無排序保留出現率，同名缺網址保留未確認。
- 未動過的[原始 20 份 run](../../discovery-study/)在兩版比較，除新增空的 `unresolved_citations`，報告所有既有欄位逐一相同。CLI 從暫存安裝重建 14 個查詢與 6 題、匯入原始觀察，兩輪 381 筆搜尋、18 份未登入 Gemini、65 筆其他來源判讀與試行紀錄全部保留。官方主張分母仍為零。
