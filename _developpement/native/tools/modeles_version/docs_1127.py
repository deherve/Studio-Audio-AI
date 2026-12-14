# 1.1.027 : aide FR / EN (journal des évolutions). Usage : python -X utf8 docs_1127.py
AIDE = r'C:\Users\deher\Downloads\dev\music\ressources\aide'

FR = ("<tr><td>13 déc. 2026 (1.1.027)</td><td><b>Nouveau modèle d'images local : Ideogram 4.6 Dev</b> (Réglages › IA › Pochettes, aussi pour les clips). "
      "Texte sans faute et mise en page d'affiche. Mesuré sur une Radeon RX 6700 XT 12 Go : 57 s en 768 × 768 ou 1024 × 576, 110 s en 1024 × 1024, environ 6 Go de mémoire vidéo ; 11 Go à télécharger. "
      "Licence Ideogram : usage commercial permis sous 1 million de dollars de revenus annuels, contenu à relire avant publication. Moteur d'images mis à jour.</td></tr>\n")
EN = ("<tr><td>13 Dec 2026 (1.1.027)</td><td><b>New local image model: Ideogram 4.6 Dev</b> (Settings › AI › Covers, also used for clips). "
      "Error-free text and poster layout. Measured on a Radeon RX 6700 XT 12 GB: 57 s at 768 × 768 or 1024 × 576, 110 s at 1024 × 1024, about 6 GB of video memory; 11 GB to download. "
      "Ideogram licence: commercial use allowed below 1 million dollars of annual revenue; review content before publishing. Image engine updated.</td></tr>\n")


def edit(name, anchor, rows):
    p = AIDE + '\\' + name
    s = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    assert s.count(anchor) == 1, (name, anchor)
    s = s.replace(anchor, rows.replace('\n', nl) + anchor)
    open(p, 'w', encoding='utf-8', newline='').write(s)


edit('aide.html', '<tr><td>6 déc. 2026 (1.1.026)</td>', FR)
edit('aide.en.html', '<tr><td>6 Dec 2026 (1.1.026)</td>', EN)
print('OK')
