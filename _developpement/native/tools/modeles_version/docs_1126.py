# 1.1.026 : aide FR / EN (journal des évolutions). Usage : python -X utf8 docs_1126.py
AIDE = r'C:\Users\deher\Downloads\dev\music\ressources\aide'

FR = ("<tr><td>6 déc. 2026 (1.1.026)</td><td><b>Morceau en cours d'écoute mis en avant.</b> "
      "Dans la bibliothèque, la carte du morceau en lecture passe en ambre (les quatre affichages) : fond teinté, contour épais, liseré gauche et bouton Pause de cette couleur ; les cartes compactes ajoutent trois petites barres animées après le titre. "
      "Le curseur du lecteur prend aussi cette couleur. La carte redevient normale en pause. Sur le thème Console, déjà ambre, la couleur est turquoise.</td></tr>\n")
EN = ("<tr><td>6 Dec 2026 (1.1.026)</td><td><b>Song being played highlighted.</b> "
      "In the library, the card of the song being played turns amber (all four layouts): tinted background, thick outline, left stripe and Pause button in that colour; the compact cards add three small animated bars after the title. "
      "The player slider uses the same colour. The card goes back to normal when paused. On the Console theme, which is already amber, the colour is turquoise.</td></tr>\n")


def edit(name, anchor, rows):
    p = AIDE + '\\' + name
    s = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    assert s.count(anchor) == 1, (name, anchor)
    s = s.replace(anchor, rows.replace('\n', nl) + anchor)
    open(p, 'w', encoding='utf-8', newline='').write(s)


edit('aide.html', '<tr><td>3 déc. 2026 (1.1.025)</td>', FR)
edit('aide.en.html', '<tr><td>3 Dec 2026 (1.1.025)</td>', EN)
print('OK')
