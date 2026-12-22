"""Run the eight-phase numerical study and its independent refinements."""
import csv
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"docs"/"lab"))
from qme import BASE, simulate


def assess(r, end):
    events = [e for e in r["events"] if e[1] <= end]
    a = [math.degrees(abs(e[2])) for e in events if e[0]=="turn" and e[1]>end-200]
    ts = [e[1] for e in events if e[0]=="centre" and e[8]==1 and e[1]>end-200]
    if len(ts) < 60 or len(a)<120:
        return ["", "", "", "", "unresolved"]
    k = BASE["drive_rad_s"]/math.tau
    ratio = k*(ts[-1]-ts[0])/(len(ts)-1)
    phases = [k*(t-ts[0])-i*round(ratio) for i,t in enumerate(ts)]
    span = max(phases)-min(phases)
    spread = max(a)-min(a)
    label = "candidate" if span < 0.05 and spread < 0.1 and r["summary"]["balance_pass"] else "unresolved"
    return [f"{ratio:.8f}",f"{sum(a)/len(a):.6f}",f"{spread:.7f}",f"{span:.8f}",label]


if __name__ == "__main__":
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["phase_deg","refined","end_s","ratio","mean_peak_deg","peak_span_deg",
                     "phase_span_cycles","screen","max_residual_2000s"])
    for phase in range(0,360,45):
        for refined in (False, True):
            r = simulate(dict(BASE, duration_s=2000, phase_deg=phase, refined=refined))
            for end in (1000,2000):
                writer.writerow([phase,refined,end,*assess(r,end),
                                 f'{r["summary"]["max_relative_residual"]:.3g}'])
            sys.stdout.flush()
