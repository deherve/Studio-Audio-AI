# 1.1.028 : aide FR / EN (journal des évolutions + réglage « Compatibilité de la carte »). Usage : python -X utf8 docs_1128.py
AIDE = r'C:\Users\deher\Downloads\dev\music\ressources\aide'

FR = ("<tr><td>18 déc. 2026 (1.1.028)</td><td><b>Musique plus rapide sur les cartes AMD</b> : nouveau mode « Équilibré » (Réglages › Système › Compatibilité de la carte), choisi d'office sur AMD. "
      "Seuls les calculs FP16 et MMVQ restent désactivés ; le produit scalaire entier, qui était la cause de la lenteur sans être celle des grésillements, est de nouveau actif. "
      "Mesuré sur une Radeon RX 6700 XT : de 15 % (morceau instrumental de 90 s) à 30 % (chanson de 40 s) de temps en moins, résultat identique d'un rendu à l'autre, écoute comparée sans différence. "
      "Moteur de musique (yue2.cpp) mis à jour avec la version du 17/12/2026 (environ 2 % de plus). Revenir à « Stable » dans Réglages si un morceau grésille.</td></tr>\n")
EN = ("<tr><td>18 Dec 2026 (1.1.028)</td><td><b>Faster music on AMD cards</b>: new “Balanced” mode (Settings › System › Card compatibility), chosen automatically on AMD. "
      "Only the FP16 and MMVQ kernels stay disabled; the integer dot product, which was the cause of the slowness but not of the crackling, is active again. "
      "Measured on a Radeon RX 6700 XT: 15% (90 s instrumental) to 30% (40 s song) less time, identical result from one render to the next, A/B listening found no difference. "
      "Music engine (yue2.cpp) updated to the 17 Dec 2026 version (about 2% more). Switch back to “Stable” in Settings if a track crackles.</td></tr>\n")


def edit(name, anchor, rows, old=None, new=None):
    p = AIDE + '\\' + name
    s = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in s else '\n'
    assert s.count(anchor) == 1, (name, anchor)
    s = s.replace(anchor, rows.replace('\n', nl) + anchor)
    assert s.count(old) == 1, (name, old[:40])
    s = s.replace(old, new)
    open(p, 'w', encoding='utf-8', newline='').write(s)


edit('aide.html', '<tr><td>13 déc. 2026 (1.1.027)</td>', FR,
     "<i>Automatique</i> (mode stable sur AMD et Intel, mode rapide sur Nvidia), <i>Stable</i> (calculs en précision complète FP32 : indispensable sur les cartes AMD RX 6000, à essayer si un morceau grésille ou sature) ou <i>Rapide</i> (demi-précision FP16, plus rapide).",
     "<i>Automatique</i> (mode équilibré sur AMD, rapide sur Nvidia, stable sur Intel), <i>Stable</i> (calculs en précision complète FP32 : à choisir si un morceau grésille ou ssature), <i>Équilibré</i> (précision complète sauf le produit scalaire entier : 15 à 30 % plus rapide que Stable sur RX 6700 XT) ou <i>Rapide</i> (demi-précision FP16 : peut grésiller sur les cartes AMD).")
edit('aide.en.html', '<tr><td>13 Dec 2026 (1.1.027)</td>', EN,
     "<i>Automatic</i> (stable mode on AMD and Intel, fast mode on Nvidia), <i>Stable</i> (full-precision FP32 computation: required on AMD RX 6000 cards, worth trying if a track crackles or clips) or <i>Fast</i> (half-precision FP16, faster).",
     "<i>Automatic</i> (balanced mode on AMD, fast on Nvidia, stable on Intel), <i>Stable</i> (full-precision FP32 computation: pick it if a track crackles or clips), <i>Balanced</i> (full precision except the integer dot product: 15 to 30% faster than Stable on RX 6700 XT) or <i>Fast</i> (half-precision FP16: may crackle on AMD cards).")
print('OK')
