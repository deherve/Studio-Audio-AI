![Studio Audio AI](presentation.png)

# Studio Audio AI

**[English](#english) · [Français](#français)**

[![Donate with PayPal / Faire un don avec PayPal](https://img.shields.io/badge/PayPal-Donate%20%2F%20Faire%20un%20don-0070ba?logo=paypal&logoColor=white)](https://www.paypal.com/donate/?hosted_button_id=CASVBK5K77DHC)

---

## Soutenir le projet / Support the project

**Français** : Studio Audio AI est gratuit et sous licence MIT. Je le développe seul, et mon abonnement actuel à l'assistant de développement m'impose des quotas qui limitent le rythme des évolutions. Si le Studio vous est utile, vous pouvez m'aider à prendre un abonnement plus poussé, pour avancer sans être freiné par ces limites. Le don est entièrement libre : il ne donne aucun avantage, aucune licence, et ne change ni les conditions d'utilisation du Studio, ni les licences des modèles utilisés. Merci pour votre soutien !

**English**: Studio Audio AI is free and MIT-licensed. I develop it on my own, and the usage quota of my current AI-assistant plan limits how fast I can move. If the Studio is useful to you, you can help me move to a higher plan so I can keep developing without hitting those limits. Donations are entirely voluntary: they give no perks and no licence, and do not change the Studio's terms of use or the licences of the models it uses. Thank you for your support!

[**Faire un don via PayPal / Donate via PayPal**](https://www.paypal.com/donate/?hosted_button_id=CASVBK5K77DHC)
## English

**Studio Audio AI** is a native Windows application that composes complete songs **locally**, on your own graphics card, with the **YuE2-3B** music model. It writes lyrics, generates vocals and instruments, organises your tracks into bands and albums, draws the covers and makes animated music videos with synchronised lyrics. Nothing is sent to a server: models, tracks and settings all stay in the program folder.

### Features

**Music generation**
- Songs (with vocals) or instrumentals, up to about 10 minutes (long tracks are generated in 2 or 3 parts and joined automatically).
- Style built from about 335 tags (genres, mood, voice, instruments, sound, tempo), or free text; 10 lyric languages.
- "Style to avoid" (negative tags), style presets, personal song structures, shareable `.yue2pack` style packs.
- LoRA support: a catalogue of 40 downloadable LoRA, plus your own (trigger words added automatically).
- Covers: re-sing an existing audio file in another style; analysis of a track (genres, tempo, key, lyrics with Whisper, online lyrics lookup).
- Generation queue with pause, several versions, fixed or random seed, choice of quantisation (Q8_0, Q6_K, Q5_K_M) and solver (speed / precision). Optional deeper model **YuE2-RS-FTW-4.6B** (v2, 38 layers, about 35% slower, no LoRA, downloaded from the Settings).

**Compose with AI**
- An AI writes a whole track (title, style, lyrics) or a **whole album of 1 to 50 tracks** in one go, from a theme, a mood and an influence.
- Built-in local AI (llama.cpp on the graphics card, model downloaded on demand), a local server (Ollama, LM Studio…) or an online service with your own API key.
- Varied lyrics: words to avoid, repeated lines removed, phrases already used in the album avoided; complete an existing album or continue an existing band.

**Albums, covers and videos**
- Library organised as `Audios\<Band>\<Album>\<NN. Title>\`, with filters, sorting, 4 card layouts, approved / to-check marks.
- Covers drawn locally (FLUX.3 klein, Ideogram 4.6, Iris, Qwen-Image, Z-Image Turbo, SDXL-Lightning, MOSS) or by an online service, in 1:1, 16:9 and 9:16.
- Export of an album to FLAC / MP3 / WAV with embedded cover.
- Videos for YouTube (16:9), TikTok (9:16) and Instagram (1:1): still image, or **animated clip** with lyrics synchronised by Whisper and one image per scene written by the local AI from the lyrics.
- **Shorts** (9:16, 15 to 90 s) centred on the chorus, one at a time or in series for an album or the whole library.
- AI-written descriptions of the band, the album and each track.

**Reliability**
- Quality check without listening: length, sung lyrics, abnormal silences, long-track part too short; tracks to redo get a red thumb.
- Daily automatic backup of settings, styles, LoRA list and track sheets; missing models reported at startup.
- Video memory check before each generation, GPU usage limit, CPU / GPU / memory gauges.
- Update notice when a new release is published on GitHub.
- Interface in 10 languages (English, French, Spanish, Italian, German, Portuguese, Japanese, Korean, Mandarin, Cantonese) and 7 themes.

### Screenshots

![Studio Audio AI](ressources/aide/img/en/principal.jpg)

| | |
|---|---|
| ![Compose with AI](ressources/aide/img/en/composer.jpg) | ![Albums](ressources/aide/img/en/albums.jpg) |
| ![Videos](ressources/aide/img/en/videos.jpg) | ![Settings](ressources/aide/img/en/reglages_systeme.jpg) |

### Requirements

- Windows 10 or 11, 64-bit.
- A **Vulkan** graphics card (AMD, Nvidia or Intel) with plenty of video memory. Developed and tested on an **AMD Radeon RX 6700 XT 12 GB**; Nvidia cards are supported but untested (optional CUDA engine).
- 16 GB of RAM recommended.
- Disk space: about 5 GB for the music models, more for the optional AI, image and transcription models.

### Installation

1. Download `StudioAudioAI-<version>.zip` from the [Releases](https://github.com/deherve/Studio-Audio-AI/releases/latest) page.
2. Unzip it wherever you like: the folder is self-contained (models, library and settings stay inside) and can be copied to another drive or PC.
3. Run **Studio Audio AI.exe**. On first launch, it offers to download the YuE2-3B models from Hugging Face (about 4.6 GB) into the `modeles\` folder, or to let you copy model files you already have.
4. Optional models (local AI, covers, lyrics transcription, LoRA) are downloaded on demand from the Settings.

The full user guide is built into the application (**Help** button or **F1**).

### Building from source

This repository contains **only the sources**. Models, tracks, settings, API keys, executables, ffmpeg and demo audio are not included. To build:

- `_developpement/yue2.cpp`: <https://github.com/ServeurpersoCom/yue2.cpp>, with the patches in `_developpement/patches`;
- `_developpement/whisper.cpp`: <https://github.com/ggml-org/whisper.cpp>;
- `_developpement/native/third_party/ffmpeg_essentials`: ffmpeg for Windows (only needed for the distribution zip);
- Visual Studio 2022 (C++20), CMake, Vulkan SDK.

Then run `_developpement/build_studio_natif.cmd`, and `_developpement/native/make_distribution.ps1` to make the zips. Technical details: [_developpement/README.md](_developpement/README.md).

Built with C++20, Win32, DirectX 11 and [Dear ImGui](https://github.com/ocornut/imgui).

### Support the project

Studio Audio AI is free and will stay free, with no licence, no limits and no paid features. I develop it on my own, with the help of an AI assistant, and my current subscription is too limited for sustained development: I regularly have to stop and wait for the usage quota to reset.

If the program is useful to you, a donation would help me move to a higher subscription and keep improving it without those interruptions. Donations are entirely voluntary and give no special access: everyone gets the same program.

[Donate with PayPal](https://www.paypal.com/donate/?hosted_button_id=CASVBK5K77DHC)

Thank you for your support!

### Licences and usage

> **Non-commercial use.** The **YuE2** music models are released under **CC BY-NC 4.0** and the **Essentia** audio-analysis models under **CC BY-NC-SA 4.0**. Selling the tracks, covers and videos made with Studio Audio AI is subject to the licences of the models used: refer to the table below (also shown in Settings › System).

| Component | Licence |
|---|---|
| YuE2-3B models (music) | CC BY-NC 4.0 (non-commercial) |
| YuE2-RS-FTW-4.6B (optional music model, Ruach Studio) | CC BY-NC-SA 4.0 (non-commercial) |
| Essentia models (audio analysis) | CC BY-NC-SA 4.0 (non-commercial) |
| MERT-v2, SheetSage2 (covers, scores) | CC BY-NC 4.0 (non-commercial) |
| LoRA from the catalogue | each LoRA has its own licence, often non-commercial |
| Whisper models and whisper.cpp | MIT |
| llama.cpp, stable-diffusion.cpp, ggml, ONNX Runtime | MIT |
| Qwen 3, Qwen 2.5 7B/14B, Mistral Nemo/Small (text AI) | Apache 2.0 |
| Qwen 2.5 3B (text AI) | Qwen Research (non-commercial) |
| Llama 3.1, Gemma 2/3 (text AI) | Llama 3.1 Community License, Gemma Terms of Use |
| SDXL-Lightning (covers) | CreativeML OpenRAIL++-M |
| Z-Image Turbo, MOSS-Image (covers) | Apache 2.0 |
| FLUX.3 klein (covers) | FLUX Kommunity License (commercial use of the images only under US$5M annual revenue, with content filtering and AI disclosure where required) |
| ffmpeg (distribution build) | GPL v3 |

The component licences shipped with the program are in the `LICENSES` folder of the zip. The source code of Studio Audio AI itself is released under the **MIT licence** (see [LICENSE](LICENSE)); this does not change the licences of the models.

Models are downloaded from their official Hugging Face pages; check each model's licence before any public or commercial use of your creations.

---

## Français

**Studio Audio AI** est une application Windows native qui compose des chansons complètes **en local**, sur votre propre carte graphique, avec le modèle musical **YuE2-3B**. Elle écrit les paroles, génère la voix et les instruments, range vos morceaux par groupes et par albums, dessine les pochettes et fabrique des clips animés avec les paroles synchronisées. Rien n'est envoyé à un serveur : modèles, morceaux et réglages restent dans le dossier du programme.

![Studio Audio AI](ressources/aide/img/principal.jpg)

### Fonctions

**Génération de musique**
- Chansons (avec voix) ou instrumentaux, jusqu'à environ 10 minutes (les morceaux longs sont générés en 2 ou 3 parties puis assemblés automatiquement).
- Style composé à partir d'environ 335 balises (genres, ambiance, voix, instruments, son, tempo), ou en texte libre ; paroles en 10 langues.
- « Style à éviter » (balises négatives), préréglages de style, structures personnelles, packs de styles `.yue2pack` à partager.
- LoRA : catalogue de 40 LoRA téléchargeables, plus les vôtres (mot déclencheur ajouté automatiquement).
- Reprises : rechanter un fichier audio existant dans un autre style ; analyse d'un morceau (genres, tempo, tonalité, paroles avec Whisper, recherche des paroles sur Internet).
- File de génération avec pause, plusieurs versions, graine fixe ou aléatoire, choix de la quantification (Q8_0, Q6_K, Q5_K_M) et du solveur (vitesse / précision). Modèle facultatif plus profond **YuE2-RS-FTW-4.6B** (v2, 38 couches, environ 35 % plus lent, sans LoRA, téléchargé depuis les Réglages).

**Composer avec l'IA**
- Une IA écrit un morceau complet (titre, style, paroles) ou **un album entier de 1 à 50 morceaux** d'un coup, d'après un thème, une ambiance et une influence.
- IA locale intégrée (llama.cpp sur la carte graphique, modèle téléchargé à la demande), serveur local (Ollama, LM Studio…) ou service en ligne avec votre propre clé d'API.
- Paroles variées : mots à éviter, lignes recopiées retirées, phrases déjà utilisées dans l'album évitées ; compléter un album existant ou poursuivre un groupe existant.

**Albums, pochettes et vidéos**
- Bibliothèque rangée en `Audios\<Groupe>\<Album>\<NN. Titre>\`, avec filtres, tris, 4 présentations de cartes, marques « validé » / « à problème ».
- Pochettes dessinées en local (FLUX.3 klein, Ideogram 4.6, Iris, Qwen-Image, Z-Image Turbo, SDXL-Lightning, MOSS) ou par un service en ligne, en 1:1, 16:9 et 9:16.
- Export d'un album en FLAC / MP3 / WAV avec la pochette intégrée.
- Vidéos pour YouTube (16:9), TikTok (9:16) et Instagram (1:1) : image fixe, ou **clip animé** avec les paroles synchronisées par Whisper et une image par scène, écrite par l'IA locale d'après les paroles.
- **Shorts** (9:16, 15 à 90 s) centrés sur le refrain, un par un ou en série pour un album ou toute la bibliothèque.
- Descriptions du groupe, de l'album et de chaque morceau rédigées par l'IA.

**Fiabilité**
- Contrôle qualité sans réécoute : durée, paroles chantées, silences anormaux, partie de morceau long trop courte ; les morceaux à refaire reçoivent un pouce rouge.
- Sauvegarde automatique quotidienne des réglages, styles, liste des LoRA et fiches des morceaux ; modèles manquants signalés au démarrage.
- Vérification de la mémoire vidéo avant chaque génération, limite d'utilisation de la carte, compteurs processeur / carte / mémoire.
- Pastille « Mettre à jour » dès qu'une nouvelle version est publiée sur GitHub.
- Interface en 10 langues (français, anglais, espagnol, italien, allemand, portugais, japonais, coréen, mandarin, cantonais) et 7 thèmes.

### Captures

| | |
|---|---|
| ![Composer avec l'IA](ressources/aide/img/composer.jpg) | ![Albums](ressources/aide/img/albums.jpg) |
| ![Vidéos](ressources/aide/img/videos.jpg) | ![Réglages](ressources/aide/img/reglages_systeme.jpg) |

### Configuration requise

- Windows 10 ou 11, 64 bits.
- Une carte graphique compatible **Vulkan** (AMD, Nvidia ou Intel) avec beaucoup de mémoire vidéo. Développé et testé sur une **AMD Radeon RX 6700 XT 12 Go** ; les cartes Nvidia sont prises en charge mais non testées (moteur CUDA facultatif).
- 16 Go de mémoire vive conseillés.
- Espace disque : environ 5 Go pour les modèles de musique, davantage pour les modèles facultatifs (IA, images, transcription).

### Installation

1. Téléchargez `StudioAudioAI-<version>.zip` sur la page [Releases](https://github.com/deherve/Studio-Audio-AI/releases/latest).
2. Décompressez-le où vous voulez : le dossier est autonome (modèles, bibliothèque et réglages restent dedans) et peut être copié sur un autre disque ou un autre PC.
3. Lancez **Studio Audio AI.exe**. Au premier lancement, il propose de télécharger les modèles YuE2-3B depuis Hugging Face (environ 4,6 Go) dans le dossier `modeles\`, ou de copier vous-même des modèles déjà présents sur votre PC.
4. Les modèles facultatifs (IA locale, pochettes, transcription des paroles, LoRA) se téléchargent à la demande depuis les Réglages.

Le guide complet est intégré à l'application (bouton **Aide** ou touche **F1**).

### Compiler depuis les sources

Ce dépôt ne contient **que les sources**. Modèles, morceaux, réglages, clés d'API, exécutables, ffmpeg et démos audio n'y sont pas. Pour compiler, il faut aussi :

- `_developpement/yue2.cpp` : <https://github.com/ServeurpersoCom/yue2.cpp>, avec les correctifs de `_developpement/patches` ;
- `_developpement/whisper.cpp` : <https://github.com/ggml-org/whisper.cpp> ;
- `_developpement/native/third_party/ffmpeg_essentials` : ffmpeg pour Windows (seulement pour fabriquer le zip) ;
- Visual Studio 2022 (C++20), CMake, le SDK Vulkan.

Puis lancer `_developpement/build_studio_natif.cmd`, et `_developpement/native/make_distribution.ps1` pour les zips. Détails techniques : [_developpement/README.md](_developpement/README.md).

Écrit en C++20, Win32, DirectX 11 et [Dear ImGui](https://github.com/ocornut/imgui).

### Soutenir le projet

Studio Audio AI est gratuit et le restera, sans licence, sans limitation et sans fonction payante. Je le développe seul, avec l'aide d'un assistant IA, et mon abonnement actuel est trop limité pour un développement soutenu : je dois régulièrement m'arrêter et attendre que mon quota d'utilisation se renouvelle.

Si le programme vous est utile, un don m'aiderait à passer à un abonnement plus complet et à continuer de l'améliorer sans ces interruptions. Les dons sont entièrement libres et ne donnent aucun accès particulier : tout le monde a le même programme.

[Faire un don avec PayPal](https://www.paypal.com/donate/?hosted_button_id=CASVBK5K77DHC)

Merci pour votre soutien !

### Licences et usage

> **Usage non commercial.** Les modèles musicaux **YuE2** sont publiés sous licence **CC BY-NC 4.0** et les modèles d'analyse audio **Essentia** sous **CC BY-NC-SA 4.0**. La commercialisation des morceaux, pochettes et vidéos créés avec Studio Audio AI est soumise aux licences des modèles utilisés : référez-vous au tableau ci-dessous (aussi affiché dans Réglages › Système).

| Composant | Licence |
|---|---|
| Modèles YuE2-3B (musique) | CC BY-NC 4.0 (non commercial) |
| YuE2-RS-FTW-4.6B (modèle de musique facultatif, Ruach Studio) | CC BY-NC-SA 4.0 (non commercial) |
| Modèles Essentia (analyse audio) | CC BY-NC-SA 4.0 (non commercial) |
| MERT-v2, SheetSage2 (reprises, partitions) | CC BY-NC 4.0 (non commercial) |
| LoRA du catalogue | chaque LoRA a sa licence, souvent non commerciale |
| Modèles Whisper et whisper.cpp | MIT |
| llama.cpp, stable-diffusion.cpp, ggml, ONNX Runtime | MIT |
| Qwen 3, Qwen 2.5 7B/14B, Mistral Nemo/Small (IA de texte) | Apache 2.0 |
| Qwen 2.5 3B (IA de texte) | Qwen Research (non commercial) |
| Llama 3.1, Gemma 2/3 (IA de texte) | Llama 3.1 Community License, Gemma Terms of Use |
| SDXL-Lightning (pochettes) | CreativeML OpenRAIL++-M |
| Z-Image Turbo, MOSS-Image (pochettes) | Apache 2.0 |
| FLUX.3 klein (pochettes) | FLUX Kommunity License (usage commercial des images seulement sous 5 M$ de revenus annuels, avec filtrage du contenu et mention IA si la loi l'exige) |
| ffmpeg (version livrée) | GPL v3 |

Les licences des composants livrés sont dans le dossier `LICENSES` du zip. Le code source de Studio Audio AI lui-même est publié sous **licence MIT** (voir [LICENSE](LICENSE)) ; cela ne change pas les licences des modèles.

Les modèles sont téléchargés depuis leurs pages officielles sur Hugging Face ; vérifiez la licence de chaque modèle avant toute utilisation publique ou commerciale de vos créations.
