"""Run the next queued experiment and record its raw output.

Rules, enforced here so they do not depend on anyone's discipline:
- Only experiments listed in emergence-lab/queue.txt are considered, in order.
- An experiment is skipped if OUTPUT.txt already exists (each runs once).
- It must have a PREDICTION.md that is committed and unmodified. Otherwise it is
  refused and the reason is recorded.
- At most one experiment per invocation.
- The runner writes raw output only. It never writes a verdict; interpretation
  is done by a human or a Claude instance, later, in RESULTS.md.
- No network access is used or needed. No secrets are read.
"""
import datetime, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXP = ROOT / "emergence-lab" / "experiments"
QUEUE = ROOT / "emergence-lab" / "queue.txt"

def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True).stdout.strip()

def main():
    names = [l.strip() for l in QUEUE.read_text().splitlines() if l.strip() and not l.startswith("#")]
    for name in names:
        d = EXP / name
        out = d / "OUTPUT.txt"
        if out.exists():
            continue
        now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        pred = d / "PREDICTION.md"
        rel = str(pred.relative_to(ROOT))
        header = [f"experiment: {name}", f"runner started (UTC): {now}"]
        if not pred.exists() or not git("log", "-1", "--format=%H", "--", rel):
            out.write_text("\n".join(header + ["REFUSED: no committed PREDICTION.md"]) + "\n")
            print("refused", name); return
        if subprocess.run(["git", "diff", "--quiet", "HEAD", "--", rel], cwd=ROOT).returncode != 0:
            out.write_text("\n".join(header + ["REFUSED: PREDICTION.md has uncommitted changes"]) + "\n")
            print("refused", name); return
        header += [f"prediction commit: {git('log','-1','--format=%H',  '--', rel)}",
                   f"prediction committed (author date): {git('log','-1','--format=%aI','--', rel)}"]
        try:
            r = subprocess.run([sys.executable, "-I", "run.py"], cwd=d, capture_output=True,
                               text=True, timeout=900)
            body = [f"exit code: {r.returncode}", "--- stdout ---", r.stdout.rstrip(), "--- stderr ---", r.stderr.rstrip()]
        except subprocess.TimeoutExpired:
            body = ["TIMED OUT after 900 s"]
        out.write_text("\n".join(header + body) + "\n")
        print("ran", name); return
    print("queue empty")

main()
