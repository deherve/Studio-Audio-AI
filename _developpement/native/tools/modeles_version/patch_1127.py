# 1.1.027 : Ideogram 4.6 Dev parmi les modèles d'images locaux (moteur stable-diffusion.cpp >= master-1218). Usage : python -X utf8 patch_1127.py
from pathlib import Path
N = Path(__file__).resolve().parents[2]


def sub(name, old, new):
    p = N / name
    s = p.read_bytes().decode('utf-8')
    nl = '\r\n' if '\r\n' in s else '\n'
    old, new = old.replace('\n', nl), new.replace('\n', nl)
    assert s.count(old) == 1, (name, old)
    p.write_bytes(s.replace(old, new).encode('utf-8'))


sub('src/ai_writer.cpp', '''          20, 4.0f, 158, 8.5f },
''', '''          20, 4.0f, 158, 8.5f },
        // 1.1.027 : banc du 13/12/2026 (RX 6700 XT, sd-cli master-1239, te=cpu, 12 étapes) : 57 s en 768 × 768 et 1024 × 576, 110 s en 1024 × 1024,
        // environ 6 Go de mémoire vidéo ; texte sans faute. Licence Ideogram 4.6 non commerciale (commercial permis sous 1 M$ de revenus annuels).
        { "ideogram", "Ideogram 4.6 Dev", "ideogram-4.6",
          { { "leejet/Ideogram-4.6-dev-GGUF", "ideogram_4.6-Q4_K_M.gguf", "ideogram_4.6-Q4_K_M.gguf", 5808999520ull },
            { "Qwen/Qwen3-VL-8B-Instruct-GGUF", "Qwen3VL-8B-Instruct-Q4_K_M.gguf", "Qwen3VL-8B-Instruct-Q4_K_M.gguf", 5027784800ull },
            { "unsloth/MOSS-Image-SFT-FP8", "vae/diffusion_pytorch_model.safetensors", "flux2_vae.safetensors", 249521372ull } },
          12, 1.0f, 57, 6.0f },
''')
sub('src/ai_writer.cpp', '''    return L" --diffusion-model \\"" + (dir / widen(f[0].file)).wstring() + L"\\" --llm \\"" + (dir / widen(f[1].file)).wstring() + L"\\" --vae \\"" +
           (dir / widen(f[2].file)).wstring() + L"\\"" + (f[0].file''', '''    if (std::string(f[0].file).rfind("ideogram", 0) == 0)  // 1.1.027 : encodeur de texte (5 Go) sur le processeur, comme au banc
        return L" --diffusion-model \\"" + (dir / widen(f[0].file)).wstring() + L"\\" --llm \\"" + (dir / widen(f[1].file)).wstring() + L"\\" --vae \\"" +
               (dir / widen(f[2].file)).wstring() + L"\\" --backend \\"te=cpu\\"";
    return L" --diffusion-model \\"" + (dir / widen(f[0].file)).wstring() + L"\\" --llm \\"" + (dir / widen(f[1].file)).wstring() + L"\\" --vae \\"" +
           (dir / widen(f[2].file)).wstring() + L"\\"" + (f[0].file''')
sub('src/app_cover.cpp', '''bool App::image_offload(const LocalImageModel & m) {
''', '''bool App::image_offload(const LocalImageModel & m) {
    // 1.1.027 : Ideogram sur carte de 8 Go : poids en mémoire vive (même temps au banc ; pas essayé sur une vraie carte de 8 Go)
    if (std::string(m.id) == "ideogram") return gpu_profile().gpu.vram <= 8.5 * 1024.0 * 1024 * 1024;
''')
sub('src/app_aiset.cpp', '''                else if (std::string(m.id) == "sdxl")''', '''                else if (std::string(m.id) == "ideogram") muted_wrapped(tr("Texte sans faute et vraie mise en page d'affiche : le choix pour les pochettes avec titre. Environ 1 minute par image (2 minutes en 1024 × 1024). Licence Ideogram : usage commercial permis sous 1 million de dollars de revenus annuels, contenu à relire avant de le publier."));
                else if (std::string(m.id) == "sdxl")''')
sub('src/app_models.cpp', '''        { N_("Pochettes et clips"), "SDXL-Lightning",''', '''        { N_("Pochettes et clips"), "Ideogram 4.6 Dev", N_("Ideogram non commerciale : usage commercial permis sous 1 M$ de revenus annuels (filtrage et relecture du contenu demandés)"), true },
        { N_("Pochettes et clips"), "SDXL-Lightning",''')
sub('src/version.hpp', '#define STUDIO_VERSION   "1.1.026"', '#define STUDIO_VERSION   "1.1.027"')
sub('src/version.hpp', '#define STUDIO_VERSION_W L"1.1.026"', '#define STUDIO_VERSION_W L"1.1.027"')
sub('make_distribution.ps1', '''Copy-Item "$root\\outils\\sd-vulkan\\ggml.txt" "$dist\\LICENSES\\ggml-MIT.txt" -Force
''', '''Copy-Item "$root\\outils\\sd-vulkan\\ggml.txt" "$dist\\LICENSES\\ggml-MIT.txt" -Force
foreach ($n in 'boringssl', 'libwebp', 'libwebm') { if (Test-Path "$root\\outils\\sd-vulkan\\$n.txt") { Copy-Item "$root\\outils\\sd-vulkan\\$n.txt" "$dist\\LICENSES\\$n.txt" -Force } }  # 1.1.027 : moteur d'images plus récent
''')
(N / 'src/app.rc').touch()
print('OK')
