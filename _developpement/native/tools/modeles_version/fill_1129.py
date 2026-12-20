# Traductions de la 1.1.029 (YuE2-RS-FTW-4.6B). Usage : python -X utf8 fill_1127.py <ressources\langues>
# Ordre : en, es, it, de, pt, ja, ko, zh-Hans, yue. Écrites sans relecture par un locuteur natif.
import json, sys
from pathlib import Path
L = ["en", "es", "it", "de", "pt", "ja", "ko", "zh-Hans", "yue"]
T = {
 "3,77 Go": ["3.77 GB","3,77 GB","3,77 GB","3,77 GB","3,77 GB","3.77 GB","3.77 GB","3.77 GB","3.77 GB"],
 "4,88 Go": ["4.88 GB","4,88 GB","4,88 GB","4,88 GB","4,88 GB","4.88 GB","4.88 GB","4.88 GB","4.88 GB"],
 "38 couches : ≈ 35 % plus lent, sans LoRA, non commercial": [
  "38 layers: ≈ 35% slower, no LoRA, non-commercial",
  "38 capas: ≈ 35 % más lento, sin LoRA, no comercial",
  "38 strati: ≈ 35 % più lento, senza LoRA, non commerciale",
  "38 Schichten: ≈ 35 % langsamer, ohne LoRA, nicht kommerziell",
  "38 camadas: ≈ 35 % mais lento, sem LoRA, não comercial",
  "38層：約35％遅い、LoRA非対応、非商用",
  "38층: 약 35% 느림, LoRA 없음, 비상업용",
  "38 层：慢约 35%，无 LoRA，非商业",
  "38 層：慢約 35%，冇 LoRA，非商業"],
 "comme ci-dessus, qualité maximale ; cartes de 16 Go conseillées": [
  "as above, maximum quality; 16 GB cards recommended",
  "como el anterior, calidad máxima; se recomiendan tarjetas de 16 GB",
  "come sopra, qualità massima; schede da 16 GB consigliate",
  "wie oben, maximale Qualität; Karten mit 16 GB empfohlen",
  "como acima, qualidade máxima; placas de 16 GB recomendadas",
  "上記と同じで最高画質。16GBのカードを推奨",
  "위와 같으며 최고 품질입니다. 16GB 카드를 권장합니다",
  "同上，最高质量；建议使用 16 GB 显卡",
  "同上，最高質素；建議用 16 GB 顯卡"],
 "Télécharge le modèle depuis Hugging Face dans :\n%s": [
  "Downloads the model from Hugging Face into:\n%s",
  "Descarga el modelo desde Hugging Face en:\n%s",
  "Scarica il modello da Hugging Face in:\n%s",
  "Lädt das Modell von Hugging Face herunter nach:\n%s",
  "Descarrega o modelo do Hugging Face para:\n%s",
  "Hugging Faceからモデルをダウンロードして保存先：\n%s",
  "Hugging Face에서 모델을 다음 위치로 다운로드합니다:\n%s",
  "从 Hugging Face 下载模型到：\n%s",
  "由 Hugging Face 下載個模型去：\n%s"],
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
