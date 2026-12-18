# Traductions de la 1.1.028 (mode équilibré). Usage : python -X utf8 fill_1127.py <ressources\langues>
# Ordre : en, es, it, de, pt, ja, ko, zh-Hans, yue. Écrites sans relecture par un locuteur natif.
import json, sys
from pathlib import Path
L = ["en", "es", "it", "de", "pt", "ja", "ko", "zh-Hans", "yue"]
T = {
 "Équilibré (plus rapide, essayé sur RX 6700 XT)": [
  "Balanced (faster, tested on RX 6700 XT)", "Equilibrado (más rápido, probado en RX 6700 XT)", "Bilanciato (più veloce, provato su RX 6700 XT)",
  "Ausgewogen (schneller, auf RX 6700 XT getestet)", "Equilibrado (mais rápido, testado na RX 6700 XT)", "バランス（高速、RX 6700 XTで確認）",
  "균형(더 빠름, RX 6700 XT에서 확인)", "均衡（更快，已在 RX 6700 XT 上验证）", "均衡（更快，RX 6700 XT 試過）"],
 "Équilibré sur les cartes AMD, rapide sur les cartes Nvidia, stable sur Intel.": [
  "Balanced on AMD cards, fast on Nvidia cards, stable on Intel.", "Equilibrado en tarjetas AMD, rápido en Nvidia, estable en Intel.", "Bilanciato sulle schede AMD, veloce su Nvidia, stabile su Intel.",
  "Ausgewogen bei AMD-Karten, schnell bei Nvidia-Karten, stabil bei Intel.", "Equilibrado em placas AMD, rápido em Nvidia, estável em Intel.", "AMDカードではバランス、Nvidiaカードでは高速、Intelでは安定。",
  "AMD 카드는 균형, Nvidia 카드는 빠름, Intel은 안정 모드입니다.", "AMD 显卡用均衡，Nvidia 显卡用快速，Intel 用稳定。", "AMD 卡用均衡，Nvidia 卡用快速，Intel 用穩定。"],
 "Impose la précision complète sauf pour le produit scalaire entier : environ 15 % plus vite que Stable sur RX 6700 XT, résultat identique d'un rendu à l'autre. Revenez à Stable si un morceau grésille.": [
  "Forces full precision except for the integer dot product: about 15% faster than Stable on RX 6700 XT, identical result from one render to the next. Go back to Stable if a track crackles.",
  "Impone la precisión completa salvo en el producto escalar entero: aproximadamente un 15 % más rápido que Estable en RX 6700 XT, resultado idéntico de un renderizado a otro. Vuelve a Estable si un tema cruje.",
  "Impone la precisione completa tranne per il prodotto scalare intero: circa il 15 % più veloce di Stabile su RX 6700 XT, risultato identico da un rendering all'altro. Torna a Stabile se un brano gracchia.",
  "Erzwingt volle Genauigkeit außer beim ganzzahligen Skalarprodukt: etwa 15 % schneller als Stabil auf der RX 6700 XT, identisches Ergebnis bei jedem Durchlauf. Bei Knistern im Stück zurück zu Stabil wechseln.",
  "Impõe a precisão total, exceto no produto escalar inteiro: cerca de 15 % mais rápido que Estável na RX 6700 XT, resultado idêntico de uma renderização para outra. Volte a Estável se uma faixa chiar.",
  "整数ドット積以外は完全精度を強制：RX 6700 XTで「安定」より約15％高速で、レンダリングごとの結果は同一です。曲にノイズが出たら「安定」に戻してください。",
  "정수 내적을 제외하고 완전 정밀도를 강제합니다: RX 6700 XT에서 '안정'보다 약 15% 빠르고 렌더링마다 결과가 같습니다. 곡에서 지직거리면 '안정'으로 되돌리세요.",
  "除整数点积外强制使用完整精度：在 RX 6700 XT 上比“稳定”快约 15%，每次渲染结果一致。若曲目出现杂音，请改回“稳定”。",
  "除咗整數點積之外都用完整精度：喺 RX 6700 XT 上面比「穩定」快大約 15%，每次渲染結果一樣。如果首歌有雜音，就轉返「穩定」。"],
 "→ mode équilibré": [
  "→ balanced mode", "→ modo equilibrado", "→ modalità bilanciata", "→ ausgewogener Modus", "→ modo equilibrado", "→ バランスモード", "→ 균형 모드", "→ 均衡模式", "→ 均衡模式"],

 "Carte AMD : mode équilibré (10 à 30 % plus rapide que stable), à repasser en stable si un morceau grésille.": [
  "AMD card: balanced mode (10 to 30% faster than stable); switch back to stable if a track crackles.",
  "Tarjeta AMD: modo equilibrado (un 10 a 30 % más rápido que estable); vuelve a estable si un tema cruje.",
  "Scheda AMD: modalità bilanciata (dal 10 al 30 % più veloce di stabile); torna a stabile se un brano gracchia.",
  "AMD-Karte: ausgewogener Modus (10 bis 30 % schneller als stabil); bei Knistern zurück zu stabil wechseln.",
  "Placa AMD: modo equilibrado (10 a 30 % mais rápido que estável); volte a estável se uma faixa chiar.",
  "AMDカード：バランスモード（安定より10〜30％高速）。曲にノイズが出たら安定に戻してください。",
  "AMD 카드: 균형 모드(안정보다 10~30% 빠름). 곡에서 지직거리면 안정으로 되돌리세요.",
  "AMD 显卡：均衡模式（比稳定快 10% 到 30%）；若曲目出现杂音，请改回稳定。",
  "AMD 卡：均衡模式（比穩定快 10% 至 30%）；如果首歌有雜音，就轉返穩定。"],
 "Impose tous les calculs en précision complète (FP32) : le plus prudent, à choisir si un morceau grésille ou sature.": [
  "Forces all calculations to full precision (FP32): the safest, pick it if a track crackles or clips.",
  "Impone todos los cálculos en precisión completa (FP32): lo más prudente, elígelo si un tema cruje o satura.",
  "Impone tutti i calcoli in precisione completa (FP32): il più prudente, da scegliere se un brano gracchia o satura.",
  "Erzwingt alle Berechnungen in voller Genauigkeit (FP32): am vorsichtigsten, wählen, wenn ein Stück knistert oder übersteuert.",
  "Impõe todos os cálculos em precisão total (FP32): o mais prudente, escolha-o se uma faixa chiar ou saturar.",
  "すべての計算を完全精度（FP32）に固定：最も安全で、曲にノイズや音割れが出たときに選びます。",
  "모든 계산을 완전 정밀도(FP32)로 강제합니다: 가장 안전하며, 곡이 지직거리거나 소리가 깨지면 선택하세요.",
  "强制所有计算使用完整精度（FP32）：最稳妥，曲目出现杂音或削波时请选它。",
  "所有計算都用完整精度（FP32）：最穩陣，首歌有雜音或者爆音就揀呢個。"],
}
langues = Path(sys.argv[1])
for i, code in enumerate(L):
    p = langues / f"{code}.json"
    d = json.loads(p.read_text(encoding="utf-8-sig"))
    for k, v in T.items():
        assert len(v) == 9, k
        d["strings"][k] = v[i]
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(len(T), "OK")
