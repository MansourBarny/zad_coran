# CLAUDE.md — projet « zad_coran » (زادك للآخرة)

> **ARCHIVÉ le 2026-12-11** (tag Git `archive-zad-coran-2026-12-11`). Les comptes @zad_coran (Instagram, TikTok, Facebook, YouTube) deviennent ceux de la librairie en ligne **مِداد السَّلَف — Maktabat Midad as-Salaf**. Le nouveau projet est dans `C:\Users\Moi\Documents\Midad_as-Salaf` : y travailler, pas ici. Le projet frère `nour/` (@nourun.alaa.nour) n'est pas concerné.

Ce fichier est la mémoire du projet : Claude Code le lit automatiquement quand une session s'ouvre dans ce dossier (`C:\Users\Moi\Documents\zad_coran`). Le tenir à jour à la fin de chaque séance de travail (section « Journal »), puis commit + push.

**Git (décision de l'utilisateur, 2026-12-02)** : chaque commit est fusionné dans `main` et poussé **sans redemander**, y compris quand la session travaille sur une branche `claude/…` (avance rapide de la branche vers `main`).

## 1. Objectif

Mansour (l'utilisateur) publie des **reels islamiques animés** en arabe sur Instagram et TikTok (**@zad_coran**). Il fournit des audios (dawah, histoires de la Sîra et des Compagnons) qu'il a le droit d'utiliser ; Claude fabrique les reels, rédige les publications, les programme et aide à gérer les comptes, avec un but : **un maximum d'abonnés et de vues**.

L'utilisateur écrit en français et veut **rapidité + qualité d'animation**. Il a donné l'autorisation d'installer des outils et de résoudre les problèmes sans demander. Ses demandes arrivent **dans Claude Code** (cette session ou une nouvelle). WhatsApp est abandonné (décision du 2026-12-02).

**Projet frère (2026-12-03) : `@nourun.alaa.nour` (نورٌ على نور)**, des reels de récitation du Coran (texte du mushaf surligné mot par mot, traduction anglaise, grands récitateurs) sur de nouveaux comptes Instagram, TikTok, Facebook et YouTube. Tout est dans **`nour/`** : son `README.md` dit où en est le sujet et comment fabriquer un reel (moteur propre, `nour/engine/nour.py`). Il vit ici parce que ce dépôt est public (URL raw pour Metricool).

## 2. Règles de contenu (non négociables)

- Le **Prophète ﷺ n'est jamais dessiné** (ni visage, ni corps) : uniquement une **colonne de lumière (نور)** avec des étincelles (`NUR()` dans `engine/scenes.py`). Les **autres prophètes** (ex. Ibrahim) aussi en lumière (`LIGHT2`).
- Les Compagnons et les autres personnages sont dessinés **sans visage** (tête couleur peau + barbe), style flat.
- Style calqué sur la page Instagram `ta_ammull` : fond crème papier, grand titre arabe bordeaux (Noto Naskh Arabic Bold), mot-clé doré, pastille, illustration flat en bas, sous-titres mot par mot (mot prononcé en doré). Ne jamais copier leur nom ni leur logo.
- Chaque reel porte le tag **`@zad_coran`** sous le titre. Un audio trop long est découpé en parties à des pauses naturelles ; la pastille de couverture et la ligne du tag affichent **« Part 1 », « Part 2 »…** ; les parties non finales se terminent par « يُتبَع في Part N… », la dernière par l'appel au partage (صدقة جارية).
- Produire **un reel d'abord** et attendre la validation de l'utilisateur avant de rendre les autres d'un nouveau lot (sauf s'il dit le contraire).
- Les sous-titres sont le texte **réellement prononcé** (dialecte égyptien compris), corrigé à la main : Whisper se trompe beaucoup en dialecte. Ne jamais attribuer au Prophète ﷺ des paroles qu'il n'a pas dites. Signaler à l'utilisateur les passages incertains.
- **Aucun crédit de voix** : ni dans les légendes, ni dans les vidéos, ni dans les titres (décision de l'utilisateur, 2026-12-02). Les reels sont présentés comme le travail de @zad_coran ; ne jamais pour autant attribuer la voix à l'utilisateur.

## 3. Comptes, connecteurs et accès

| Quoi | Détail |
|---|---|
| Instagram | `@zad_coran`, nom « Zad \| زادك للآخرة 📖 », bio écrite le 2026-12-02 |
| TikTok | `@zad_coran`, nom « zad \| زادك للآخرة 📖 » (modifiable à partir du 7 déc. 2026), bio écrite le 2026-12-02 |
| Photo de profil | `profile/avatar_warm.png` (personnage qui lit le Coran) ; à téléverser **par l'utilisateur** (le navigateur intégré ne peut pas envoyer de fichier) |
| Metricool (connecteur) | marque **8499558**, fuseau **Africa/Casablanca**, Instagram + TikTok + **Facebook** (page « zadcoran », id 1490199200841363) + **YouTube** (chaîne UCekilu7K1Z7RvCUfxnoHxXw), reliés le 2026-12-02 ; outils `createScheduledPost`, `getScheduledPosts`, `getBestTimeToPostByNetwork`… |
| Windsor.ai (connecteur) | état au 2026-12-03 : **Facebook (page ZadCoran) ✅, TikTok ✅, Instagram ❌** (« password_changed », à reconnecter seulement si l'utilisateur le veut), YouTube non relié ; actions Instagram (commentaires, réponses, publication immédiate par URL publique, suppression) et Facebook (posts, reels **≤ 90 s seulement**, suppression) ; **ne modifie pas la légende d'un reel publié** |
| Facebook | page **zadcoran** (id 1490199200841363), créée par l'utilisateur et reliée à Metricool le 2026-12-02 ; publication en `facebookData: {"type":"REEL"}` |
| YouTube | chaîne **UCekilu7K1Z7RvCUfxnoHxXw**, reliée à Metricool par l'utilisateur le 2026-12-02 ; publication en Short : `youtubeData: {"title": hook + Part N/M + « \| thème » (≤ 100 car.), "type":"short", "privacy":"public", "tags":[5 mots-clés], "category":"EDUCATION", "madeForKids":false, "isAiGeneratedContent":false}` (illustrations flat, pas de contenu réaliste à déclarer). Un Short doit durer ≤ 3 min |
| Navigateur intégré | **Ne plus s'y connecter à Instagram, Facebook ni TikTok** (décision du 2026-12-03 : les connexions depuis des endroits nouveaux ont fait bloquer les comptes, l'utilisateur a dû refaire ses mots de passe). Metricool y est connecté (lecture des pages d'analyse). Pas connecté à GitHub |
| GitHub | compte **MansourBarny** ; ce dépôt public = `https://github.com/MansourBarny/zad_coran` ; identifiants stockés par Git Credential Manager (un `git push` marche depuis le shell avec `GCM_INTERACTIVE=never`) ; `gh` n'est **pas** connecté. Le dépôt `MansourBarny/main` est un ancien projet de data science : ne pas y toucher |

**Publication** : un classifieur de sécurité bloque la publication automatique tant que l'utilisateur n'a pas validé le contenu exact. Méthode qui marche : créer les posts Metricool en **brouillon** (`"draft": true`), puis l'utilisateur valide dans l'app Metricool, ou confirme dans le chat le texte exact et Claude les passe en programmés.

## 4. Machine et outils

- PC : i5-8250U (4 cœurs), 8 Go de RAM, pas de GPU, disque C: souvent presque plein (vérifier l'espace libre avant un gros rendu).
- Python 3.12 : `%LOCALAPPDATA%\Programs\Python\Python312\python.exe` (paquets : playwright, numpy, pillow, opencv-python-headless).
- FFmpeg 9.1 (winget) : trouvé automatiquement par `render.py` et `transcribe_cpp.ps1`.
- Chrome système, utilisé par Playwright (`channel="chrome"`) ; ne pas télécharger les navigateurs Playwright (disque).
- whisper.cpp + modèle `ggml-large-v3-turbo-q5_0.bin` : `%LOCALAPPDATA%\zad_tools\` (`whisper\whisper-cli.exe`, `models\`). faster-whisper ne marche pas sur cette machine (mémoire).
- Git : `C:\Program Files\Git\cmd\git.exe` ; GitHub CLI : `C:\Program Files\GitHub CLI\gh.exe`.

## 5. Arborescence

```
CLAUDE.md          ce fichier (mémoire du projet)
STRATEGIE.md       stratégie de croissance et de publication
publication.md     légendes / hashtags / planning du 1er lot
reels/             vidéos finales 1080x1920 (H.264 30 i/s + AAC)
covers/            couvertures (1re image de chaque reel)
profile/           photos de profil
memory/            notes de mémoire détaillées (une note = un sujet)
engine/            le moteur
  kit.js / kit.html   bibliothèque d'illustrations SVG (personnages, décors, Kaaba, Aqsa, nur, jardin…)
  scenes.py           modèles de scènes (medina, desert, kaaba_scene, interior, garden, NUR, bubble, label…)
  words.py            lecture du JSON whisper + découpage brut
  build.py            alignement du texte corrigé sur les horodatages + découpage des sous-titres
  reel1.py reel2.py reel3.py   définitions des reels (texte corrigé, parties, scènes)
  prep.py             rend calques + textes avec Chrome -> work/<id>/assets + meta.json
  render.py           anime et encode -> out/<id>.mp4
  gallery.py          aperçu rapide de scènes (JSON -> PNG)
  transcribe_cpp.ps1  transcription
  specs/              specs JSON des reels déjà faits
fonts/             polices (Noto Naskh Arabic, Amiri…)
audio/  inbox/  work/  out/    ignorés par Git (sources et fichiers intermédiaires)
```

## 6. Fabriquer un reel à partir d'un nouvel audio

1. Mettre l'audio dans `audio/audioN.mp3` (N = numéro suivant ; déjà utilisés : 1, 2, 3, 7).
2. Transcrire : `powershell -File engine\transcribe_cpp.ps1 N` (≈ 4 min par minute d'audio sur ce PC).
3. Lire les phrases : `cd engine; python words.py N`. Corriger le texte, choisir les points de découpe en parties (≤ ~2:20 chacune, coupure sur un moment de suspense : chercher le temps exact d'un mot dans `load_words(N)`).
4. Écrire `engine/reelN.py` sur le modèle de `reel3.py` : `SPANS` = (phrase_i, phrase_j, texte corrigé) ou (temps_s, temps_e, texte) ; `SCENES` = liste de {"s": temps audio de début, "items": …, "motes", "cam"} ; titre, sous-titre, pastille « Part N », tag, carte de fin. Puis `python reelN.py`.
5. Préparer : `python engine\prep.py work\<id>.json` (depuis la racine du projet).
6. Vérifier des images : `python engine\render.py <id> --frames 0,30,60` → `work/<id>/frame_*.jpg` (couverture à t=0 !).
7. Rendre : `python engine\render.py <id>` (≈ 10 i/s ; lancer 2 rendus en parallèle avec `X264_THREADS=2`, `CV_THREADS=1`).
8. Copier `out/<id>.mp4` dans `reels/`, extraire la couverture dans `covers/` (image à t = 0 : titre + accroche + pastille), puis **couper la seconde de silence du début** (`lead` = 1 s) pour la version publiée : `ffmpeg -ss 0.95 -i reels/<id>.mp4 -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 44100 -movflags +faststart reels/<id>_v2.mp4`. Publier `<id>_v2.mp4` avec `videoThumbnailUrl` = la couverture (raw GitHub). Raison : sur TikTok, 20 % des spectateurs partaient pendant cette seconde muette (analyse du 3 déc.). Envoyer le fichier à l'utilisateur pour validation.
9. Commit + push, puis brouillons Metricool avec le lien `https://raw.githubusercontent.com/MansourBarny/zad_coran/main/reels/<id>.mp4`.

**Session cloud (Linux, 2026-12-05)** : transcription `python engine/transcribe_fw.py N [large-v3-turbo|large-v3] [suffixe]` (faster-whisper ; lancer avec `HF_HUB_DISABLE_XET=1` ; huggingface.co et us.aws.cdn.hf.co sont autorisés dans l'environnement « Par défaut ») ; `prep.py` et `gallery.py` prennent Chromium (`/opt/pw-browsers/chromium`) si Chrome manque ; rendu ≈ 40 i/s avec `X264_THREADS=4`.

**Ouverture et animation (2026-12-05, à garder pour tous les nouveaux reels)** — modèle : `engine/reel7.py`.
- Ouverture à froid : `make_cut(src, [(s, e), …], "7p1")` (dans `build.py`) monte un audio qui commence par la phrase la plus forte, puis l'histoire ; les sous-titres sont recalés tout seuls. `lead: 0` (aucune seconde muette, plus besoin de la version `_v2`), `cap_full: t` (la phrase d'accroche est affichée en entier dès l'image 0).
- Spec : `title_anim` (le titre s'installe en mouvement), `title_hl` (mot doré dans le titre), `cap_pop` (le mot prononcé saute), `progress` (barre de progression en haut), `fx` : `shake` / `punch` / `flash` à un temps donné, `cam.kick` (zoom rapide en début de scène), `cam.px0/px1` (travelling), `cover_at` + `render.py <id> --cover` (couverture faite à part, avec sous-titre et pastille).
- Animations de calques : `slide` (entrée amortie), `swing` / `dig` / `puff` (coup d'outil, corps, poussière), `tremble`. Scène : un plan toutes les 3 à 5 s (couper, ou gros plan avec une autre `cam`), jamais 8 s sur le même plan.

Mise en page : 1080x1920 ; titre en haut (≈ y 120-430), tag, sous-titres (y ≈ 440-700, Naskh 66 px), illustration de y = 660 à 1920 (calque 1080x1200, fondu en haut, zoom lent 1.06→1.13 centré à y = 1000). Les étiquettes (`label`) se placent dans le ciel (y ≈ 300-470 du calque), jamais en bas (masquées par l'interface d'Instagram).

## 6 bis. Consigne permanente de l'utilisateur (2026-12-02)

« Je vais te partager des audios et tu vas faire le même processus pour avoir des reels et les publier ; garde toujours les yeux sur **maximiser les abonnés et les vues** ; je te demanderai parfois des **analyses des comptes** pour voir quoi améliorer et choisir la stratégie la plus efficace. »

À chaque nouvel audio, sans qu'il ait besoin de le redemander :
1. Pipeline §6 (transcription, texte corrigé, découpage en Part, scènes, rendu), en respectant toutes les règles §2.
2. Envoyer le 1er reel du lot pour validation, puis les autres.
3. Rédiger les publications selon `STRATEGIE.md` (hook, appel au commentaire, 5 hashtags, premier commentaire, Part N/M), créer les posts Metricool en **brouillon** sur **Instagram + TikTok + Facebook (Reel) + YouTube (Short)**, et les passer en programmés (`updateScheduledPost`, `draft:false`, contenu complet) dès que l'utilisateur dit de valider. Rythme : **2 par jour, 10:00 et 18:00 Casablanca** dès que la réserve le permet (règles dans `STRATEGIE.md`, Principes §1) ; vérifier d'abord les créneaux déjà pris avec `getScheduledPosts` ; les parties d'une série gardent leur créneau, sur des jours consécutifs.
4. Copier les vidéos dans `reels/` et `covers/`, mettre à jour le journal §7, commit + push.
5. Toujours se demander ce qui augmente les abonnés et les vues : meilleur hook dans les 3 premières secondes, sujet porteur, durée, heure. Le proposer.

## 6 quater. Leçons du premier lot (2026-12-02) — à appliquer à chaque publication

1. **Une légende se fige avant d'être programmée.** Texte, mentions, crédits : tout est tranché avec l'utilisateur **avant** `draft:false`. Le 2 déc., une décision prise 4 min avant le départ (retirer un crédit) a obligé l'utilisateur à corriger trois réseaux à la main.
2. **Metricool verrouille un post dès son heure de départ** (erreur 409 « already being published ») : plus de modification ni d'annulation. Toute retouche se fait **au moins 15 min avant** ; vérifier l'heure réelle (`date -u`) avant de toucher un post proche de son créneau.
3. **Durée réelle de publication** (reel de 2:20) : Facebook et TikTok ≈ 5 min, Instagram plus de 10 min. Tant que le statut est `PUBLISHING`, **ne pas recréer le post** (risque de doublon) ; ne le refaire que s'il passe en `FAILED`.
4. **Après publication, aucune API ne change une légende de reel** (ni Metricool, ni Windsor). Instagram et Facebook : l'utilisateur la modifie à la main (« … » → Modifier). TikTok : non modifiable, seule issue = supprimer et republier. Une erreur de légende sur TikTok coûte donc la vidéo.
5. **Nouveau réseau relié** : l'ajouter à tous les posts encore `PENDING` (`updateScheduledPost`, contenu complet + `facebookData` / `youtubeData`) ; pour un post trop proche du départ, créer un post séparé pour ce seul réseau sur un créneau libre (Burda YouTube, 14:00).
6. **Avant de dire « publié » ou « pas publié »**, lire le statut par réseau dans `getScheduledPosts` (`PENDING` / `PUBLISHING` / `PUBLISHED` + `publicUrl`). L'utilisateur croyait le Burda non publié alors qu'il était en cours.
7. **Demande ambiguë** (« le répertoire, son auteur est Hicham ») : chercher d'abord l'endroit exact (dépôt + légendes Metricool), le montrer, puis agir. L'utilisateur veut que les reels apparaissent comme le travail de @zad_coran.
8. **« Valide, tu as mes permissions »** = passer directement en programmé (`draft:false`) ; ça a fonctionné le 2 déc. sans blocage. Dire après coup ce qui a été programmé, réseau par réseau.
9. **Heure de Casablanca** : le 2026-12-02, Casablanca = **UTC+0** (vérifié : `creationDate` Metricool = `date -u`). Utiliser cet offset dans les dates ISO tant que ce n'est pas revérifié.

Les leçons **de performance** (heures, hooks, durée, hashtags) viendront de la première analyse, 48 h après les premières publications : elles iront dans `STRATEGIE.md`, section « Apprentissages ».

## 6 ter. Analyse des comptes (à la demande)

Outils : Metricool `getAnalyticsDataByMetrics` (brandId 8499558, from/to en ISO 8601 avec l'offset réel de Casablanca : +00:00 le 2026-12-02, voir §6 quater point 9) ; Windsor `get_data` en complément (commentaires, messages).

| But | Instagram | TikTok |
|---|---|---|
| Croissance | IGEV01 abonnés, IGEV43 gagnés, IGEV44 perdus | TKEV07 abonnés, TKEV16 gagnés, TKEV17 perdus, TKEV09 vues du profil |
| Portée globale | IGEV05 vues, IGEV06 portée, IGEV23 vues des reels | TKEV02 vues, TKEV11 portée |
| Par reel | IGRE02 date, IGRE03 texte, IGRE23 vues, IGRE11 portée, IGRE24 temps moyen, IGRE27 rétention, IGRE28 taux de vue >3 s, IGRE30 taux de skip <3 s, IGRE21 partages, IGRE12 enregistrements, IGRE07 commentaires, IGRE10 likes | TKPO02 date, TKPO05 texte, TKPO07 vues, TKPO11 portée, TKPO15 temps moyen, TKPO13 vidéo vue en entier, TKPO10 partages, TKPO09 commentaires, TKPO16 % For You, TKPO21 % recherche |
| Audience | — | TKDC01/02 pays, TKDG01/02 genre |

Méthode du rapport (à publier en artifact si l'utilisateur le veut) :
1. Tableau par reel : vues, rétention / temps moyen, skip < 3 s, partages, enregistrements, abonnés gagnés sur la période.
2. Diagnostic : un skip élevé signale un hook ou une couverture faible ; une rétention faible, une durée trop longue ou un milieu mou ; beaucoup de vues sans abonnés, un CTA ou un profil faibles ; peu de partages, un sujet pas assez émouvant ou utile.
3. Décisions concrètes et chiffrées : heure, durée cible, type de sujet, hook, hashtags, fréquence. Les reporter dans `STRATEGIE.md` (section « Apprentissages ») et dans le journal.

## 6 quinquies. Reels « clip sur fond » (vidéos fournies par l'utilisateur)

Quand l'utilisateur envoie des **vidéos** (extraits de cheikhs, autorisation obtenue par lui) au lieu d'audios :
- Moteur : `engine/clip_reel.py` + une spec par reel dans `engine/clips/<id>.json` (source dans `inbox/vid/`). `python engine/clip_reel.py engine/clips/<id>.json --preview` puis sans `--preview` → `reels/<id>.mp4` + `covers/` (≈ 2 min pour 3 clips en parallèle).
- Mise en page validée par l'utilisateur (2026-12-03) : fond **`assets_bg/brain_bg.jpg`** (tête de profil en fils, cerveau coloré ; version HD 840x1500 retrouvée par Google Lens à partir de son image), **vidéo en carte carrée 560 px DANS la tête** (centre du crâne), titre-hook en haut (blanc + mot doré), `@zad_coran` entre titre et carte, **sous-titres EN DEHORS de la carte** (dessous, Naskh 52 px), pastille d'appel à l'action en dessous.
- Logos de chaîne (الحياة, CBC…) : effacés avec `delogo` (coordonnées source dans la spec) ; sous-titres déjà incrustés : coupés par le recadrage puis refaits.
- Pas de nom d'orateur dans la vidéo (règle « aucun crédit de voix »).

## 7. Journal

- **2026-12-01/02** — 7 reels faits : `reel1_burda` (2:20), `reel2_isra_p1` / `p2` (1:56 / 1:48), `reel3_omar_p1`…`p4` (2:05 / 1:58 / 2:21 / 2:23). Bios Instagram et TikTok écrites. 7 publications Metricool, Instagram Reel + TikTok, chaque jour à **18:00 Casablanca** du 2 au 8 décembre : créées en brouillon, puis **programmées** (draft=false) le 2026-12-02 sur demande explicite de l'utilisateur (« valide tout »). Puis, à la demande de l'utilisateur (« débute par 2 reels… valide »), **reprogrammées à 2 par jour** le 2026-12-02 : burda mer 2 déc. 10:00 (id 450227650) · omar p1 mer 2 déc. 18:00 (450227672) · isra p1 jeu 3 déc. 10:00 (450227696) · omar p2 jeu 3 déc. 18:00 (450227717) · isra p2 ven 4 déc. **13:00**, après la prière du vendredi (450227743) · omar p3 ven 4 déc. 18:00 (450227767) · omar p4 sam 5 déc. 18:00 (450227784). L'id change à chaque mise à jour, l'uuid reste. **Créneaux libres** à remplir avec les nouveaux audios : sam 5 déc. 10:00, puis 10:00 et 18:00 à partir du dim 6 déc. Photo de profil : téléversée par l'utilisateur le 2026-12-02 (« done »). Projet déplacé dans son propre dépôt `MansourBarny/zad_coran` (retiré de `MansourBarny/main`).
- **2026-12-02** — Page Facebook **zadcoran** reliée à Metricool par l'utilisateur ; sur sa demande (« fais la meilleure programmation et valide »), **Facebook Reel ajouté aux 7 posts**, mêmes textes et mêmes créneaux qu'Instagram et TikTok. Nouveaux id : burda 450704098 · omar p1 450704385 · isra p1 450704471 · omar p2 450704536 · isra p2 450704602 · omar p3 450704677 · omar p4 450704788.
- **2026-12-02 (09:56)** — Chaîne **YouTube** reliée par l'utilisateur ; sur sa demande (« fais une meilleure programmation pour YouTube »), **YouTube Short ajouté aux 6 posts restants** aux mêmes créneaux (titres propres à YouTube, catégorie Éducation). Burda non modifié (départ 4 min plus tard, trop risqué) : **Short Burda séparé, YouTube seul, mer 2 déc. 14:00** (id 450724132, 1er commentaire « اشترك في القناة »). Nouveaux id : omar p1 450715750 · isra p1 450715896 · omar p2 450716019 · isra p2 450716166 · omar p3 450716300 · omar p4 450716411 ; burda (IG/TT/FB) 450704098.
- **2026-12-02 (10:03)** — Sur demande de l'utilisateur, **tout crédit de voix supprimé** : règle §2 remplacée, modèle de légende de `STRATEGIE.md` corrigé, ligne retirée du Short YouTube Burda (14:00, nouvel id 450724132). Le reel Burda d'Instagram, TikTok et Facebook était déjà en cours de publication (10:00) avec la ligne : à retirer à la main par l'utilisateur sur Instagram et Facebook ; TikTok ne permet pas de modifier une légende publiée. Suite : Facebook (reel 1773249397111123) et TikTok (vidéo 7714646010110233876) publiés vers 10:05 puis réglés par l'utilisateur (« c bon pour tiktok et facebook ») ; Instagram sorti ensuite ; l'utilisateur a retiré la ligne sur les trois réseaux (« c bon pour les 3 »).

- **2026-12-03** — 3 reels « clip sur fond » (cheikh Chaarawi, vidéos fournies par l'utilisateur) : `reel4_nima` (0:18, « سرٌّ يجعل النعمة تطرق بابك »), `reel5_tawhid` (0:28, « كلمة واحدة تُدخلك الجنة »), `reel6_kibr` (0:40, « رسالة لكل من تغيّر »). Passages de sous-titres incertains : reel4 « مش ممكن تروح / وتعلّم يا ابني / حبّها عنده », reel5 6,5-8,9 s laissé sans sous-titre. Pas encore programmés dans Metricool.
- **2026-12-03** — Analyse détaillée des comptes (J+1) : `analyses/2026-12-03-analyse-comptes.md`. **Windsor Instagram déconnecté** (mot de passe changé : lien de reconnexion via `show_connected_accounts`) ; navigateur intégré **déconnecté** d'Instagram et de TikTok ; Omar P1 bien publié sur YouTube (`XdYFkn0BOEI`, vérifié dans Metricool) ; la légende TikTok du Burda contiendrait encore le crédit de voix (à vérifier dans l'app).
- **2026-12-03 (00:20)** — L'utilisateur veut donner **tous les accès** (Facebook compris). À faire de son côté : (1) Windsor : reconnecter Instagram (Instagram Login), relier `facebook_organic` (choisir la Page ZadCoran) et `youtube` (choisir le compte de marque de la chaîne) ; (2) Metricool : vérifier la connexion Instagram après le changement de mot de passe (statistiques Instagram vides le 3 déc.) ; (3) navigateur intégré : se connecter lui-même à Instagram, Facebook et TikTok (onglets ouverts). Metricool est de nouveau disponible dans la session.
- **2026-12-03 (≈ 01:00)** — Comptes bloqués par Instagram/Facebook après plusieurs connexions depuis des endroits nouveaux ; l'utilisateur a refait ses mots de passe. **Metricool Instagram et TikTok reconnectés par l'utilisateur** (vérifié : page Instagram de Metricool sur zad_coran, statistiques TikTok revenues, les 5 posts du 3 au 5 déc. ont toujours Instagram + TikTok + Facebook + YouTube en `PENDING`). Règle : plus de connexion aux réseaux dans le navigateur intégré ; passer par Metricool et Windsor (connexions officielles).
- **2026-12-03 (≈ 02:00)** — Sur demande de l'utilisateur (« reprogramme pour le max de vues et d'abonnés, choisis l'ordre, le nombre et l'heure pour chaque plateforme, améliore tout, tu as mes autorisations ») : les 5 reels programmés remplacés par des **versions `_v2` sans la seconde de silence**, avec la couverture d'origine en `videoThumbnailUrl` ; **calendrier par plateforme** (voir `STRATEGIE.md`, « Rythme par plateforme ») : 15 posts Metricool du jeu. 3 au dim. 6 déc., 8 publications par plateforme. IG+FB : jeu 10 Isra P1 · 18 Omar P2 ; ven 10 Isra P2 · 18 Omar P3 ; sam 10 Tawhid · 18 Omar P4 ; dim 10 Nima · 18 Kibr. TikTok : jeu 10 Isra P1 · 12 Nima · 18 Omar P2 ; ven 10 Isra P2 · 12 Tawhid · 18 Omar P3 ; sam 10 Kibr · 18 Omar P4. YouTube : jeu 10 Isra P1 · 12 Nima · 16 Omar P2 ; ven 10 Isra P2 · 12 Tawhid · 16 Omar P3 ; sam 10 Kibr · 16 Omar P4. uuid : Isra P1 2190382752151195035 · Omar P2 IG/FB/TT -4292356468867054162, YT 909019823066466272 · Nima TT/YT 7751848910878690600, IG/FB 2670084067446901517 · Isra P2 1569812425589148687 · Tawhid TT/YT 8033420039832880068, IG/FB -8029323586842243305 · Omar P3 IG/FB/TT 6906199746951268451, YT 8792915307620025375 · Kibr TT/YT 100997540124182229, IG/FB -2089771966888130662 · Omar P4 IG/FB/TT 8066964703255937735, YT 4682073285896851314. **Plus rien à publier sur TikTok et YouTube à partir du dim. 6 déc.** : nouveaux contenus nécessaires. Textes d'amélioration des profils prêts : `profils_ameliorations.md` (à coller par l'utilisateur).
- **2026-12-04 (10:30)** — Analyse 48 h (`analyses/2026-12-04-analyse-48h.md`) : le clip court Nima (18 s) bat tous les animés de 2 min sur TikTok (716 vues, 52 % à 3 s, 23 % vu en entier, +6 abonnés) ; les v2 sans silence ne retiennent pas mieux ; 15 abonnés TikTok. **Instagram déconnecté de Metricool** : Isra P2 (ven. 10:00) en erreur sur Instagram, les posts Instagram suivants échoueront tant que l'utilisateur ne reconnecte pas. YouTube refuse les couvertures personnalisées (chaîne non vérifiée).
- **2026-12-04 (11:05)** — Instagram toujours déconnecté de Metricool : l'utilisateur publie **à la main** sur Instagram. Envoyés : Isra P2 (`reels/reel2_isra_p2_v2.mp4`, raté à 10:00) et Omar P3 (`reels/reel3_omar_p3_v2.mp4`, 18:00), avec couverture, légende et 1er commentaire. Instagram **retiré** du post Metricool Omar P3 (nouvel id 453929291, Facebook + TikTok seulement) pour éviter un doublon si Instagram est reconnecté. Les posts Instagram du sam. et du dim. (Tawhid, Omar P4, Nima, Kibr) ont encore Instagram dans Metricool.

- **2026-12-05** — Nouvel audio (5:23, غزوة الخندق + معجزة طعام جابر) → `audio/audio7.mp3`, série de **5 épisodes de 45-80 s** (`engine/reel7.py`, plan dans `publication_lot3.md`). Moteur amélioré pour l'ouverture et l'animation (voir §6). **Part 1** rendue (`reels/reel7_khandaq_p1.mp4`, 0:49, ouverture « عشر تلاف مقاتل… هيغزو المدينة! ») et envoyée pour validation ; Parts 2-5 après validation.
- **2026-12-05 (19:00)** — Part 1 validée par l'utilisateur (« valide, sauf qu'on va augmenter le rythme de publication par jour »). Parts 2-5 rendues (`reels/reel7_khandaq_p2…p5.mp4`, 1:04 / 1:19 / 1:19 / 0:59, couvertures dans `covers/`), légendes dans `publication_lot3.md`. **Rythme porté à 3 par jour.** 10 posts Metricool programmés (`draft:false`) : TikTok + Facebook Reel avec couverture, et YouTube Short dans un post séparé (pas de couverture : chaîne non vérifiée). dim. 6 déc. 12:00 P1 (TT/FB uuid 6409231756304336089, YT -1470851607539660368) · 15:00 P2 (1986842316426264689, YT 3357588601936495596) · 20:00 P3 (-4787894383981214537, YT 6527908554054126656) ; lun. 7 déc. 10:00 P4 (3300940643616573751, YT -4567887122593003544) · 18:00 P5 (5132540473820859800, YT 5979891574564342544). Instagram : publication à la main aux mêmes heures. **Après lun. 7 déc. 18:00, plus rien de programmé sur TikTok, YouTube et Facebook** : à 3 par jour, il faut environ un audio de 5 min tous les deux jours.
- **2026-12-05 (19:05)** — Sur demande de l'utilisateur (« laisse YouTube, TikTok et Facebook ; change le programme Insta manuel ; je ne veux pas laisser les reels de Chaarawi ») : **programme Instagram manuel refait**, `instagram_manuel.md` (vidéo, couverture, légende et 1er commentaire pour chaque créneau) : dim. 12:00 Khandaq P1 · 15:00 P2 · 20:00 P3 ; lun. 10:00 P4 · 14:00 Nima · 18:00 P5 ; mar. 10:00 Kibr ; mar. 18:00 libre. **Instagram retiré** des posts Metricool Nima (nouvel id 455695779) et Kibr (455695817), qui restent sur Facebook seul, dim. 10:00 et 18:00, sans autre changement.

## 8. Prochaines étapes

- **Réserve vide après le lun. 7 déc. 18:00** (rythme de 3 par jour) : nouveaux audios à transformer dès réception ; un créneau libre le lundi à 14:00.

- Appliquer le plan de `analyses/2026-12-03-analyse-comptes.md` §7 (ouverture choc, 45-75 s, mots-clés, appel à l'action dans la vidéo) aux prochains reels ; prochaine analyse le 9 déc.

- Vérifier dans Metricool (`getScheduledPosts`) que les 7 posts sont validés et publiés ; après 48 h, lire les statistiques et ajuster (heure, hooks, hashtags) — voir `STRATEGIE.md`.
- Répondre aux commentaires (Windsor `reply_to_comment`, avec l'accord de l'utilisateur sur le ton et les modèles de réponse).
- Nouveaux audios : l'utilisateur les envoie dans le chat ou les dépose dans `inbox/` → pipeline §6.
