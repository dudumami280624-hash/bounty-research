import os, json, urllib.request, urllib.parse, urllib.error
def check(name, base, path, params, secret, key, validate):
    token=os.environ.get(secret)
    if not token:
        print(name+": missing secret"); return False
    try:
        url=base+path+"?"+urllib.parse.urlencode(dict(params, **{key:token}))
        with urllib.request.urlopen(url,timeout=25) as response:
            data=json.load(response)
        ok=validate(data)
        print(name+": "+("PASS" if ok else "FAIL: unexpected response"))
        return ok
    except urllib.error.HTTPError as exc:
        print(name+': HTTP status '+str(exc.code))
        return False
    except Exception as exc:
        print(name+": FAIL "+type(exc).__name__)
        return False
a=check("Twelve Data","https://api.twelvedata.com","/time_series",{"symbol":"AAPL","interval":"1day","outputsize":5},"TWELVEDATA_API_KEY","apikey",lambda d: len(d.get("values",[]))==5 and all(all(k in v for k in ("datetime","open","high","low","close","volume")) for v in d["values"]))
b=check("Finnhub","https://finnhub.io/api/v1","/quote",{"symbol":"AAPL"},"FINNHUB_API_KEY","token",lambda d: isinstance(d.get("c"),(int,float)) and d["c"]>0 and d.get("t",0)>0)
raise SystemExit(0 if a and b else 1)
