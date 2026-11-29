"""Bounded collection: 5 Twelve Data credits, 6 Finnhub requests per run.
Run only through the serialized collection workflow; no secrets in outputs."""
import os,json,time,urllib.request,urllib.parse,urllib.error,datetime,pathlib
out=pathlib.Path("market-api-output");out.mkdir(exist_ok=True)
symbols=["NVDA","AAPL","KO","SPY","QQQ"]
def get(provider,path,params):
    base,key,env={"twelve":("https://api.twelvedata.com","apikey","TWELVEDATA_API_KEY"),"finnhub":("https://finnhub.io/api/v1","token","FINNHUB_API_KEY")}[provider]
    token=os.environ.get(env)
    if not token: raise ValueError("missing secret")
    url=base+path+"?"+urllib.parse.urlencode(dict(params,**{key:token}))
    try:
        with urllib.request.urlopen(url,timeout=30) as res: data=json.load(res)
    except urllib.error.HTTPError as e:
        raise ValueError("HTTP "+str(e.code)) from None
    if isinstance(data,dict) and (data.get("status")=="error" or "error" in data):
        code=data.get("code");raise ValueError("provider error "+str(code) if isinstance(code,int) else "provider error")
    return data
def save(name,data):
    (out/(name+".json")).write_text(json.dumps({"retrieved_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"data":data},indent=2))
errors=[]
for i,s in enumerate(symbols):
    if i: time.sleep(13)
    try:
        d=get("twelve","/time_series",{"symbol":s,"interval":"1day","outputsize":500})
        rows=d.get("values",[])
        if not rows or not all(all(k in x for k in ("datetime","open","high","low","close","volume")) for x in rows): raise ValueError("invalid OHLCV")
        save("twelve-"+s+"-daily",d);print(s,"daily rows",len(rows))
    except Exception as e:
        errors.append("twelve "+s+": "+(str(e) if isinstance(e,ValueError) else type(e).__name__))
        if "429" in errors[-1]: break
for s in symbols:
    time.sleep(1.3)
    try:
        d=get("finnhub","/quote",{"symbol":s})
        if not isinstance(d.get("c"),(int,float)) or d["c"]<=0: raise ValueError("invalid quote")
        save("finnhub-"+s+"-quote",d);print(s,"quote OK")
    except Exception as e:
        errors.append("finnhub "+s+": "+(str(e) if isinstance(e,ValueError) else type(e).__name__))
        if "429" in errors[-1]: break
else:
    time.sleep(1.3)
    try:
        d=get("finnhub","/news",{"category":"general"})
        if not isinstance(d,list): raise ValueError("invalid news")
        save("finnhub-news",d)
    except Exception as e: errors.append("finnhub news: "+type(e).__name__)
save("status",{"errors":errors})
for e in errors: print(e)
raise SystemExit(bool(errors))
