#!/usr/bin/env bash
# every level and reading at N 96 for a short while, then the loop contract with a SIGTERM and a resume. Smoke only.
cd "$(dirname "$0")/../../.."; export AMTFLOW_GPULOCK=held; D=${D:-$HOME/amtflow-smoke}; R="python proto/amtflow/run.py"
for c in "n.M1.R1.A1.N96.s0 1" "n.M1b.R1.A1.N96.s0 1" "n.M2b.R1.A1.N96.s0 1" "n.M2b.R1.A2.N96.s0 1" "n.M2a.R1.A1.N96.s0 1" "n.M3.R1.A1.N96.s0 1" "p.M0r2000.R2.A2.N96.s1 1" "n.M0r2000.R3.A1.N96.s0 1" "he4.M0r2000.R1.A1.N96.s1 0.5"; do
  set -- $c; s=$(date +%s); $R $1 --t-end $2 --data $D --fresh > $D.log 2>&1; rc=$?
  echo "== $1 rc=$rc $(( $(date +%s)-s )) s $(tail -n 1 $D.log | cut -c1-200)"
  python - $D $1 <<'PY'
import json,sys
D,i=sys.argv[1:]
d=[json.loads(l) for l in open(f"{D}/streams/{i}/records.jsonl")]
g=[r for r in d if r["name"]=="diag"]
f=lambda v:{k:(v[k] if isinstance(v[k],str) else float(f"{v[k]:.4g}")) for k in ("E","Z","wmax","as_min","Vcav","Vcav_M2a","eps","energy_budget_err","nu_eff_mean","V_floor","E_elastic","tau_max","adet","axial_flux") if k in v}
print("   first",f(g[0]["values"])); print("   last ",f(g[-1]["values"]),"steps",g[-1]["step"])
print("   events",[(r["name"],r["data"].get("reason")) for r in d if r["kind"]=="event" and r["name"]!="start_check"])
PY
done
W=$D/work; rm -rf $W $D/ckpt/x; mkdir -p $W; id=p.M0r2000.R1.A1.N96.s3.chaos
python - <<PY > $W/spec.json
import json; print(json.dumps(dict(run="$id",horizon_tau0=3.0,N=96,seed=3,cfl=0.5,box_fm=4.0,stratum=["M0r2000","R1","A1"],tier="refine",control="chaos",pair_with="p.M0r2000.R1.A1.N96.s3",stage="S1")))
PY
run() { $R run --spec $W/spec.json --root $D/streams --ckpt $D/ckpt/x --status $W/status.json --receipts $W/receipts "$@"; }
rm -rf $D/streams/$id; $R caps
run & sleep 20; pkill -TERM -f "run.py run --spec $W"; wait $!; echo "after SIGTERM rc=$?"; python -c "import json;s=json.load(open('$W/status.json'));print({k:s[k] for k in ('state','t_tau0','horizon_tau0','exit','message')})"
run --resume; echo "resumed rc=$?"; python -c "import json;s=json.load(open('$W/status.json'));print({k:s[k] for k in ('state','t_tau0','horizon_tau0','exit','message','events')})"
python proto/amtstream/amtstream.py verify $D/streams/$id; python proto/amtstream/amtstream.py info $D/streams/$id | tail -n 25
