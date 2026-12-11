# Created and owned by Shoukhin.
"""Bounded exhaustive cosine search over supplied numeric vectors."""
import argparse,json,math
def unit(v):
    if not isinstance(v,list) or not 1<=len(v)<=4096:raise ValueError("invalid vector dimension")
    if any(type(x) not in (int,float) or not -1e100<=x<=1e100 or not math.isfinite(x) for x in v):raise ValueError("invalid vector element")
    scale=max(abs(x) for x in v)
    if not scale:raise ValueError("zero vector")
    normalized=[x/scale for x in v]
    norm=math.sqrt(math.fsum(x*x for x in normalized))
    return [x/norm for x in normalized]
def search(d):
    if not isinstance(d,dict):raise ValueError("object required")
    query=unit(d.get("query"));docs=d.get("documents");k=d.get("k",10)
    if type(k) is not int or not 1<=k<=10000 or not isinstance(docs,list) or len(docs)>10000 or len(docs)*len(query)>2000000:
        raise ValueError("invalid search size")
    rows=[];seen=set()
    for item in docs:
        if not isinstance(item,dict):raise ValueError("invalid document")
        i=item.get("id")
        if not isinstance(i,str) or not i.strip() or len(i)>200 or i in seen:raise ValueError("invalid ID")
        seen.add(i);v=unit(item.get("vector"))
        if len(v)!=len(query):raise ValueError("dimension mismatch")
        score=max(-1.0,min(1.0,math.fsum(a*b for a,b in zip(query,v))))
        rows.append({"id":i,"score":score})
    rows.sort(key=lambda r:(-r["score"],r["id"]))
    return {"document_count":len(rows),"dimension":len(query),"results":rows[:k]}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("file");a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f:r=search(json.load(f))
        print(json.dumps(r,indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError):p.error("invalid embedding inventory")
if __name__=="__main__":main()
