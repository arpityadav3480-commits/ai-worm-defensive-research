#!/usr/bin/env python3
"""
validate_detections.py - reproducible validation harness for Task 3 detection content.

Runs three checks and writes results under evidence/output/:
  1. sigma check   - all Sigma rules are schema-valid (0 errors/issues)
  2. YARA test     - the Topic-1 rule matches a crafted test artifact and NOT a benign file
  3. sigma convert - rules compile to real Splunk SPL (proves they are usable, not just syntactic)

Safe by design: no malware is run. The YARA "suspicious" input is an inert text
fixture that merely contains indicator strings. Run from the repo root:

    python -I tools/validate_detections.py

Requires: yara-python, sigma-cli, pysigma-backend-splunk (pip install).
"""
import subprocess, sys, glob, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "evidence", "output")
os.makedirs(OUT, exist_ok=True)
RULES = sorted(glob.glob(os.path.join(ROOT, "topics", "*", "detection", "*.yml")))
YARA_RULE = os.path.join(ROOT, "topics", "01-ai-container-network-worm",
                         "detection", "container-network-worm.yar")
FIX = os.path.join(ROOT, "evidence", "fixtures")


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def check_sigma():
    rc, out = run(["sigma", "check", *RULES])
    ok = "0 errors, 0 condition errors and 0 issues" in out
    write("01_sigma_check.txt", out)
    return ok, "sigma check: " + ("PASS (0 errors, 0 issues)" if ok else "FAIL")


def check_yara():
    import yara
    rule = yara.compile(YARA_RULE)
    benign = rule.match(os.path.join(FIX, "benign_entrypoint.sh"))
    susp = rule.match(os.path.join(FIX, "suspicious_artifact.txt"))
    ok = (not benign) and bool(susp)
    lines = [
        "YARA rule: " + os.path.basename(YARA_RULE),
        "compiled: OK",
        f"benign_entrypoint.sh    -> {'MATCH '+benign[0].rule if benign else 'no match (expected clean)'}",
        f"suspicious_artifact.txt -> {'MATCH '+susp[0].rule if susp else 'no match'}",
        "",
        "RESULT: " + ("PASS (fires on test artifact only)" if ok else "FAIL"),
    ]
    write("02_yara_test.txt", "\n".join(lines) + "\n")
    return ok, "YARA test: " + ("PASS" if ok else "FAIL")


def check_convert():
    blocks = []
    all_ok = True
    for r in RULES:
        rc, out = run(["sigma", "convert", "-t", "splunk", "--without-pipeline", r])
        spl = "\n".join(l for l in out.splitlines()
                        if l.strip() and "Parsing" not in l)
        ok = rc == 0 and spl.strip() != ""
        all_ok = all_ok and ok
        blocks.append(f"### {os.path.relpath(r, ROOT)}\n{'OK' if ok else 'FAIL'}\n{spl}\n")
    write("03_sigma_convert_splunk.txt", "\n".join(blocks))
    return all_ok, "sigma convert -> Splunk: " + ("PASS (all compile)" if all_ok else "FAIL")


def main():
    results = []
    for fn in (check_sigma, check_yara, check_convert):
        try:
            results.append(fn())
        except Exception as e:  # noqa
            results.append((False, f"{fn.__name__}: ERROR {e}"))
    summary = ["Task 3 detection validation - " +
               datetime.date.today().isoformat(), ""]
    summary += [("[PASS] " if ok else "[FAIL] ") + msg for ok, msg in results]
    overall = all(ok for ok, _ in results)
    summary += ["", "OVERALL: " + ("ALL PASS" if overall else "SEE FAILURES ABOVE")]
    text = "\n".join(summary) + "\n"
    write("00_summary.txt", text)
    print(text)
    sys.exit(0 if overall else 1)


if __name__ == "__main__":
    main()
