# zad_coran — reels « زادك للآخرة »

> **ARCHIVÉ le 2026-12-11** — tag `archive-zad-coran-2026-12-11`. Les comptes @zad_coran passent à la librairie en ligne **مِداد السَّلَف (Midad as-Salaf)**, nouveau projet dans `Documents\Midad_as-Salaf`.

Reels islamiques animés pour Instagram et TikTok ([@zad_coran](https://www.instagram.com/zad_coran/)) : fond crème, titres bordeaux, sous-titres arabes mot par mot, illustrations flat sans visages. Le Prophète ﷺ et les autres prophètes n'apparaissent que sous forme de lumière (نور).

- **[CLAUDE.md](CLAUDE.md)** — la mémoire du projet : règles, accès, outils, marche à suivre pour un nouvel audio, journal.
- **[STRATEGIE.md](STRATEGIE.md)** — stratégie de publication et de croissance.
- **[publication.md](publication.md)** — légendes, hashtags et planning du premier lot.

| Dossier | Contenu |
|---|---|
| `reels/` | vidéos finales 1080×1920 |
| `covers/` | couvertures (1re image de chaque reel) |
| `profile/` | photos de profil (`avatar_warm.png` recommandée) |
| `memory/` | notes de mémoire de Claude |
| `engine/` | moteur de fabrication des reels |
| `fonts/` | polices arabes (licence OFL) |

## Reels

| Fichier | Histoire | Durée |
|---|---|---|
| `reel1_burda.mp4` | البُردة — كان لا يردّ سائلاً | 2:20 |
| `reel2_isra_p1.mp4` | لماذا ربط النبي ﷺ البُراق؟ — Part 1 | 1:56 |
| `reel2_isra_p2.mp4` | رسالة من إبراهيم إلى أمّتك — Part 2 | 1:48 |
| `reel3_omar_p1.mp4` … `p4` | كيف أسلم عمر بن الخطاب؟ — Part 1 à 4 | 2:05 / 1:58 / 2:21 / 2:23 |

## Fabriquer un reel (résumé, détail dans CLAUDE.md)

```
powershell -File engine\transcribe_cpp.ps1 4      # audio\audio4.mp3 -> audio\audio4.words.json
cd engine; python reel4.py; cd ..                  # définition du reel (texte corrigé + scènes)
python engine\prep.py work\<id>.json               # calques et textes (Chrome)
python engine\render.py <id>                       # animation + encodage -> out\<id>.mp4
```

Les audios sources ne sont pas inclus dans le dépôt.
