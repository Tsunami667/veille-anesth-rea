#!/usr/bin/env python3
"""Assemblage de la page Veille Anesth-Réa pour la tâche cloud (équivalent de assembler-page.ps1).

La page en ligne contient tout : édition courante entre <!-- DEBUT VEILLE --> et <!-- FIN VEILLE -->,
éditions précédentes en <template class="edition-archive"> entre <!-- DEBUT ARCHIVES … --> et <!-- FIN ARCHIVES -->,
et les données des onglets dans <script type="application/json" id="recos-data|fiches-data|alr-data">.

  python3 assembler_cloud.py extraire  --page page.html --dossier donnees/
      écrit recos.json, fiches.json, alr.json et veille-actuelle.html (contenu VEILLE courant)
  python3 assembler_cloud.py assembler --page page.html --veille nouvelle.html --date AAAA-MM-JJ \
      [--dossier donnees/] --sortie edition.html
      archive l'édition courante, met la nouvelle à sa place, recopie les JSON du dossier s'il est donné.
"""
import argparse
import json
import os
import re
import sys

DV, FV = "<!-- DEBUT VEILLE -->", "<!-- FIN VEILLE -->"
DA, FA = "<!-- DEBUT ARCHIVES", "<!-- FIN ARCHIVES -->"
BLOCS = [("recos.json", "recos-data", "recos"), ("fiches.json", "fiches-data", "fiches"), ("alr.json", "alr-data", "blocs")]
MOIS = {"janvier": 1, "février": 2, "fevrier": 2, "mars": 3, "avril": 4, "mai": 5, "juin": 6, "juillet": 7,
        "août": 8, "aout": 8, "septembre": 9, "octobre": 10, "novembre": 11, "décembre": 12, "decembre": 12}


def stop(msg):
    sys.exit("ERREUR : " + msg)


def lire(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def ecrire(p, s):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)


def veille(html):
    a, b = html.find(DV), html.find(FV)
    if a < 0 or b < a:
        stop("repères DEBUT/FIN VEILLE introuvables")
    return a + len(DV), b


def bloc_json(html, ident):
    ouv = '<script type="application/json" id="%s">' % ident
    a = html.find(ouv)
    if a < 0:
        stop("bloc %s introuvable" % ident)
    a += len(ouv)
    return a, html.find("</script>", a)


def date_publication(corps):
    m = re.search(r"Publiée le\s+\w+\s+(\d{1,2})(?:er|ᵉʳ)?\s+([a-zéèûô]+)\s+(\d{4})", corps)
    if not m or m.group(2) not in MOIS:
        return None
    return "%s-%02d-%02d" % (m.group(3), MOIS[m.group(2)], int(m.group(1)))


def extraire(a):
    html = lire(a.page)
    os.makedirs(a.dossier, exist_ok=True)
    for fichier, ident, cle in BLOCS:
        s, e = bloc_json(html, ident)
        data = json.loads(html[s:e])
        ecrire(os.path.join(a.dossier, fichier), json.dumps(data, ensure_ascii=False, indent=1) + "\n")
        print("OK : %d %s extraites" % (len(data.get(cle, [])), cle))
    s, e = veille(html)
    ecrire(os.path.join(a.dossier, "veille-actuelle.html"), html[s:e].strip() + "\n")
    print("OK : édition courante publiée le", date_publication(html[s:e]) or "(date non trouvée)")
    print("OK : %d édition(s) en archive" % html.count('<template class="edition-archive"'))


def assembler(a):
    html = lire(a.page)
    nouveau = lire(a.veille).strip()
    if DV in nouveau or FV in nouveau or "</template>" in nouveau:
        stop("le fichier --veille doit contenir seulement le contenu de l'édition, sans repères ni </template>")
    if not re.match(r"\d{4}-\d{2}-\d{2}$", a.date):
        stop("--date doit être AAAA-MM-JJ")

    # 1. Archiver l'édition courante (sauf si c'est déjà celle du jour : relance)
    s, e = veille(html)
    courant = html[s:e].strip()
    date_c = date_publication(courant)
    if date_c is None:
        stop("date « Publiée le … » introuvable dans l'édition courante : impossible de l'archiver")
    ident = "ed-" + date_c
    if date_c == a.date:
        print("Relance : l'édition courante est déjà celle du %s, elle est remplacée sans être archivée" % a.date)
    elif 'id="%s"' % ident in html:
        print("Déjà archivée : %s" % ident)
    else:
        m = re.search(r'<span class="label">(.*?)</span>', courant)
        label = re.sub(r"<[^>]+>", "", m.group(1)) if m else date_c
        label = label.replace("Édition hebdomadaire · ", "").replace('"', "&quot;")
        tpl = '<template class="edition-archive" id="%s" data-label="%s">\n%s\n</template>\n' % (ident, label, courant)
        da = html.find(DA)
        if da < 0 or html.find(FA) < da:
            stop("bloc ARCHIVES introuvable")
        fin_com = html.find("-->", da) + 3
        html = html[:fin_com] + "\n" + tpl + html[fin_com:].lstrip("\n")
        print("OK : édition du %s archivée (%s)" % (date_c, label))

    # 2. Nouvelle édition
    s, e = veille(html)
    html = html[:s] + "\n" + nouveau + "\n" + html[e:]
    if date_publication(nouveau) != a.date:
        print("ATTENTION : « Publiée le … » de la nouvelle édition ne correspond pas à --date %s" % a.date)

    # 3. Données des onglets
    if a.dossier:
        for fichier, ident_b, cle in BLOCS:
            p = os.path.join(a.dossier, fichier)
            if not os.path.exists(p):
                continue
            brut = lire(p).strip()
            data = json.loads(brut)
            if "</" in brut:
                stop("%s contient '</', ce qui casserait la page" % fichier)
            s, e = bloc_json(html, ident_b)
            html = html[:s] + "\n" + brut + "\n" + html[e:]
            print("OK : %d %s recopiées" % (len(data.get(cle, [])), cle))

    ecrire(a.sortie, html)
    print("OK : %s écrit (%d Ko, %d édition(s) en archive)" % (
        a.sortie, len(html.encode("utf-8")) // 1024, html.count('<template class="edition-archive"')))


p = argparse.ArgumentParser()
sp = p.add_subparsers(dest="cmd", required=True)
x = sp.add_parser("extraire")
x.add_argument("--page", required=True)
x.add_argument("--dossier", required=True)
y = sp.add_parser("assembler")
y.add_argument("--page", required=True)
y.add_argument("--veille", required=True)
y.add_argument("--date", required=True)
y.add_argument("--dossier")
y.add_argument("--sortie", required=True)
args = p.parse_args()
extraire(args) if args.cmd == "extraire" else assembler(args)
