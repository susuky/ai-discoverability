import importlib.util
from urllib.parse import urljoin
from xml.etree import ElementTree

def complete_case436():
    before = json.loads((case / "before/http.json").read_text())
    after = json.loads((case / "after/http.json").read_text())
    spec = importlib.util.spec_from_file_location("audit436", root / "skills/ai-discoverability/scripts/audit.py")
    audit436 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit436)
    def facts(item):
        response = item["response"]["result"]
        body = response["text"]
        record = {"url": item["url"], "status": response["status_code"], "completeResponse": not response["truncated"], "utf8Bytes": len(body.encode("utf-8"))}
        if "html" in response["content_type"]:
            page = audit436.Page()
            page.feed(body)
            anchors = [urljoin(item["url"], link["href"]) for link in page.links]
            citations = []
            for script in page.jsonld:
                data = json.loads(script)
                if isinstance(data, dict):
                    citations.extend(data.get("citation", []))
            record.update({"title": audit436.compact(page.title), "canonical": page.canonicals, "description": page.meta.get("description", []), "robots": page.meta.get("robots", []), "initialTextCharacters": len(audit436.compact(page.text)), "studyLinks": [url for url in anchors if url in ["https://susuky.github.io/productive-ui/cases/training-atlas/", "https://susuky.github.io/productive-ui/cases/kanso/"]], "citations": citations, "allCitationsVisible": all(url in anchors for url in citations)})
        elif item["url"].endswith("sitemap.xml"):
            record["sitemapUrls"] = [el.text for el in ElementTree.fromstring(body).iter() if el.tag.endswith("}loc") or el.tag == "loc"]
        return record
    if len(before) != len(after) or any(left["url"] != right["url"] for left, right in zip(before, after)):
        raise RuntimeError("The retained observations have different URL scopes")
    comparison = [{"url": left["url"], "before": facts(left), "after": facts(right)} for left, right in zip(before, after)]
    save("comparison.json", {"method": "Same six public URLs, same fetch_url method; complete original responses retained. HTML facts parsed using the unchanged shipping Page parser. Response headers are supplied by the separate live CLI audits.", "observations": comparison})
    summaries = {}
    for name in ["atlas", "kanso", "evidence"]:
        report = json.loads((case / "after" / (name + "-sitemap-audit.json")).read_text())
        page = report["pages"][0]
        summaries[name] = {"status": page["status"], "canonical": page["canonical"], "sitemapListed": page["sitemap_listed"], "googlebotNoindex": page["googlebot_noindex"], "bingbotNoindex": page["bingbot_noindex"], "findings": report["findings"], "coverage": report["coverage"]}
    save("after/final-summary.json", summaries)
    reference = root / "skills/ai-discoverability/references/implementation.md"
    previous = (case / "implementation-before.md.txt").read_text()
    proposal = (case / "implementation-proposed.md.txt").read_text().replace("earlier404", "earlier 404")
    proposal = proposal.replace("Verify the built deployment at its real base path, then fetch the public pages after release.", "Verify the built deployment at its real base path, then fetch the public pages after release. For a project hosted under a subpath, pass its actual sitemap URL to the auditor when the origin-root discovery does not include that map; retain the first coverage result and the explicit-sitemap replay.")
    if reference.read_text() != previous:
        raise RuntimeError("Implementation reference changed since the retained input")
    reference.write_text(proposal)
    save("implementation-applied.md.txt", proposal)
    en = root / "README.md"
    block = "The [readable product-study case](examples/productive-ui/product-studies-436/README.md) turns original Atlas/Kanso comparisons into maintained pages with actual images, matched measurements and exact-source judgments in initial HTML. Six matching public URLs are captured before and after; the sitemap grows from 26 to 28 entries. The unchanged auditor reports zero findings on three one-page checks with the project's explicit sitemap. Original default-discovery coverage and the corrected source-link check remain available.\n\n"
    en.write_text(en.read_text().replace("## Keep release claims current\n\n", "## Keep release claims current\n\n" + block))
    zh = root / "README.zh-TW.md"
    text = zh.read_text().replace("最新的 [200 頁公開爬取與索引意圖案例]", "[200 頁公開爬取與索引意圖案例]")
    block_zh = "[可直接閱讀的產品案例](examples/productive-ui/product-studies-436/README.md)把 Atlas／Kanso 的原始對比整理成正式入口，初始 HTML 就包含真實畫面、同條件量測與各版本的獨立判斷。六個相同網址保留發布前後完整回應，sitemap 從 26 增至 28 個入口。未修改的檢查器在明確指定專案 sitemap 後，三個各一頁的檢查均為零 finding；第一次未發現子路徑 sitemap 的涵蓋範圍與來源連結修正都保留。\n\n"
    zh.write_text(text.replace("## 發布版本與實測證據同步\n\n", "## 發布版本與實測證據同步\n\n" + block_zh))
    return {"comparisonUrls": len(comparison), "finalAudits": summaries, "referenceBytesBefore": len(previous.encode()), "referenceBytesAfter": len(proposal.encode()), "cliUnchanged": not subprocess.check_output(["git", "diff", "--", "skills/ai-discoverability/scripts"], cwd=root, text=True)}
