# 1.1.030 : aide FR / EN, README, LISEZMOI. Usage : python -X utf8 docs_1130.py (ne pas relancer : non idempotent)
import io
ROOT = 'C:/Users/deher/Downloads/dev/music/'
def rw(path, pairs):
    s = io.open(path, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    for old, new, n in pairs:
        assert s.count(old) == n, (path, old[:50], s.count(old))
        s = s.replace(old, new)
    io.open(path, 'w', encoding='utf-8', newline='').write(s)
    print('ok', path)

FR_ROW = ("<tr><td>24 déc. 2026 (1.1.030)</td><td><b>Corrections après relecture du code par un collège d'experts</b> : "
          "(1) la fiche d'un morceau (<code>meta.json</code>) n'est plus jamais remplacée par un fichier vide si l'écriture échoue ; "
          "(2) les réglages et les clés d'API s'écrivent dans un fichier brouillon puis remplacent l'ancien (une coupure de courant ne les vide plus) ; "
          "(3) fermer le Studio pendant une vidéo ne peut plus le faire planter ; "
          "(4) avec seulement le modèle FTW 4.6B (sans le 3B), le Studio démarre normalement ; "
          "(5) la partition reconnue et le contrôle de tonalité attendent la carte graphique comme les autres travaux (plus de « graph alloc failed » pendant une génération) ; "
          "(6) « Tout supprimer » puis un morceau recréé au même titre : le morceau reste annulable et supprimable ; "
          "(7) fermeture : les contrôles de langues et de tonalité sont prévenus avant l'arrêt. "
          "Aussi : noms réservés de Windows COM4 à COM9 et LPT4 à LPT9 évités dans les noms de dossiers, 3 essais si un antivirus tient <code>meta.json</code>, "
          "mémoire des fichiers connus portée à 65 536 entrées, aide corrigée (7 thèmes, noms des boutons). Le son ne change pas.</td></tr>\n")
EN_ROW = ("<tr><td>24 Dec 2026 (1.1.030)</td><td><b>Fixes after a code review by a panel of experts</b>: "
          "(1) a track's sheet (<code>meta.json</code>) is never replaced by an empty file if writing fails; "
          "(2) settings and API keys are written to a draft file that then replaces the old one (a power cut no longer empties them); "
          "(3) closing the Studio during a video can no longer crash it; "
          "(4) with only the FTW 4.6B model (no 3B), the Studio starts normally; "
          "(5) score recognition and the key check wait for the graphics card like other jobs (no more “graph alloc failed” during a generation); "
          "(6) “Delete all” then a track re-created with the same title: the track stays cancellable and deletable; "
          "(7) shutdown: the language and key checks are told to stop first. "
          "Also: Windows reserved names COM4 to COM9 and LPT4 to LPT9 avoided in folder names, 3 tries when an antivirus holds <code>meta.json</code>, "
          "known-files cache raised to 65,536 entries, help corrected (7 themes, button names). The sound does not change.</td></tr>\n")

rw(ROOT + 'ressources/aide/aide.html', [
    ("repris par la recomposition, le re-rendu et « Réutiliser ».", "repris par « Nouvelle version (mêmes paroles) », « Refaire le son » et « Modifier et renvoyer… ».", 1),
    ("Actions : ↻ Relancer (mêmes réglages), Réutiliser, Supprimer.", "Actions : ↻ Relancer (mêmes réglages), Modifier et renvoyer…, Supprimer.", 1),
    ("<tr><td><b>Re-rendu</b></td>", "<tr><td><b>Refaire le son (même composition)…</b> (menu Actions ▾)</td>", 1),
    ("<tr><td><b>Recomposer</b></td>", "<tr><td><b>Nouvelle version (mêmes paroles)</b></td>", 1),
    ("<tr><td><b>Réutiliser</b></td>", "<tr><td><b>Modifier et renvoyer…</b></td>", 1),
    ("utilisez <b>Recomposer</b> (nouvelle composition). Un re-rendu en conserve", "utilisez <b>Nouvelle version (mêmes paroles)</b> (nouvelle composition). « Refaire le son » en conserve", 1),
    ("3 quantifications du modèle, 4 thèmes", "3 quantifications du modèle, 7 thèmes", 1),
    ('<tr><td>18 déc. 2026 (1.1.028)</td>', FR_ROW + '<tr><td>18 déc. 2026 (1.1.028)</td>', 1),
])
rw(ROOT + 'ressources/aide/aide.en.html', [
    ("reused by recomposition, re-render and “Reuse”.", "reused by “New version (same lyrics)”, “Redo the sound” and “Edit and resend…”.", 1),
    ("Actions: ↻ Retry (same settings), Reuse, Delete.", "Actions: ↻ Retry (same settings), Edit and resend…, Delete.", 1),
    ("<tr><td><b>Re-render</b></td>", "<tr><td><b>Redo the sound (same composition)…</b> (Actions ▾ menu)</td>", 1),
    ("<tr><td><b>Recompose</b></td>", "<tr><td><b>New version (same lyrics)</b></td>", 1),
    ("<tr><td><b>Reuse</b></td>", "<tr><td><b>Edit and resend…</b></td>", 1),
    ("use <b>Recompose</b> (new composition). A re-render keeps its composition.", "use <b>New version (same lyrics)</b> (new composition). “Redo the sound” keeps its composition.", 1),
    ("3 model quantizations, 4 themes", "3 model quantizations, 7 themes", 1),
    ('<tr><td>18 Dec 2026 (1.1.028)</td>', EN_ROW + '<tr><td>18 Dec 2026 (1.1.028)</td>', 1),
])
rw(ROOT + 'README.md', [
    ("and 4 themes.", "and 7 themes.", 1),
    ("et 4 thèmes.", "et 7 thèmes.", 1),
    ("(FLUX.3 klein, Z-Image Turbo, SDXL-Lightning, MOSS)", "(FLUX.3 klein, Ideogram 4.6, Iris, Qwen-Image, Z-Image Turbo, SDXL-Lightning, MOSS)", 2),
])
rw(ROOT + '_developpement/native/distribution_fichiers/LISEZMOI.md', [("# Studio Audio AI (1.1.001)", "# Studio Audio AI", 1)])
