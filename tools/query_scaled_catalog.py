"""Search a generated SQLite candidate catalog."""
import argparse,json,sqlite3
from pathlib import Path
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("database",type=Path)
    p.add_argument("query",nargs="?",default="")
    p.add_argument("--category")
    p.add_argument("--status",choices=["instruction-draft","generated-candidate"])
    p.add_argument("--limit",type=int,default=25)
    a=p.parse_args()
    if not a.database.is_file(): p.error("Database not found")
    if not 1<=a.limit<=1000: p.error("Limit must be 1–1000")
    sql="SELECT record FROM skills WHERE (instr(lower(name),lower(?))>0 OR instr(lower(description),lower(?))>0)"
    args=[a.query,a.query]
    for field,value in [("category",a.category),("status",a.status)]:
        if value: sql+=f" AND {field}=?";args.append(value)
    sql+=" ORDER BY name LIMIT ?";args.append(a.limit)
    with sqlite3.connect(a.database.resolve().as_uri()+"?mode=ro",uri=True) as db:
        for (record,) in db.execute(sql,args): print(json.dumps(json.loads(record),ensure_ascii=False))
if __name__=="__main__": main()
