# Traductions de la 1.1.025 (contrôle de la carte graphique). Usage : python fill_1125.py <ressources\langues>
# Ordre : en, es, it, de, pt, ja, ko, zh-Hans, yue. Écrites sans relecture par un locuteur natif.
import json, sys
from pathlib import Path
L = ["en", "es", "it", "de", "pt", "ja", "ko", "zh-Hans", "yue"]
T = {
 "Carte graphique occupée : %s libres, environ %s nécessaires. Programmes qui l'occupent : %s.": [
  "Graphics card busy: %s free, about %s needed. Programs using it: %s.",
  "Tarjeta gráfica ocupada: %s libres, se necesitan unos %s. Programas que la ocupan: %s.",
  "Scheda grafica occupata: %s liberi, ne servono circa %s. Programmi che la occupano: %s.",
  "Grafikkarte belegt: %s frei, etwa %s benötigt. Programme, die sie belegen: %s.",
  "Placa gráfica ocupada: %s livres, são necessários cerca de %s. Programas que a ocupam: %s.",
  "グラフィックカードが使用中です：空き %s、必要量は約 %s。使用しているプログラム：%s。",
  "그래픽 카드 사용 중: 여유 %s, 약 %s 필요. 사용 중인 프로그램: %s.",
  "显卡被占用：可用 %s，大约需要 %s。占用它的程序：%s。",
  "顯示卡被佔用：可用 %s，大約需要 %s。佔用緊嘅程式：%s。"],
 "« dwm.exe » appartient à Windows : redémarrer le PC libère sa mémoire.": [
  "“dwm.exe” belongs to Windows: restarting the PC frees its memory.",
  "«dwm.exe» pertenece a Windows: reiniciar el PC libera su memoria.",
  "«dwm.exe» fa parte di Windows: riavviando il PC la sua memoria si libera.",
  "„dwm.exe“ gehört zu Windows: Ein Neustart des PCs gibt den Speicher frei.",
  "“dwm.exe” pertence ao Windows: reiniciar o PC liberta a memória dele.",
  "「dwm.exe」はWindowsの一部です。PCを再起動するとメモリが解放されます。",
  "“dwm.exe”는 Windows의 일부입니다. PC를 다시 시작하면 메모리가 해제됩니다.",
  "“dwm.exe”属于 Windows：重启电脑即可释放它占用的内存。",
  "「dwm.exe」係 Windows 嘅一部分：重新開機就可以釋放佢嘅記憶體。"],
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
