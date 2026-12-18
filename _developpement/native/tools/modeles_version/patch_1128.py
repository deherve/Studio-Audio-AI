# 1.1.028 : mode « équilibré » (noyaux FP16 et MMVQ désactivés, produit scalaire entier actif) pour les cartes AMD.
import re, io
def edit(path, pairs):
    b = open(path, 'rb').read(); crlf = b'\r\n' in b
    t = b.decode('utf-8').replace('\r\n', '\n')
    for old, new in pairs:
        assert t.count(old) == 1, (path, old[:50])
        t = t.replace(old, new)
    if crlf: t = t.replace('\n', '\r\n')
    open(path, 'wb').write(t.encode('utf-8'))
S = 'C:/Users/deher/Downloads/dev/music/_developpement/native/src/'
edit(S + 'gpuinfo.hpp', [
 ("    COMPAT_FAST   = 2,  // noyaux FP16 (plus rapide ; peut grésiller sur certaines cartes AMD)\n",
  "    COMPAT_FAST   = 2,  // noyaux FP16 (plus rapide ; peut grésiller sur certaines cartes AMD)\n    COMPAT_BALANCED = 3,  // 1.1.028 : FP16 et MMVQ désactivés, produit scalaire entier actif (RX 6700 XT : ≈ 15 % plus rapide que stable)\n"),
 ("    // Vrai : on impose les noyaux FP32 au moteur Vulkan (variables GGML_VK_*).\n    bool stable() const;\n",
  "    // Mode appliqué : COMPAT_STABLE, COMPAT_BALANCED ou COMPAT_FAST (le mode automatique choisit selon la marque).\n    int mode() const;\n    // Vrai : on impose les noyaux FP32 au moteur Vulkan (variables GGML_VK_*).\n    bool stable() const { return mode() == COMPAT_STABLE; }\n"),
])
edit(S + 'gpuinfo.cpp', [
 ("""bool GpuProfile::stable() const {
    int c = compat.load();
    if (c == COMPAT_STABLE) return true;
    if (c == COMPAT_FAST) return false;
    // Automatique : seules les cartes Nvidia passent en mode rapide. AMD a besoin des noyaux FP32
    // (grésillements constatés sur RX 6700 XT) ; Intel et cartes inconnues : prudence.
    return gpu.vendor != GpuVendor::Nvidia;
}""", """int GpuProfile::mode() const {
    int c = compat.load();
    if (c != COMPAT_AUTO) return c;
    // Automatique : Nvidia en mode rapide ; AMD en mode équilibré (le tout-FP16 grésille sur RX 6700 XT, mais seuls les noyaux
    // FP16 et MMVQ posent problème : mesuré le 18/12/2026, rendu identique d'une fois sur l'autre) ; Intel et cartes inconnues : prudence.
    if (gpu.vendor == GpuVendor::Nvidia) return COMPAT_FAST;
    return gpu.vendor == GpuVendor::AMD ? COMPAT_BALANCED : COMPAT_STABLE;
}"""),
 ("""    const wchar_t * v = gpu_profile().stable() ? L"1" : nullptr;
    SetEnvironmentVariableW(L"GGML_VK_DISABLE_F16", v);
    SetEnvironmentVariableW(L"GGML_VK_DISABLE_INTEGER_DOT_PRODUCT", v);
    SetEnvironmentVariableW(L"GGML_VK_DISABLE_MMVQ", v);""",
  """    const int       m = gpu_profile().mode();
    const wchar_t * v = m != COMPAT_FAST ? L"1" : nullptr;
    SetEnvironmentVariableW(L"GGML_VK_DISABLE_F16", v);
    SetEnvironmentVariableW(L"GGML_VK_DISABLE_INTEGER_DOT_PRODUCT", m == COMPAT_STABLE ? L"1" : nullptr);
    SetEnvironmentVariableW(L"GGML_VK_DISABLE_MMVQ", v);"""),
 ('    if (s == "fast") return COMPAT_FAST;\n', '    if (s == "fast") return COMPAT_FAST;\n    if (s == "balanced") return COMPAT_BALANCED;\n'),
 ('return c == COMPAT_STABLE ? "stable" : c == COMPAT_FAST ? "fast" : "auto";',
  'return c == COMPAT_STABLE ? "stable" : c == COMPAT_FAST ? "fast" : c == COMPAT_BALANCED ? "balanced" : "auto";'),
])
edit(S + 'app_models.cpp', [
 ('const char * compat_labels[] = { N_("Automatique"), N_("Stable (plus lent, sans grésillement)"), N_("Rapide (FP16)") };',
  'const char * compat_labels[] = { N_("Automatique"), N_("Stable (plus lent, sans grésillement)"), N_("Rapide (FP16)"), N_("Équilibré (plus rapide, essayé sur RX 6700 XT)") };'),
 ('        N_("Stable sur les cartes AMD et Intel, rapide sur les cartes Nvidia."),\n',
  '        N_("Équilibré sur les cartes AMD, rapide sur les cartes Nvidia, stable sur Intel."),\n'),
 ('        N_("Calculs en demi-précision : plus rapide, mais peut produire des grésillements sur certaines cartes AMD."),\n    };',
  '        N_("Calculs en demi-précision : plus rapide, mais peut produire des grésillements sur certaines cartes AMD."),\n        N_("Impose la précision complète sauf pour le produit scalaire entier : environ 15 % plus vite que Stable sur RX 6700 XT, résultat identique d\'un rendu à l\'autre. Revenez à Stable si un morceau grésille."),\n    };'),
 ('for (int i = 0; i < 3; i++) {\n            if (ImGui::Selectable(tr(compat_labels[i]), c == i)) {\n                gp.compat           = i;',
  'for (int i = 0; i < 4; i++) {\n            if (ImGui::Selectable(tr(compat_labels[i]), c == i)) {\n                gp.compat           = i;'),
 ('gp.stable() ? tr("→ mode stable") : tr("→ mode rapide")',
  'gp.mode() == COMPAT_STABLE ? tr("→ mode stable") : gp.mode() == COMPAT_BALANCED ? tr("→ mode équilibré") : tr("→ mode rapide")'),
])
edit(S + 'version.hpp', [('"1.1.027"', '"1.1.028"'), ('L"1.1.027"', 'L"1.1.028"')]) if False else None
