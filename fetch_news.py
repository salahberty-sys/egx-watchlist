import json, urllib.request, urllib.parse, time
SYMS = ["EGX30","COMI","ETEL","SWDY","TMGH","HRHO","EFIH","EAST","ORWE","ABUK","MFPC","FWRY","ORAS","SKPC","EKHO","PHDC","TALM","CLHO","JUFO","ESRS","ADIB","CIEB","HELI","OCDI","AMOC","EGAL","BTFH","EFID","EGTS","ELSH"]
def get(sym, lang):
    u = "https://news-headlines.tradingview.com/v2/headlines?client=web&lang=%s&symbol=%s" % (lang, urllib.parse.quote("EGX:"+sym))
    r = urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0"})
    try:
        return json.load(urllib.request.urlopen(r, timeout=20)).get("items", [])
    except Exception as e:
        print("fail", sym, lang, e); return []
items = {}
for lang in ("ar","en"):
    for s in SYMS:
        for it in get(s, lang):
            k = it["id"]
            rel = sorted({x["symbol"].split(":",1)[1] for x in it.get("relatedSymbols",[]) if x["symbol"].startswith("EGX:")})
            if k in items:
                items[k]["syms"] = sorted(set(items[k]["syms"]) | set(rel)); continue
            if not rel: continue
            items[k] = {"id":k,"title":it["title"],"source":it.get("source",""),"published":it["published"],
                "url":"https://www.tradingview.com"+it["storyPath"] if it.get("storyPath") else "","syms":rel,"lang":lang}
        time.sleep(0.2)
out = sorted(items.values(), key=lambda x:-x["published"])[:120]
json.dump({"updated":int(time.time()),"items":out}, open("news.json","w"), ensure_ascii=False, separators=(",",":"))
print(len(out))
