# EZPack R Updater - busca ezpack_r.html y lo actualiza (Python 3.14 / IDLE)
import os, re, sys, shutil, locale, urllib.request

# Pon aquí la URL donde publicas la última versión de ezpack_r.html
UPDATE_URL = "https://TU-SERVIDOR/ezpack_r.html"
NAME = "ezpack_r.html"

M = {
 "es": ["Buscando {n}...", "No encontré {n}. Ponlo junto al updater, en Escritorio, Descargas o Documentos.",
        "Encontrado: {p}", "Versión instalada: {a} | Última: {b}",
        "✅ La versión {a} ya está oficialmente actualizada.", "⬆ Actualizando a la versión {b}...",
        "✅ ¡Actualizado! Copia de seguridad: {p}", "❌ Error: {e}", "Configura UPDATE_URL dentro del updater."],
 "en": ["Looking for {n}...", "Could not find {n}. Put it next to the updater, or in Desktop, Downloads or Documents.",
        "Found: {p}", "Installed version: {a} | Latest: {b}",
        "✅ Version {a} is officially up to date.", "⬆ Updating to version {b}...",
        "✅ Updated! Backup: {p}", "❌ Error: {e}", "Set UPDATE_URL inside the updater."],
 "pt": ["Procurando {n}...", "Não encontrei {n}. Coloque junto do updater, na Área de Trabalho, Downloads ou Documentos.",
        "Encontrado: {p}", "Versão instalada: {a} | Última: {b}",
        "✅ A versão {a} já está oficialmente atualizada.", "⬆ Atualizando para a versão {b}...",
        "✅ Atualizado! Backup: {p}", "❌ Erro: {e}", "Configure UPDATE_URL dentro do updater."],
 "fr": ["Recherche de {n}...", "{n} introuvable. Placez-le à côté de l'updater, ou dans Bureau, Téléchargements ou Documents.",
        "Trouvé : {p}", "Version installée : {a} | Dernière : {b}",
        "✅ La version {a} est officiellement à jour.", "⬆ Mise à jour vers la version {b}...",
        "✅ Mis à jour ! Sauvegarde : {p}", "❌ Erreur : {e}", "Configurez UPDATE_URL dans l'updater."],
 "de": ["Suche {n}...", "{n} nicht gefunden. Lege es neben den Updater oder in Desktop, Downloads oder Dokumente.",
        "Gefunden: {p}", "Installierte Version: {a} | Neueste: {b}",
        "✅ Version {a} ist offiziell auf dem neuesten Stand.", "⬆ Aktualisiere auf Version {b}...",
        "✅ Aktualisiert! Sicherung: {p}", "❌ Fehler: {e}", "Setze UPDATE_URL im Updater."],
}

def lang():
    if len(sys.argv) > 1 and sys.argv[1] in M:
        return sys.argv[1]
    try:
        code = (locale.getlocale()[0] or "es")[:2].lower()
    except Exception:
        code = "es"
    return {"sp": "es", "es": "es", "en": "en", "po": "pt", "pt": "pt",
            "fr": "fr", "ge": "de", "de": "de"}.get(code, "es")

def find():
    here = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
    home = os.path.expanduser("~")
    dirs = [here, os.getcwd()]
    for x in ("Desktop", "Downloads", "Documents"):
        dirs += [os.path.join(home, x), os.path.join(home, "OneDrive", x)]
    dirs.append(home)
    for d in dirs:
        p = os.path.join(d, NAME)
        if os.path.isfile(p):
            return p

def version(text):
    m = re.search(r"EZPACK_R_VERSION=([\d.]+)", text)
    return m.group(1) if m else "0.0.0"

def tup(v):
    return tuple(int(x) for x in v.split(".") if x.isdigit())

def main():
    m = M[lang()]
    print(m[0].format(n=NAME))
    p = find()
    if not p:
        print(m[1].format(n=NAME)); return
    print(m[2].format(p=p))
    with open(p, encoding="utf-8") as f:
        a = version(f.read())
    if "TU-SERVIDOR" in UPDATE_URL:
        print(m[8]); return
    try:
        new = urllib.request.urlopen(UPDATE_URL, timeout=20).read().decode("utf-8")
        b = version(new)
        print(m[3].format(a=a, b=b))
        if tup(b) <= tup(a):
            print(m[4].format(a=a)); return
        print(m[5].format(b=b))
        shutil.copy2(p, p + ".bak")
        with open(p, "w", encoding="utf-8") as f:
            f.write(new)
        print(m[6].format(p=p + ".bak"))
    except Exception as e:
        print(m[7].format(e=e))

if __name__ == "__main__":
    main()
    input("\nEnter...")
