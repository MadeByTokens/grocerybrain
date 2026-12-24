"""Update the website's data: download, calculate, check, publish into frontend/data/.

python3 backend/update.py              everything, but stop before publishing (dry run)
python3 backend/update.py --publish    also replace frontend/data/ (only if every check passes)
Add --no-download to reuse the files in data/raw/.   Nothing is committed or sent anywhere.
"""
import pathlib, shutil, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parents[1]; S = ROOT / "backend/scripts"; RAW = ROOT / "data/raw"; SITE = ROOT / "frontend/data"
sys.path.insert(0, str(S)); from check_release import check
STATCAN = "https://www150.statcan.gc.ca/n1/tbl/csv/"

def download(name):
    """Keep the old file unless the new one is complete and not much smaller. The replaced file is kept as *.previous."""
    old, tmp = RAW / name, RAW / (name + ".part")
    # curl, not urllib: StatCan refuses Python's default client name, and urllib can hang for a long time on broken IPv6
    subprocess.run(["curl", "-fsSL", "--retry", "2", "--connect-timeout", "15", "--max-time", "120", "-o", str(tmp), STATCAN + name], check=True)
    if zipfile.ZipFile(tmp).testzip() is not None: raise SystemExit(f"{name}: damaged download")
    if old.exists():
        if old.read_bytes() == tmp.read_bytes(): tmp.unlink(); return f"{name}: no change"
        if tmp.stat().st_size < .9 * old.stat().st_size: raise SystemExit(f"{name}: much smaller than last time, look at {tmp}")
        old.replace(RAW / (name + ".previous"))
    tmp.replace(old); return f"{name}: updated"

def download_flyers():
    """Flyer prices are an extra: when this fails, say so and go on. Old ones disappear from the site by themselves."""
    old, tmp = RAW / "lowtein/ca-prices.csv", RAW / "lowtein/ca-prices.csv.part"; old.parent.mkdir(exist_ok=True)
    got = subprocess.run(["curl", "-fsSL", "--retry", "2", "--connect-timeout", "15", "--max-time", "60", "-o", str(tmp), "https://lowtein.com/data/ca-prices.csv"])
    if got.returncode or not tmp.read_text(encoding="utf-8").startswith("cut,label,unit,") or len(tmp.read_text(encoding="utf-8").splitlines()) < 20: return "flyers: NOT updated, the download failed or looks different"
    if old.exists(): old.replace(old.with_name("ca-prices.csv.previous"))
    tmp.replace(old); return "flyers: updated"

def main(args):
    if set(args) - {"--publish", "--no-download"}: raise SystemExit(__doc__)
    RAW.mkdir(parents=True, exist_ok=True)
    if "--no-download" not in args:
        with ThreadPoolExecutor(3) as ex: extra = ex.submit(download_flyers); print(*ex.map(download, ("18100245-eng.zip", "18100004-eng.zip")), extra.result(), sep="\n")
    subprocess.run([sys.executable, str(S / "build_staples.py")], check=True, stdout=subprocess.DEVNULL)
    with tempfile.TemporaryDirectory(dir=ROOT / "frontend") as t:       # same disk, so the swap below is instant
        new = pathlib.Path(t) / "data"; subprocess.run([sys.executable, str(S / "build_release.py"), str(new)], check=True)
        bad = check(new, SITE)
        if bad: print("REFUSED. The site keeps its current data.", *bad, sep="\n- "); return 1
        if "--publish" not in args: print("All checks passed. Nothing replaced: add --publish."); return 0
        if SITE.exists(): SITE.rename(pathlib.Path(t) / "old")
        new.rename(SITE); print("All checks passed. frontend/data/ replaced. Review with: git diff --stat")
    return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
