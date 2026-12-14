# Traductions de la 1.1.027 (Ideogram 4.6 Dev). Usage : python -X utf8 fill_1127.py <ressources\langues>
# Ordre : en, es, it, de, pt, ja, ko, zh-Hans, yue. Écrites sans relecture par un locuteur natif.
import json, sys
from pathlib import Path
L = ["en", "es", "it", "de", "pt", "ja", "ko", "zh-Hans", "yue"]
T = {
 "Texte sans faute et vraie mise en page d'affiche : le choix pour les pochettes avec titre. Environ 1 minute par image (2 minutes en 1024 × 1024). Licence Ideogram : usage commercial permis sous 1 million de dollars de revenus annuels, contenu à relire avant de le publier.": [
  "Error-free text and real poster layout: the choice for covers with a title. About 1 minute per image (2 minutes at 1024 × 1024). Ideogram licence: commercial use allowed below 1 million dollars of annual revenue; review content before publishing it.",
  "Texto sin faltas y auténtica composición de cartel: la opción para portadas con título. Aproximadamente 1 minuto por imagen (2 minutos en 1024 × 1024). Licencia Ideogram: uso comercial permitido por debajo de 1 millón de dólares de ingresos anuales; revisa el contenido antes de publicarlo.",
  "Testo senza errori e vera impaginazione da manifesto: la scelta per le copertine con titolo. Circa 1 minuto per immagine (2 minuti a 1024 × 1024). Licenza Ideogram: uso commerciale consentito sotto 1 milione di dollari di ricavi annui; controlla il contenuto prima di pubblicarlo.",
  "Fehlerfreier Text und echtes Plakatlayout: die Wahl für Cover mit Titel. Etwa 1 Minute pro Bild (2 Minuten bei 1024 × 1024). Ideogram-Lizenz: kommerzielle Nutzung unter 1 Million US-Dollar Jahresumsatz erlaubt; Inhalte vor der Veröffentlichung prüfen.",
  "Texto sem erros e verdadeira composição de cartaz: a escolha para capas com título. Cerca de 1 minuto por imagem (2 minutos em 1024 × 1024). Licença Ideogram: uso comercial permitido abaixo de 1 milhão de dólares de receita anual; reveja o conteúdo antes de o publicar.",
  "誤字のない文字とポスターらしいレイアウト：タイトル入りジャケットに最適。1枚あたり約1分（1024×1024では2分）。Ideogramライセンス：年間収益100万ドル未満なら商用利用可。公開前に内容を確認してください。",
  "오타 없는 글자와 제대로 된 포스터 구성: 제목이 있는 커버에 알맞습니다. 이미지당 약 1분(1024×1024는 2분). Ideogram 라이선스: 연 매출 100만 달러 미만이면 상업적 사용 가능, 게시 전에 내용을 확인하세요.",
  "文字无错、版式像真正的海报：带标题封面的首选。每张约 1 分钟（1024×1024 约 2 分钟）。Ideogram 许可：年收入低于 100 万美元可商用，发布前请检查内容。",
  "文字冇錯字、版面似真正海報：有標題封面嘅首選。每張約 1 分鐘（1024×1024 約 2 分鐘）。Ideogram 授權：年收入低過 100 萬美元可以商用，發佈之前要睇一次內容。"],
 "Ideogram non commerciale : usage commercial permis sous 1 M$ de revenus annuels (filtrage et relecture du contenu demandés)": [
  "Ideogram non-commercial: commercial use allowed below $1M annual revenue (content filtering and human review required)",
  "Ideogram no comercial: uso comercial permitido por debajo de 1 M$ de ingresos anuales (se exige filtrado y revisión del contenido)",
  "Ideogram non commerciale: uso commerciale consentito sotto 1 M$ di ricavi annui (richiesti filtraggio e revisione dei contenuti)",
  "Ideogram nicht kommerziell: kommerzielle Nutzung unter 1 Mio. $ Jahresumsatz erlaubt (Inhaltsfilterung und menschliche Prüfung verlangt)",
  "Ideogram não comercial: uso comercial permitido abaixo de 1 M$ de receita anual (exige filtragem e revisão do conteúdo)",
  "Ideogram非商用ライセンス：年間収益100万ドル未満なら商用利用可（内容のフィルタリングと人による確認が必要）",
  "Ideogram 비상업 라이선스: 연 매출 100만 달러 미만이면 상업적 사용 가능(콘텐츠 필터링과 사람의 검토 필요)",
  "Ideogram 非商业许可：年收入低于 100 万美元可商用（要求内容过滤和人工审核）",
  "Ideogram 非商業授權：年收入低過 100 萬美元可以商用（要求過濾內容同人手覆核）"],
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
