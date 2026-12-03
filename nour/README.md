# nour — reels Coran pour @nourun.alaa.nour (نورٌ على نور)

## But

Comptes Instagram, TikTok, Facebook et YouTube créés par l'utilisateur le 2026-12-03, consacrés à la
**récitation du Coran** : une ayah (ou une courte sourate) par reel, texte du mushaf qui s'illumine mot
par mot au rythme du récitateur, traduction anglaise dessous. Même objectif que @zad_coran : un maximum
d'abonnés et de vues.

Le sujet vit dans le dépôt `zad_coran` parce que ce dépôt est **public** : Metricool publie à partir d'une
URL `raw.githubusercontent.com`, ce qu'un dépôt privé ne permet pas.

État au 2026-12-03 : 3 reels rendus, profil rédigé, **en attente de validation par l'utilisateur**. La
stratégie de publication vient après la validation (demande de l'utilisateur).

## Pour reprendre le fil

1. Lire ce fichier, puis `profil.md` (textes de profil et photo).
2. Un nouveau reel = une spec dans `specs/` (copier une des trois), puis la commande de la section
   « Fabriquer un reel ».
3. Règles de `../CLAUDE.md` §2 qui s'appliquent aussi ici : un reel d'abord, validation, puis le reste ;
   brouillons Metricool avant toute publication ; légende figée avant programmation.

## Ce qui marche dans ce genre (recherche du 2026-12-03)

Recherches web (pages « discover » de TikTok, blogs). **Limite** : TikTok et Instagram ne sont pas
lisibles depuis le conteneur (domaines bloqués), donc aucun compteur de vues n'a pu être vérifié vidéo
par vidéo ; les choix reposent sur ce qui revient le plus souvent dans les résultats et sur les codes
connus du genre.

- **Récitateurs qui reviennent le plus** : Yasser Al-Dosari (sa sourate Al-Mu'minun est le clip le plus
  repris ; voix « en forte hausse chez les jeunes »), Maher Al-Muaiqly, Abdullah Al-Matrood, Muhammad
  Ayyub, Sudais, Shuraim, Luhaidan ; Abdul Basit pour Ad-Duha, repris sur plusieurs pages ; Islam Sobhi,
  devenu célèbre par les réseaux.
- **Formats** : extraits courts et émouvants, réflexion avec sous-titres ou traduction, classements
  « meilleurs récitateurs », vidéos de réaction.
- **Codes visuels du genre** : fond sombre ou nature (ciel, pluie, mer), texte du mushaf en blanc,
  traduction dessous, nom du récitateur, **jamais de musique**.

## Les trois premiers reels

Critères de choix des ayat : (1) un thème qui fait partager (sens de la vie, espoir après la faute,
réconfort) ; (2) un passage qui forme un sens complet, coupé sur une limite naturelle ; (3) 30 à 60 s,
la durée où le taux de visionnage complet reste haut ; (4) un récitateur très connu ; (5) un horodatage
mot par mot disponible chez quran.com, sans lequel le surlignage n'est pas possible.

| Fichier | Récitateur | Passage | Durée | Thème, hook | Fond |
|---|---|---|---|---|---|
| `reels/nour1_muminun.mp4` | Yasser Al-Dosari | Al-Mu'minun 23:115-118 | 0:55 | sens de la vie — « هل ظننتَ أنك خُلقتَ عبثًا؟ » | voie lactée |
| `reels/nour2_zumar.mp4` | Mishary Alafasy | Az-Zumar 39:53 | 0:31 | espoir après la faute — « مهما كثُرت ذنوبك… اسمع هذه الآية » | pluie sur une vitre (la pluie = رحمة) |
| `reels/nour3_duha.mp4` | Abdul Basit Abdul Samad | Ad-Duha, sourate entière | 1:02 | réconfort — « إلى كلّ من ظنّ أن الله تركه… » | lever de soleil sur la mer (والضحى) |

Pourquoi ces trois-là : Al-Mu'minun par Yasser Al-Dosari et Ad-Duha par Abdul Basit sont les deux
associations récitateur-sourate que la recherche fait remonter ; Az-Zumar 53 est un choix éditorial (la
recherche n'en dit rien) : c'est l'ayah de l'espoir par excellence, et un format court (31 s) qui se
regarde en entier et en boucle. Trois thèmes différents, trois voix différentes : la première analyse
dira lequel accroche le mieux.

## Charte (identique sur les trois reels)

- 1080 × 1920, 30 i/s, H.264 + AAC ; la voix part à l'image 0 (silence de tête coupé automatiquement).
- En haut : hook arabe (Noto Naskh gras, mot-clé doré) + traduction anglaise du hook, filet doré,
  pastille de la sourate.
- Au centre : texte **QPC Hafs** du Complexe du Roi Fahd en police **KFGQPC Uthmanic Hafs** (celle de
  quran.com, rendu identique au mushaf de Médine) ; mot en cours de récitation en doré lumineux, mots déjà
  lus en blanc, mots à venir en blanc estompé ; 2 à 3 lignes par page, un verset court reste sur sa ligne,
  un long verset se coupe à un signe de pause (waqf).
- Dessous : traduction **Saheeh International** du ou des versets affichés.
- En bas : « بصوت القارئ … · nom latin », puis `@nourun.alaa.nour`. Tout reste au-dessus de la zone
  masquée par l'interface d'Instagram et de TikTok (y < 1520).
- Fond vidéo Mixkit recadré en vertical, assombri, vignette, zoom lent, poussières dorées qui montent.
- Fin (2,4 s) : « شارِكها… لعلّها تكون لك صدقةً جارية » + « تابِعنا لآيةٍ كلَّ يوم », en arabe et en anglais.

## Fabriquer un reel

```
python3 nour/engine/nour.py nour/specs/<id>.json --frames 0,10,20   # images de contrôle -> nour/work/<id>/
python3 nour/engine/nour.py nour/specs/<id>.json                    # -> nour/reels/<id>.mp4 + nour/covers/<id>_cover.jpg
```

Dépendances : python3 avec numpy, pillow, opencv-python-headless ; node avec playwright (Chromium) ;
ffmpeg. Hôtes réseau nécessaires (ajoutés le 2026-12-03 à l'environnement cloud « Par défaut ») :
`api.quran.com`, `api.qurancdn.com`, `download.quranicaudio.com`, `assets.mixkit.co`.

Spec (`specs/*.json`) :

| Champ | Rôle |
|---|---|
| `reciter_id` | récitateur chez quran.com (liste ci-dessous) |
| `chapter`, `from`, `to` | sourate et versets |
| `pages` | facultatif : regroupement des versets en pages, ex. `[[1,3],[4,5]]` |
| `breaks` | facultatif : coupure de page forcée après un mot, ex. `["53:11"]` |
| `qsize` | taille du texte coranique (96 par défaut) |
| `hook` | `ar` (morceaux `[texte, "w" ou "g"]`, g = doré) et `en` |
| `surah_label`, `reciter_ar`, `reciter_en` | textes de l'interface |
| `bg` | fond Mixkit : `id`, `res`, `cx` (centre du recadrage, 0-1), `mode` (`linear`, `pingpong`, `interp` = ralenti interpolé), `dim`, `eq`, `blur`, `zoom1` |

Récitateurs avec horodatage mot par mot (`reciter_id`) : 97 Yasser Al-Dosari · 7 Mishary Alafasy ·
2 Abdul Basit (murattal) · 1 Abdul Basit (mujawwad) · 3 Sudais · 4 Abu Bakr Al-Shatri · 5 Hani Ar-Rifai ·
6 Al-Husary · 9 Al-Minshawi · 10 Shuraim · 161 Khalifa Al-Tunaiji. **Pas d'horodatage** pour Maher
Al-Muaiqly, Islam Sobhi, Nasser Al-Qatami : il faudrait un alignement automatique (à construire si
l'utilisateur les veut).

## Pièges rencontrés (ne pas les refaire)

- **Texte et police vont ensemble** : `text_qpc_hafs` + police KFGQPC. Le texte `text_uthmani` avec Amiri
  Quran décale les harakat et affiche un petit mîm sous عَبَثًا (un faux iqlab).
- **Chromium doit ouvrir la page en `file://`** : avec `setContent`, il refuse les polices locales et prend
  une police de secours sans le alif wasla ni le sukun coranique (lettres manquantes). `layers.js` s'arrête
  désormais si une police échoue.
- **Couper l'audio avec `-ss/-t` avant `-i`** : placés après, le fondu de sortie se calcule sur la frise
  du fichier source et l'extrait devient muet.
- **Horodatage quran.com** : un segment isolé qui revient en arrière (Alafasy, 39:53, étiqueté « mot 6 »
  après le mot 11) est la fin tenue du mot précédent : il lui est rattaché. Contrôle fait le 2026-12-03 sur
  l'enveloppe sonore : les frontières de mots tombent sur les silences (Abdul Basit) et les madd longs
  (Yasser, « لَآ » tenu 4 s).
- Les largeurs de mots se mesurent dans Chromium (PIL les surestime avec cette police).
- **Débit vidéo plafonné à 7 Mb/s** : un ciel étoilé à CRF 18 donnait 102 Mo pour 55 s, au-delà de la
  limite de 100 Mo par fichier de GitHub (et donc de l'URL raw pour Metricool).
- **Volume normalisé à -14 LUFS** : les enregistrements vont de -11 (Yasser) à -17 LUFS (Abdul Basit) ;
  sans normalisation, un reel sur trois paraît bien plus faible que les autres.

## Droits

- Texte coranique et police : diffusés gratuitement par le Complexe du Roi Fahd (police utilisée telle
  quelle). Traduction Saheeh International : la plus citée sur les réseaux, citée verset par verset.
- Récitations : fichiers publics de quranicaudio.com (quran.com). La réutilisation est courante sur les
  réseaux, mais **YouTube peut poser une réclamation Content ID** sur certaines récitations (Alafasy a une
  chaîne officielle) : surveiller l'onglet « Droits d'auteur » de YouTube Studio après les premières
  publications.
- Fonds : licence Mixkit (gratuite, usage commercial permis, sans attribution).

## Journal

- **2026-12-03** — Comptes créés par l'utilisateur, @ = `nourun.alaa.nour`, traduction choisie :
  arabe + anglais. Moteur écrit (`engine/nour.py`, `engine/layers.js`), 3 reels rendus, deux photos de
  profil, textes de profil (`profil.md`). En attente de validation.

## Prochaines étapes

1. Utilisateur : regarder les 3 reels et valider (ou demander des retouches : hook, fond, taille du texte).
2. Utilisateur : choisir la photo de profil, coller les textes de `profil.md`, relier les comptes à
   Metricool (une nouvelle marque, distincte de zad_coran).
3. Claude : stratégie de publication (heures, rythme, légendes, hashtags) une fois les reels validés.
