# 1.1.025 : aide FR / EN (journal des évolutions). Usage : python -X utf8 docs_1125.py
AIDE = r'C:\Users\deher\Downloads\dev\music\ressources\aide'

FR = ("<tr><td>3 déc. 2026 (1.1.025)</td><td><b>Carte graphique contrôlée avant chaque génération.</b> "
      "Avant chaque morceau (file d'attente et album IA compris), le Studio mesure la mémoire vidéo libre. Si elle ne suffit pas, il affiche les programmes qui l'occupent et leur taille, puis lance quand même la génération. "
      "En cas d'échec, la même liste est ajoutée au message d'erreur du morceau.</td></tr>\n")
EN = ("<tr><td>3 Dec 2026 (1.1.025)</td><td><b>Graphics card checked before every generation.</b> "
      "Before each song (queue and AI album included), the Studio measures the free video memory. If it is not enough, it lists the programs using it and their size, then starts the generation anyway. "
      "If the song fails, the same list is added to its error message.</td></tr>\n")


def edit(name, anchor, rows):
    p = AIDE + '\\' + name
    s = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    assert s.count(anchor) == 1, (name, anchor)
    s = s.replace(anchor, rows.replace('\n', nl) + anchor)
    open(p, 'w', encoding='utf-8', newline='').write(s)


edit('aide.html', '<tr><td>26 nov. 2026 (1.1.024)</td>', FR)
edit('aide.en.html', '<tr><td>26 Nov 2026 (1.1.024)</td>', EN)
print('OK')
