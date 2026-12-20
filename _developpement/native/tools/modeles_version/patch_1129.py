# 1.1.029 : modèle YuE2-RS-FTW-4.6B (v2) dans la liste des modèles de musique ; LoRA du 3B coupées avec lui.
def edit(path, pairs):
    b = open(path, 'rb').read(); crlf = b'\r\n' in b
    t = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert t.count(old) == 1, (path, old[:60], t.count(old))
        t = t.replace(old, new)
    if crlf: t = t.replace('\n', '\r\n')
    open(path, 'wb').write(t.encode('utf-8'))
S = 'C:/Users/deher/Downloads/dev/music/_developpement/native/src/'

edit(S + 'studio.cpp', [
 # liste des modèles : YuE2-3B-* et YuE2-RS-FTW-*
 ('''        if (name.rfind("YuE2-3B-", 0) == 0 && e.path().extension() == ".gguf") {
            found.push_back({ e.file_size(ec), name });''',
  '''        if ((name.rfind("YuE2-3B-", 0) == 0 || name.rfind("YuE2-RS-FTW-", 0) == 0) && e.path().extension() == ".gguf") {
            found.push_back({ e.file_size(ec), name });'''),
 # LoRA : écrites pour les 28 couches du 3B, elles tomberaient sur de mauvaises couches avec le modèle à 38 couches
 ('''// Requête yue2.cpp d'un nouveau morceau (ou d'une reprise, qui y ajoute sa partition).
static yyjson_mut_doc * new_request(const Song & s, bool & uses_adapter) {
    std::string lyrics = s.lyrics, style = s.style;''',
  '''// 1.1.029 : YuE2-RS-FTW-4.6B a 38 couches (le 3B : 28) ; les LoRA, écrites par numéro de couche pour le 3B, ne s'y appliquent pas.
static bool no_lora_model(const std::string & model) { return model.rfind("YuE2-RS-FTW-", 0) == 0; }

// Requête yue2.cpp d'un nouveau morceau (ou d'une reprise, qui y ajoute sa partition).
static yyjson_mut_doc * new_request(const Song & s, bool & uses_adapter) {
    std::string lyrics = s.lyrics, style = s.style;
    const bool  lora_ok = !no_lora_model(s.model);'''),
 ('''        if (s.instrumental_lora) {
            uses_adapter = true;
        } else {''', '''        if (s.instrumental_lora && lora_ok) {
            uses_adapter = true;
        } else {'''),
 ('    uses_adapter = uses_adapter || !s.adapters.empty();\n', '    uses_adapter = uses_adapter || (lora_ok && !s.adapters.empty());\n'),
 ('        if (s.instrumental && s.instrumental_lora) {\n            yyjson_mut_val * a = yyjson_mut_arr_add_obj(doc, arr);\n            yyjson_mut_obj_add_str(doc, a, "name", INSTRUMENTAL_LORA);',
  '        if (s.instrumental && s.instrumental_lora && lora_ok) {\n            yyjson_mut_val * a = yyjson_mut_arr_add_obj(doc, arr);\n            yyjson_mut_obj_add_str(doc, a, "name", INSTRUMENTAL_LORA);'),
 ('''    if (adapter) adapter = drop_missing_adapters(doc, paths_.adapters);  // LoRA supprimées : plus réclamées (1.0.29)
    std::string request = write_doc(doc);''',
  '''    if (no_lora_model(song.model)) {  // reprises et suites : la requête du parent peut porter des LoRA du 3B
        yyjson_mut_obj_remove_key(yyjson_mut_doc_get_root(doc), "adapters");
        adapter = false;
    } else if (adapter) adapter = drop_missing_adapters(doc, paths_.adapters);  // LoRA supprimées : plus réclamées (1.0.29)
    std::string request = write_doc(doc);'''),
])

edit(S + 'app.hpp', [
 ('inline const char * MODEL_FILES_KNOWN[] = { "YuE2-3B-Q8_0.gguf", "YuE2-3B-Q6_K.gguf", "YuE2-3B-Q5_K_M.gguf" };',
  'inline const char * MODEL_FILES_KNOWN[] = { "YuE2-3B-Q8_0.gguf", "YuE2-3B-Q6_K.gguf", "YuE2-3B-Q5_K_M.gguf", "YuE2-RS-FTW-4.6B-Q8_0.gguf", "YuE2-RS-FTW-4.6B-Q6_K.gguf" };'),
 ('inline const char * MODEL_BASE_URL      = "https://huggingface.co/Serveurperso/YuE2-GGUF/resolve/main/";',
  '''inline const char * MODEL_BASE_URL      = "https://huggingface.co/Serveurperso/YuE2-GGUF/resolve/main/";
// 1.1.029 : YuE2-RS-FTW-4.6B (v2, 13/12/2026, goldhub / Ruach Studio, CC BY-NC-SA 4.0) : dépôt à part.
inline std::string model_url(const std::string & file) {
    return file.rfind("YuE2-RS-FTW-", 0) == 0 ? "https://huggingface.co/goldhub/YuE2-RS-FTW-4.6B_v2/resolve/main/" + file
                                              : std::string(MODEL_BASE_URL) + file;
}'''),
 ('    void start_model_update(const std::string & file);', '    void start_model_update(const std::string & file, unsigned long long bytes = 0);'),
])

