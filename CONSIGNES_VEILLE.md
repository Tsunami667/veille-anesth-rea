# Consignes de la veille scientifique hebdomadaire

*Ce fichier est relu à chaque édition. Tu peux le modifier librement pour ajouter des revues, changer de priorités ou de format.*

## Lecteur
Médecin anesthésiste-réanimateur, en France. Il lit en français et veut une lecture critique, pas un simple résumé.

## Période
Les articles publiés (en ligne ou dans un numéro) **pendant la semaine écoulée, du lundi au dimanche**. L'édition du lundi couvre la semaine qui s'est terminée la veille. Dans l'en-tête, l'écrire ainsi : « semaine du lundi 2 au dimanche 8 novembre 2026 ». Avant de rédiger, relis les éditions précédentes pour ne pas reprendre un article déjà traité. Exception : une publication définitive ou une donnée nouvelle importante sur un article déjà vu.

## Sources à balayer
- **Revues généralistes** : NEJM, JAMA, Lancet, BMJ, JAMA Network Open, Nature Medicine.
- **Réanimation** : Intensive Care Medicine, Critical Care, Critical Care Medicine, AJRCCM, Lancet Respiratory Medicine, Chest, Annals of Intensive Care, Journal of Critical Care, Resuscitation, Shock.
- **Anesthésie** : Anesthesiology, British Journal of Anaesthesia, Anaesthesia, Anesthesia & Analgesia, European Journal of Anaesthesiology, Anaesthesia Critical Care & Pain Medicine (ACCPM, SFAR), Regional Anesthesia & Pain Medicine, Journal of Clinical Anesthesia.
- **Transversal** :
  - Nutrition : Clinical Nutrition, JPEN.
  - Néphrologie : CJASN, KI, avec un angle IRA ou EER.
  - Infectiologie : CID, JAC, avec un angle sepsis ou antibiothérapie.
  - Transfusion et hémostase : Blood, Transfusion.
  - Neurologie : Neurocritical Care.
  - Cardiologie : Circulation, EHJ Acute CV Care, avec un angle choc ou ACR.
  - Chirurgie : JAMA Surgery, Annals of Surgery, BJS, avec un angle périopératoire.
  - Douleur, obstétrique (IJOA) et pédiatrie (Pediatric Anesthesia, PCCM).
- **Agrégateurs pour repérer les articles** : PubMed (requêtes sur les 7 derniers jours), Critical Care Reviews, The Bottom Line, PulmCCM, sommaires « online first » des revues, communiqués des congrès (SFAR, SRLF, ESICM, ESAIC, ASA, SCCM).

## Quels articles retenir
- Viser **15 à 30 articles par semaine**, petits ou gros, dès qu'ils sont pertinents pour la pratique.
- Inclure :
  - les essais randomisés, y compris monocentriques ;
  - les grosses cohortes ;
  - les méta-analyses ;
  - les recommandations ;
  - les analyses secondaires d'essais majeurs ;
  - les études physiologiques originales ;
  - les études françaises.
- Exclure :
  - les cas cliniques ;
  - les protocoles sans résultats ;
  - les études in vitro ou animales, sauf rupture majeure.

## Format de chaque édition
Une page HTML (date du jour de l'édition). Elle reprend **exactement** la mise en page de l'édition la plus récente : même CSS, mêmes polices, mêmes composants (encadré « à ne pas rater », fiches d'article avec puces de thème, étoiles, colonnes ✅/❌, encadré « En pratique »). Garder `<title>Veille Anesth-Réa</title>`. Ne remplacer que le contenu. La page est ensuite publiée sur le lien fixe https://claude.ai/artifact/Wn6E1e1QmTyp1bCtBjKATY.

La page a quatre onglets :
- **« Veille de la semaine »**, refait chaque semaine. En haut, un menu « Édition affichée » permet de relire toutes les éditions précédentes.
- **« Recommandations »** : une bibliothèque de liens vers les recos SFAR, SRLF, SPILF, etc., rangées par thème, avec un champ de recherche. Ses données sont dans `donnees/recos.json`.
- **« Fiches réflexes »** : les aides cognitives de la SFAR, rangées par situation, avec un lien direct vers le PDF de chaque fiche. Leurs données sont dans `donnees/fiches.json`.

Chaque semaine, la tâche vérifie les pages de recommandations de la SFAR, de la SRLF et de la SPILF, ainsi que la page des aides cognitives de la SFAR, et ajoute ce qui est nouveau. Chaque reco nouvelle ou mise à jour apparaît à deux endroits :
- dans le tableau « 🆕 Nouveautés », tout en haut de l'onglet Recommandations (champ `nouveautes` de `recos.json`) ;
- dans un encart vert placé juste sous « 🚨 À ne surtout pas rater » dans la veille de la semaine, qui résume très brièvement ce qui change.

Un quatrième onglet, **« ALR »**, permet de chercher par zone opérée ou par bloc. Chaque fiche donne les chirurgies, la dose, les astuces et pièges, la zone anesthésiée, une vraie échographie et la coupe anatomique correspondante. Ses données sont dans `donnees/alr.json` ; ses images (alr-images/…) sont déjà publiées avec la page. La veille hebdomadaire n'y touche pas.

Avant chaque publication, le script `outils/assembler_cloud.py` recopie `recos.json`, `fiches.json` et `alr.json` dans la page et y intègre les éditions précédentes.

**Fichiers du dépôt** : `CONSIGNES_VEILLE.md` (ce fichier), `outils/assembler_cloud.py`, `page/actuelle.html` (dernière page publiée), `donnees/` (recos.json, fiches.json, alr.json) et `editions/` (contenu de chaque édition).

L'onglet « Veille de la semaine » est construit ainsi :

1. **🚨 À ne surtout pas rater** (1 à 3 articles, ou « rien d'incontournable cette semaine » si c'est le cas). Pour chacun, 2 lignes : pourquoi il change ou pourrait changer la pratique.
2. **Sections** : Réanimation · Anesthésie · Périopératoire et transversal · Nutrition · Autres. Dans chaque section, classer les articles par pertinence. Pour chaque article :
   - **Titre en français**, avec le titre original, la revue, la date et un lien (DOI ou PubMed).
   - **Type d'étude et niveau de preuve** (essai randomisé multicentrique, cohorte rétrospective, etc.).
   - **Résumé** en 3 à 5 lignes : question, population, intervention, critère principal, résultat chiffré.
   - **✅ Atouts** : méthodologie, effectif, aveugle, pertinence du critère, validité externe, etc.
   - **❌ Défauts** : biais, effectif, critère de substitution, monocentrique, arrêt précoce, analyses post hoc, conflits d'intérêts, transposabilité à la France, etc.
   - **💬 En pratique** : une phrase de conclusion.
   - **Note** : ⭐⭐⭐ à lire en entier · ⭐⭐ abstract et discussion · ⭐ à connaître.
3. **Recherches effectuées** : la liste des revues et agrégateurs réellement consultés, et ceux qui étaient inaccessibles.
4. **Sources** : liens.

## Honnêteté
- Ne jamais inventer un article, un chiffre ou un DOI.
- Si seul l'abstract ou une source secondaire était accessible, l'indiquer (par exemple « d'après l'abstract »).
- En cas de doute sur un chiffre, le signaler plutôt que de deviner.
