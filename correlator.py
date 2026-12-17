import os, json, subprocess, time
from collections import defaultdict

start_time = time.time()
target_dir = "dataset_dummy"

cmd = ["exiftool", "-j", "-r", target_dir]
raw_out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
metadata_list = json.loads(raw_out)

user_map = defaultdict(list)
risk_report = []

identity_fields = ["Author", "Artist", "CreatorTool", "LastModifiedBy"]

for item in metadata_list:
    filepath = item.get("SourceFile", "")
    if ".git" in filepath:
        continue
    score = 0
    findings = []

    for field in identity_fields:
        if field in item and item[field] not in ["", "None"]:
            val = str(item[field])
            user_map[val].append(filepath)
            score += 2
            findings.append(f"Identitas ({field}: {val})")

    title = str(item.get("Title", ""))
    if "C:\\" in title or "/home/" in title:
        score += 3
        findings.append(f"Internal Path ({title})")

    if "GPSPosition" in item:
        score += 3
        findings.append(f"Koordinat GPS ({item['GPSPosition']})")

    creator = str(item.get("Creator", ""))
    if "2016" in creator or "6.4" in creator:
        score += 1
        findings.append(f"Software Version ({creator})")

    status = "AMAN (Tersanitasi)" if score == 0 else ("TINGGI" if score >= 5 else "SEDANG/RENDAH")
    risk_report.append((filepath, score, status, findings))

git_leaks = []
repo_path = os.path.join(target_dir, "repo_internal")
if os.path.exists(repo_path):
    log_out = subprocess.check_output(["git", "-C", repo_path, "log", "-p"], text=True)
    for line in log_out.splitlines():
        if line.startswith("+") and ("DB_PASS" in line or "DB_HOST" in line):
            git_leaks.append(line[1:])
        if line.startswith("Author:"):
            author_name = line.split("Author:")[1].split("<")[0].strip()
            user_map[author_name].append(repo_path + " (Git History)")

elapsed = round(time.time() - start_time, 3)

print("=== HASIL KORELASI & SKORING RISIKO METADATA ===")
for fpath, sc, st, fnd in sorted(risk_report, key=lambda x: x[1], reverse=True):
    print(f"[{st}] Skor: {sc}/10 | File: {fpath}")
    for f in fnd:
        print(f"   -> {f}")

print("\n=== KEBOCORAN RIWAYAT REPOSITORI GIT ===")
for leak in git_leaks:
    print(f"[KRITIS] Ditemukan di commit history: {leak}")

print("\n=== PETA KORELASI ENTITAS LINTAS-ARTEFAK ===")
for user, files in user_map.items():
    print(f"Entitas '{user}' terdeteksi pada {len(set(files))} aset:")
    for f in set(files):
        print(f"   - {f}")

print(f"\nTotal waktu pemrosesan otomatis: {elapsed} detik")