edit(S + 'app_models.cpp', [
 ('items.push_back({ f, std::string(MODEL_BASE_URL) + f });', 'items.push_back({ f, model_url(f) });'),
 ('''void App::start_model_update(const std::string & file) {
    std::vector<DlFile> files = { { std::string(MODEL_BASE_URL) + file, file, remote->get(file) } };''',
  '''void App::start_model_update(const std::string & file, unsigned long long bytes) {
    std::vector<DlFile> files = { { model_url(file), file, remote->get(file) ? remote->get(file) : bytes } };'''),
 ('''    if (s.rfind("YuE2-3B-", 0) == 0) s = s.substr(8);
    if (s.size() > 5''', '''    if (s.rfind("YuE2-3B-", 0) == 0) s = s.substr(8);
    else if (s.rfind("YuE2-RS-FTW-", 0) == 0) {  // « FTW 4.6B Q6_K »
        s = "FTW " + s.substr(12);
        std::replace(s.begin(), s.end(), '-', ' ');
    }
    if (s.size() > 5'''),
 ('{ N_("Musique"), "YuE2-3B, YuE2-Vae", "CC BY-NC 4.0", true },', '{ N_("Musique"), "YuE2-3B, YuE2-Vae", "CC BY-NC 4.0", true },\n        { N_("Musique"), "YuE2-RS-FTW-4.6B", "CC BY-NC-SA 4.0", true },'),
])

edit(S + 'app_albums.cpp', [
 ('''        struct Quant { const char * file; const char * label; const char * size; const char * note; };''',
  '''        struct Quant { const char * file; const char * label; const char * size; const char * note; unsigned long long bytes; };'''),
 ('''            { "YuE2-3B-Q8_0.gguf", "Q8_0", N_("3,81 Go"), N_("qualité maximale (presque sans perte)") },
            { "YuE2-3B-Q6_K.gguf", "Q6_K", N_("2,94 Go"), N_("recommandé : qualité jugée équivalente, plus léger") },
            { "YuE2-3B-Q5_K_M.gguf", "Q5_K_M", N_("2,62 Go"), N_("le plus léger") },''',
  '''            { "YuE2-3B-Q8_0.gguf", "Q8_0", N_("3,81 Go"), N_("qualité maximale (presque sans perte)"), 0 },
            { "YuE2-3B-Q6_K.gguf", "Q6_K", N_("2,94 Go"), N_("recommandé : qualité jugée équivalente, plus léger"), 0 },
            { "YuE2-3B-Q5_K_M.gguf", "Q5_K_M", N_("2,62 Go"), N_("le plus léger"), 0 },
            { "YuE2-RS-FTW-4.6B-Q6_K.gguf", "FTW 4.6B Q6_K", N_("3,77 Go"), N_("38 couches : ≈ 35 % plus lent, sans LoRA, non commercial"), 3769449824ull },
            { "YuE2-RS-FTW-4.6B-Q8_0.gguf", "FTW 4.6B Q8_0", N_("4,88 Go"), N_("comme ci-dessus, qualité maximale ; cartes de 16 Go conseillées"), 4880144736ull },'''),
 ('ImGui::TableSetupColumn(tr("Modèle"), ImGuiTableColumnFlags_WidthFixed, 80 * g_dpi);', 'ImGui::TableSetupColumn(tr("Modèle"), ImGuiTableColumnFlags_WidthFixed, 120 * g_dpi);'),
 ('''                    if (ImGui::SmallButton(tr("Télécharger ↗"))) {
                        std::wstring url = L"https://huggingface.co/Serveurperso/YuE2-GGUF/resolve/main/" + widen(q.file);
                        ShellExecuteW(nullptr, L"open", url.c_str(), nullptr, nullptr, SW_SHOWNORMAL);
                    }''',
  '''                    if (ImGui::SmallButton(tr("Télécharger ↗"))) {
                        if (q.bytes) start_model_update(q.file, q.bytes);  // 1.1.029 : téléchargement dans le Studio (FTW 4.6B)
                        else {
                            std::wstring url = widen(model_url(q.file));
                            ShellExecuteW(nullptr, L"open", url.c_str(), nullptr, nullptr, SW_SHOWNORMAL);
                        }
                    }'''),
])
print('OK')
