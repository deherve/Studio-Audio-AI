# 1.1.029 : aide FR / EN (journal des évolutions). Usage : python -X utf8 docs_1129.py
AIDE = r'C:\Users\deher\Downloads\dev\music\ressources\aide'

FR = ("<tr><td>21 déc. 2026 (1.1.029)</td><td><b>Nouveau modèle de musique : YuE2-RS-FTW-4.6B (v2)</b> (Réglages › Génération, bouton « Télécharger » : 3,77 Go en Q6_K, 4,88 Go en Q8_0). "
      "C'est le YuE2-3B auquel 10 couches ont été ajoutées (38 au lieu de 28), publié par Ruach Studio (Hugging Face, goldhub). "
      "Mesuré sur une Radeon RX 6700 XT 12 Go : environ 36 % plus lent que le 3B Q6_K (0,75 s de calcul par seconde de musique au lieu de 0,55) et 10 Go de mémoire vidéo au pic au lieu de 7,7 Go ; les morceaux très longs risquent de déborder sur une carte de 12 Go. "
      "Les LoRA (dont celle des instrumentaux) sont écrites pour les 28 couches du 3B : elles sont ignorées avec ce modèle. "
      "Licence CC BY-NC-SA 4.0 : usage non commercial (ligne ajoutée au tableau des licences).</td></tr>\n")
EN = ("<tr><td>21 Dec 2026 (1.1.029)</td><td><b>New music model: YuE2-RS-FTW-4.6B (v2)</b> (Settings › Generation, “Download” button: 3.77 GB in Q6_K, 4.88 GB in Q8_0). "
      "It is YuE2-3B with 10 layers added (38 instead of 28), published by Ruach Studio (Hugging Face, goldhub). "
      "Measured on a Radeon RX 6700 XT 12 GB: about 36% slower than 3B Q6_K (0.75 s of compute per second of music instead of 0.55) and 10 GB of video memory at peak instead of 7.7 GB; very long tracks may overflow a 12 GB card. "
      "LoRA files (including the instrumental one) are written for the 28 layers of the 3B: they are ignored with this model. "
      "CC BY-NC-SA 4.0 licence: non-commercial use (row added to the licence table).</td></tr>\n")


def edit(name, anchor, rows):
    p = AIDE + '\\' + name
    s = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    assert s.count(anchor) == 1, (name, anchor)
    open(p, 'w', encoding='utf-8', newline='').write(s.replace(anchor, rows.replace('\n', nl) + anchor))


edit('aide.html', '<tr><td>18 déc. 2026 (1.1.028)</td>', FR)
edit('aide.en.html', '<tr><td>18 Dec 2026 (1.1.028)</td>', EN)
print('OK')
