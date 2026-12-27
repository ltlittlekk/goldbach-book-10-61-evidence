"""Check the three historical manifests. Optional clean Lean replay, without upload."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parent
LEAN = ROOT / "lean"
MOD = "Conjectures.Cuts.Refute9d23e16de781e80561548adf"
TASK = "L-book-problems-book-152-problem-10-61"
STATEMENT = "7f8a0b231360c70f5d370aa6011922158be9d35df0e5702318f2317f25c3a271"
REPORT = ("Bugeaud.theorem_1_2_weyl", "P61.refute_of_laws", MOD,
          "P61.Base.Seed.First.uniform_fourier", "P61.Base.Seed.First.actual_moments",
          "P61.Base.Seed.First.packet_product", "P61.Base.PhaseCost.large_laws",
          "P61.Base.PhaseCost.exists_laws")
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest(version, files):
    kind = "manuscript" if version == 1 else "lean"
    rows = [{"alias": f"{kind}-{i:03d}", "bytes": len(data), "sha256": digest(data)}
            for i, data in enumerate(files, 1)]
    data = {"task_id": TASK, "statement_utf8_sha256": STATEMENT, "files": rows,
            "claim": "refute", "format": "goldbach-book-evidence-v1"}
    stored = json.loads((ROOT / f"EVIDENCE-v{version}.json").read_bytes())
    check(data == stored, f"Mismatch with the v{version} manifest")
    print(f"v{version}: {len(rows)} files, {sum(row['bytes'] for row in rows)} bytes, verified")


def verify():
    statement = (ROOT / "statement.txt").read_bytes()
    check(digest(statement) == STATEMENT, "Statement changed")
    manuscript = ROOT / "manuscripts"
    manifest(1, [(manuscript / name).read_bytes() for name in
                 ("General22.md", "Coupling22.md", "Review22.md")])
    src = {p.relative_to(LEAN).as_posix(): p.read_bytes()
           for p in (LEAN / "Conjectures").rglob("*.lean")}
    check(len(src) == 106, "Expected 106 Lean sources")
    current = [src[path] for path in sorted(src)]
    manifest(3, current)
    before = []
    for key, data in sorted(src.items()):
        if "/Weyl/" in key or key.endswith("/Finish.lean"):
            m = re.fullmatch(rb"((?:import [\w.]+\n)+)(/-\n.+?\n-/\n)(.*)", data, re.S)
            check(m, "Missing licence block in " + key)
            data = m[2] + m[1] + m[3]
        before.append(data)
    check(sum(x != y for x, y in zip(current, before)) == 9, "Expected nine moves")
    manifest(2, before)
    entry = src[MOD.replace(".", "/") + ".lean"]
    header = b"theorem " + MOD.encode() + b" : \xc2\xac (" + statement + b") := by\n"
    check(entry.count(header) == 1, "Negation does not match the frozen statement")
    return src, statement.decode("utf8")


def order(src):
    modules = {path[:-5].replace("/", "."): path for path in src}
    done, active, result = set(), set(), []

    def visit(name):
        if name in done:
            return
        check(name in modules and name not in active, "Unknown or cyclic import " + name)
        active.add(name)
        path = modules[name]
        for item in re.findall(rb"^import ([\w.]+)$", src[path], flags=re.M):
            dep = item.decode("ascii")
            if dep != "Mathlib" and not dep.startswith("Mathlib."):
                visit(dep)
        active.remove(name)
        done.add(name)
        result.append(path)

    visit(MOD)
    check(len(done) == len(src), "Found an unreachable module")
    return result


def run_lean(files, statement):
    version = subprocess.check_output(["lean", "--version"], cwd=LEAN, encoding="utf8")
    check("version 4.36.0," in version, "Use the pinned Lean toolchain")
    print(version.strip())
    with tempfile.TemporaryDirectory(prefix="pisot61-") as tmp:
        out = Path(tmp).resolve()
        env = os.environ.copy()
        env["LEAN_PATH"] = os.pathsep.join(filter(None, [str(out), env.get("LEAN_PATH")]))

        def build(base, path, audit=False):
            target = out / Path(path).with_suffix(".olean")
            target.parent.mkdir(parents=True, exist_ok=True)
            cmd = ["lean", "-j", "1", "-o", str(target), path]
            r = subprocess.run(cmd, cwd=base, env=env, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, encoding="utf8", errors="replace")
            if audit or r.returncode:
                print(r.stdout, end="")
            r.check_returncode()
            return r.stdout

        # Freeze the proposition before importing any of the proof modules.
        frozen = "import Mathlib\n\ndef Frozen61 : Prop := " + statement + "\n"
        (out / "Frozen.lean").write_bytes(frozen.encode("utf8"))
        # Resolve the dependency paths against lean/, including relative Lake entries.
        env["LEAN_PATH"] = os.pathsep.join(str((LEAN / p).resolve())
                                          for p in env["LEAN_PATH"].split(os.pathsep) if p)
        build(out, "Frozen.lean")
        for i, path in enumerate(files, 1):
            print(f"{i:3d}/{len(files)} {path}", flush=True)
            build(LEAN, path)
        audit = f"import Frozen\nimport {MOD}\n\nexample : ¬ Frozen61 := {MOD}\n"
        audit += "".join(f"#print axioms {name}\n" for name in REPORT)
        (out / "Audit.lean").write_bytes(audit.encode("utf8"))
        output = build(out, "Audit.lean", audit=True)
        rows = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]+)\]", output)
        check([n for n, _ in rows] == list(REPORT), "Missing or unexpected axiom report")
        for name, ax in rows:
            check(set(map(str.strip, ax.split(","))) <= AXIOMS, f"Unexpected axiom for {name}")
        print("Lean replay, frozen proposition and eight axiom reports passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="also recompile with Lean and mathlib")
    args = parser.parse_args()
    sources, statement_text = verify()
    ordered = order(sources)
    print(f"The entry negates the registered statement. The dependency graph covers {len(ordered)} files.")
    if args.lean:
        run_lean(ordered, statement_text)
