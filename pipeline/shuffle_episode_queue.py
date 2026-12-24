"""Regenerate the deterministic mixed queue snapshot and pending-episode report."""
import argparse, glob, json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EP=os.path.join(ROOT,"episodes"); Q=os.path.join(EP,"queue_order.json"); S=os.path.join(EP,"state.json"); R=os.path.join(EP,"QUEUE.md")
def _rank(seed, episode_id):
 h=2166136261
 for byte in f"{seed}:{episode_id}".encode("utf-8"):h=((h^byte)*16777619)&0xffffffff
 return h
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--seed",default=None);a=p.parse_args(argv)
 old=json.load(open(Q,encoding="utf-8")) if os.path.exists(Q) else {};seed=a.seed or old.get("seed") or "curiokids-mixed-queue-v1"
 eps=[]
 for f in glob.glob(os.path.join(EP,"*","episode.json")):
  try:
   e=json.load(open(f,encoding="utf-8"))
   if e.get("status")=="ready":eps.append(e)
  except Exception:pass
 eps.sort(key=lambda e:(_rank(seed,e["id"]),e["id"]));order=[e["id"] for e in eps]
 json.dump({"version":1,"seed":seed,"order":order},open(Q,"w",encoding="utf-8"),ensure_ascii=False,indent=2)
 state=json.load(open(S,encoding="utf-8")).get("episodes",{}) if os.path.exists(S) else {}
 pending=[e for e in eps if (state.get(e["id"],{}) or {}).get("status") not in ("uploaded","published","manual")]
 lines=["# CurioKids mixed release queue","",f"- Seed: {seed}",f"- Ready episodes: {len(eps)}",f"- Pending: {len(pending)}","","## Pending release order",""]
 lines += [f"{i}. {e['id']} — {e.get('title',e.get('slug',''))}" for i,e in enumerate(pending,1)]
 open(R,"w",encoding="utf-8").write("\n".join(lines)+"\n");print(f"Wrote {len(order)} ready episodes; {len(pending)} pending.")
 return 0
if __name__=="__main__":raise SystemExit(main())
