import glob

for fpath in glob.glob("/data/data/com.termux/files/usr/lib/**/flet_web/**/*.*", recursive=True):
    if fpath.endswith((".html", ".json", ".js")):
        try:
            txt = open(fpath, encoding="utf-8", errors="ignore").read()
            nuevo = txt.replace("#E91E63", "#1E3A8A").replace("#e91e63", "#1E3A8A").replace("#0175C2", "#1E3A8A").replace("#0175c2", "#1E3A8A")
            if nuevo != txt:
                open(fpath, "w", encoding="utf-8").write(nuevo)
        except Exception:
            pass

print("TEMA AZUL APLICADO EN FLET_WEB OK")
