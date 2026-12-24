# 1.1.030 : corrections du collège d'experts (24/12/2026). Chaque remplacement doit être unique.
import io, sys
SRC = r"C:\Users\deher\Downloads\dev\music\_developpement\native\src" + "\\"
def sub(name, old, new, count=1):
    p = SRC + name
    t = io.open(p, encoding="utf-8", newline="").read()
    if "\r\n" in t:
        old = old.replace("\n", "\r\n"); new = new.replace("\n", "\r\n")
    n = t.count(old)
    if n != count:
        print("ERREUR", name, "occurrences", n, "pour", old[:60].replace("\n", "\\n")); sys.exit(1)
    io.open(p, "w", encoding="utf-8", newline="").write(t.replace(old, new))
    print("ok", name, old[:40].replace("\n", " "))

# SEC-03 : jamais de meta.json vide
sub("studio.cpp", """    std::string json   = write_doc(doc, YYJSON_WRITE_PRETTY);
    place_song(s);""", """    std::string json   = write_doc(doc, YYJSON_WRITE_PRETTY);
    if (json.empty()) {  // 1.1.030 : écriture JSON refusée (texte invalide) : l'ancien meta.json reste
        journal::error("morceau", "meta.json non écrit (JSON vide) : " + s.id);
        yyjson_mut_doc_free(doc);
        return;
    }
    place_song(s);""")
# REL-04 : write_text atomique
sub("util.cpp", """void write_text(const std::filesystem::path & file, const std::string & text) {
    std::ofstream out(file, std::ios::binary | std::ios::trunc);
    out << text;
}""", """void write_text(const std::filesystem::path & file, const std::string & text) {
    // 1.1.030 : écriture dans un brouillon puis remplacement : une coupure ne laisse plus un fichier vide
    std::filesystem::path tmp = file;
    tmp += ".tmp";
    bool ok = false;
    {
        std::ofstream out(tmp, std::ios::binary | std::ios::trunc);
        out << text;
        out.flush();
        ok = out.good();
    }
    std::error_code ec;
    if (ok) std::filesystem::rename(tmp, file, ec);
    if (!ok || ec) {
        std::filesystem::remove(tmp, ec);
        std::ofstream out(file, std::ios::binary | std::ios::trunc);  // repli : ancien comportement
        out << text;
    }
}""")

# REL-01 : ~Job ne se joint pas lui-même
sub("media.cpp", """    stop();
    if (thread.joinable()) thread.join();
}""", """    stop();
    if (thread.joinable()) {
        if (thread.get_id() == std::this_thread::get_id()) thread.detach();  // 1.1.030 : dernier propriétaire = le fil lui-même
        else thread.join();
    }
}""")

# MOT-01 : FTW seul
sub("studio.cpp", """                if (name.rfind("YuE2-3B-", 0) == 0 && e.path().extension() == ".gguf") {""",
    """                if ((name.rfind("YuE2-3B-", 0) == 0 || name.rfind("YuE2-RS-FTW-", 0) == 0) && e.path().extension() == ".gguf") {""")

# REL-02/03 : jeton carte dans plan_score et transcribe_score
sub("studio.cpp", """    const fs::path  plan = paths_.synth.parent_path() / "yue-plan.exe";
    if (!fs::exists(plan, ec)) {
        error = tr("yue-plan.exe est absent du dossier outils\\\\moteur.");
        return std::string();
    }""", """    const fs::path  plan = paths_.synth.parent_path() / "yue-plan.exe";
    if (!fs::exists(plan, ec)) {
        error = tr("yue-plan.exe est absent du dossier outils\\\\moteur.");
        return std::string();
    }
    GpuToken gpu(N_("génération de musique"));  // 1.1.030 : une seule tâche lourde à la fois sur la carte (réentrant)""")
sub("studio.cpp", """        error = tr("Modèles de transcription absents (SheetSage2 et MERT dans modeles\\\\musique).");
        return std::string();
    }
    const fs::path dir = app_temp_dir() / L"partition";""", """        error = tr("Modèles de transcription absents (SheetSage2 et MERT dans modeles\\\\musique).");
        return std::string();
    }
    GpuToken gpu(N_("génération de musique"));  // 1.1.030 : voir plan_score
    const fs::path dir = app_temp_dir() / L"partition";""")

# REL-05 : arrêt des fils avant studio.shutdown
sub("main.cpp", """    for (auto & j : app.jobs) j->stop();
    app.jobs.clear();""", """    app.lang_stop = true;  // 1.1.030 : fils détachés (langues, tonalité) prévenus avant la fermeture
    if (app.key_job) app.key_job->cancel = true;
    for (auto & j : app.jobs) j->stop();
    app.jobs.clear();""")

# MOT-03 : remove_all oublie g_folders
sub("studio.cpp", """        for (const std::string & id : ids) {
            songs_.erase(id);
            mtimes_.erase(id);
        }""", """        for (const std::string & id : ids) {
            songs_.erase(id);
            mtimes_.erase(id);
            forget_song_folder(id);  // 1.1.030 : sinon un morceau recréé au même dossier garde l'ancien identifiant
        }""")

# Améliorations simples
sub("studio.cpp", """for (const wchar_t * r : { L"CON", L"PRN", L"AUX", L"NUL", L"COM1", L"COM2", L"COM3", L"LPT1", L"LPT2", L"LPT3" })""",
    """for (const wchar_t * r : { L"CON", L"PRN", L"AUX", L"NUL", L"COM1", L"COM2", L"COM3", L"COM4", L"COM5", L"COM6", L"COM7", L"COM8", L"COM9",
                               L"LPT1", L"LPT2", L"LPT3", L"LPT4", L"LPT5", L"LPT6", L"LPT7", L"LPT8", L"LPT9" })""")
sub("studio.cpp", """    fs::path folder = song_folder(s.id);
    fs::create_directories(folder);
    write_file_atomic(folder / "meta.json", json.data(), json.size());""", """    fs::path folder = song_folder(s.id);
    {
        std::error_code mk;
        fs::create_directories(folder, mk);  // 1.1.030 : pas d'exception si le dossier est refusé
        if (mk) journal::error("morceau", "dossier non créé : " + narrow(folder.wstring()) + " : " + mk.message());
    }
    write_file_atomic(folder / "meta.json", json.data(), json.size());""")
sub("studio.cpp", """    if (written) MoveFileExW(tmp.c_str(), path.c_str(), MOVEFILE_REPLACE_EXISTING);
    else DeleteFileW(tmp.c_str());""", """    if (written) {
        for (int attempt = 0; attempt < 3; ++attempt) {  // 1.1.030 : antivirus ou indexeur qui tient le fichier : 3 essais
            if (MoveFileExW(tmp.c_str(), path.c_str(), MOVEFILE_REPLACE_EXISTING)) return;
            Sleep(50);
        }
        DeleteFileW(tmp.c_str());
    } else DeleteFileW(tmp.c_str());""")
sub("score.cpp", "int abc_step(char L) { static const int st[] = { 9, 11, 0, 2, 4, 5, 7 }; return st[L - 'A']; }",
    "int abc_step(char L) { static const int st[] = { 9, 11, 0, 2, 4, 5, 7 }; return (L >= 'A' && L <= 'G') ? st[L - 'A'] : 0; }")
sub("app_media.cpp", "if (exists_cache.size() > 4096) exists_cache.clear();", "if (exists_cache.size() > 65536) exists_cache.clear();")
