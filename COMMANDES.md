# Commandes de la veille

Aide-mémoire. Pour PowerShell ou un terminal, place-toi d'abord dans le dossier du projet (`cd D:\Claude_Veille`).

# A. La veille (`D:\Claude_Veille`)

## 1. Dans Claude Code (à taper dans la conversation)

| Commande | Ce qu'elle fait |
|---|---|
| `/research-watch collect` | Phase 1 : trie tous les digests RSS en attente, lance les recherches (1 lot de 24 requêtes au premier cycle), enregistre signaux, articles et pistes |
| `/research-watch ideas` | Construit ou met à jour le graphe Graphify et écrit la carte d'idées `notes/05_IDEA_MAP.md` avec de nouvelles pistes |
| `/research-watch synthesize` | Phase 2 : approfondit 3 à 5 pistes, cherche les articles qui les citent, crée les `.bib` et écrit la synthèse (effort élevé conseillé) |
| `/research-watch status` | Dit où en est la veille, sans rien lancer |
| `/graphify . --mode deep` | Construit le graphe complet à la main (normalement `ideas` s'en charge) |
| `/graphify . --update --mode deep` | Réanalyse seulement les fichiers nouveaux ou modifiés |
| `/compact` | Résume la conversation quand elle devient longue |
| `/clear` | Repart à zéro ; la veille reprend depuis les fichiers |

## 1 bis. Réutiliser la matière collectée (skill `watch-library`)

| Commande | Ce qu'elle fait |
|---|---|
| `/watch-library ask "<question>"` | Répond à partir du corpus (graphe si disponible), chaque affirmation citée avec son ID (ART, SIG) et ce qui a été lu |
| `/watch-library refresh` | Liste ce qui a vieilli ou reste à vérifier, et cherche si les prépublications sont publiées ; écrit `library/REFRESH_<date>.md` et ne modifie rien sans accord |
| `/watch-library export LEAD-nnn` | Prépare le dossier d'écriture d'une piste (`sources/leads/LEAD-nnn_pack.md`) et son `.bib` vérifié |
| `/watch-library review "<thème>"` | Ébauche une section de revue de littérature dans `library/REVIEW_<thème>.md` |

Guide de réutilisation : `notes/06_REUSE_GUIDE.md`.

Ordre normal d'un cycle : **collect → ideas → synthesize**, une nouvelle session par phase.

## 2. Flux RSS seuls (sans lancer la veille, 0 token)

Le script `D:\Claude_Veille\tools\fetch_feeds.py` ne fait appel à aucune IA : il télécharge les flux et écrit un digest des nouveautés dans `sources/feeds/`.

**Lancement automatique : tous les jours à 21h** (tâche Windows `Claude_Veille_RSS`, qui exécute `tools\run_feeds.bat`). Si le PC est éteint à 21h, elle se lance au prochain démarrage.

**Vérifier qu'il a tourné :**

| Où regarder | Ce qu'on y voit |
|---|---|
| `tools/feeds_runs.log` | Une ligne par lancement : date, `OK` / `OK, n feed(s) in error` / `FAILED`, nombre de nouveautés, digest créé |
| `tools/feeds_last_run.txt` | Le détail complet du dernier lancement (flux par flux, message d'erreur éventuel) |
| Planificateur de tâches Windows → `Claude_Veille_RSS` | Dernière exécution, résultat (`0` = succès), prochaine exécution |

- Aucune ligne pour un jour donné : la tâche ne s'est pas lancée.
- `FAILED` : le script a planté (le message est dans la ligne et dans `feeds_last_run.txt`).
- `n feed(s) in error` : le digest a été créé, mais certains flux n'ont pas répondu ; leurs noms sont dans la ligne.

Vérifier la tâche en PowerShell : `Get-ScheduledTaskInfo -TaskName Claude_Veille_RSS`. La lancer tout de suite : `Start-ScheduledTask -TaskName Claude_Veille_RSS`. La supprimer : `Unregister-ScheduledTask -TaskName Claude_Veille_RSS`.

**Lancement manuel**, quand tu veux, même plusieurs fois par jour :

| Commande | Effet |
|---|---|
| `python tools/fetch_feeds.py` | Nouveautés des 30 derniers jours |
| `python tools/fetch_feeds.py --days 7` | Nouveautés des 7 derniers jours |
| `python tools/fetch_feeds.py --max-per-feed 10` | Au plus 10 éléments par flux |
| `python tools/fetch_feeds.py --dry-run` | Test : affiche le résultat sans rien enregistrer ni marquer comme vu |

Fonctionnement :
- Chaque élément n'apparaît qu'une seule fois (mémoire dans `tools/.feeds_state.json`).
- Plusieurs lancements le même jour donnent `AAAA-MM-JJ.md`, `AAAA-MM-JJ-2.md`, etc. Rien n'est écrasé.
- S'il n'y a rien de nouveau, aucun fichier n'est créé.
- Les digests restent en attente dans `sources/feeds/`. Au prochain `/research-watch collect`, Claude les trie tous, du plus ancien au plus récent, puis les range dans `sources/feeds/screened/`.
- Pour ajouter ou retirer un flux, modifie `tools/feeds.txt` (format : `volet | nom | url | mots-clés`). Les mots-clés sont cherchés en début de mot (« work » trouve « workers ») ; ceux de 3 lettres ou moins doivent être des mots entiers (« ai » ne trouve pas « said »).

**Sources ajoutées le 13 novembre (idées reprises d'Horizon)** :
- **Google News**, 4 recherches sur 7 jours : agents IA au travail, gouvernance de l'IA, adoption de la GenAI, managers et emplois. Pour changer un thème, modifie la partie `q=` de l'adresse.
- **GitHub releases** : les versions de la spécification Model Context Protocol (rythme de la technologie).
- **Hacker News** (best et front page) et **Reddit** (r/MachineLearning, r/artificial), filtrés sur l'IA : ce dont les praticiens débattent. Reddit refuse parfois une requête (erreur 429) ; le flux est alors noté en erreur dans le journal et repris le lendemain.

**Tri par la veille** : pendant `/research-watch collect`, Claude fusionne les doublons (un même événement vu dans plusieurs sources = une seule entrée, rattachée à la source primaire), note chaque élément de 0 à 10 avec la grille de son volet (technologie, organisations, science), retient ceux à 7 ou plus, et garde au plus environ 10 candidats par volet pour qu'un sujet très médiatisé n'écrase pas les autres. Les posts Hacker News et Reddit ne servent jamais de preuve : ils mènent à la source primaire.

## 3. Interroger le graphe (0 token, une fois le graphe construit)

| Commande | Effet |
|---|---|
| `graphify query "algorithmic management and middle managers"` | Répond à une question à partir du graphe |
| `graphify explain "nested agency"` | Explique un concept et ses 20 liens principaux |
| `graphify explain "nested agency" --all` | Explique un concept avec tous ses liens |
| `graphify path "delegation" "managerial authority"` | Chemin entre deux concepts |
| `graphify export obsidian --graph graphify-out/graph.json --dir graph` | Exporte en notes Obsidian (`graph/`) |
| `graphify export html --graph graphify-out/graph.json` | Crée la page interactive `graphify-out/graph.html` |
| `python tools/viz/make_graph3d.py` | Crée (ou met à jour) la carte `graphify-out/graph3d.html` (modèle `tools/viz/ideamap.html`) : trois étapes (explorer les sujets, repérer un trou, vérifier une piste), vue sujets ou vue nœuds, 2D ou 3D, panneau de détail à droite, recherche, réglages. Lit `graph.json`, les trous déjà traités (`notes/05_IDEA_MAP.md` §10) et les pistes (`notes/01_LEADS_MATRIX.md` §B). Écrit aussi `graph2d.html` (copie de `graph.html`, qui reste inchangé). Bibliothèques en local dans `tools/viz/lib/` : aucune connexion Internet nécessaire. À relancer après chaque `/research-watch ideas`. Mode d'emploi : `GUIDE_GRAPHE.md`. |
| `python tools/skills_tracker.py` | Relevé hebdomadaire de l'usage des skills d'agents par domaine (GitHub, presse, publications) → `sources/trends/SKILLS_TRACKER.md` ; `--force` pour le refaire tout de suite (environ 3 minutes) |
| `python tools/versions.py list` | Liste les versions sauvegardées du dossier (numéro, date, description), la plus récente en haut |
| `python tools/versions.py save "description"` | Sauvegarde une version maintenant (rien n'est créé si rien n'a changé) |
| `python tools/versions.py show 12` | Montre les fichiers modifiés dans la version 12 |
| `python tools/versions.py export 12` | Copie la version 12 dans `versions_export/12-<date>.zip` pour la consulter, sans rien changer au dossier |
| `python tools/versions.py restore 12` | Remet **tout le dossier** comme dans la version 12 (l'état actuel est sauvegardé avant : on peut annuler) |
| `python tools/versions.py restore 12 notes/03_SYNTHESIS_AND_LEADS.md` | Ne remet qu'un fichier (ou un dossier) comme dans la version 12 |
| `python tools/viz/gaps.py` | Affiche l'influence de chaque communauté, les trous structurels de la carte et, pour chaque trou, la communauté pont et les fiches passerelles (sans rien modifier ; lu par Claude pendant `/research-watch ideas`) |

`explain` et `path` attendent des noms de concepts proches de ceux du graphe (voir `graphify-out/GRAPH_REPORT.md` ou survoler les nœuds dans `graph.html`).

**À éviter**, car ces commandes envoient tes notes à un autre modèle que Claude :
- `graphify label` ;
- `graphify cluster-only` sans `--no-label` ;
- toute option `--backend` ou `--model`.

`graphify update` ne sert pas non plus ici : il ne traite que du code, pas des notes.

# B. Explorer la simulation (`D:\Claude_Veille_simulation`)

## 1. Voir les résultats

- **Le graphe interactif** : double-cliquer sur `D:\Claude_Veille_simulation\graphify-out\graph.html`.
- **Dans Obsidian** (*Ouvrir un dossier comme coffre* → `D:\Claude_Veille_simulation`) :

| Fichier | Contenu |
|---|---|
| `graph/graph.canvas` | Graphe des concepts |
| `Ctrl+G` | Vue graphe des notes |
| `notes/05_IDEA_MAP.md` | Carte d'idées et la piste LEAD-004 (« nested agency ») |
| `notes/01_LEADS_MATRIX.md` | Les 4 pistes |
| `notes/01_PUBLICATIONS_MATRIX.md` | Les 7 articles |
| `notes/02_SEARCH_LOG.md` | Requêtes et tendances |
| `notes/04_WATCH_STATE.md` | État de la veille |
| `sources/web/SIG-001..003.md` | Signaux technologiques |
| `sources/feeds/2026-11-01.md` | Les 141 éléments RSS |
| `graphify-out/GRAPH_REPORT.md` | Rapport du graphe : communautés, connexions surprenantes, questions suggérées |

- **Research Rabbit ou Litmaps** : importer `sources/leads/LEAD-001.bib`.

## 2. Interroger le graphe de la simulation

Se placer d'abord dans le dossier : `cd D:\Claude_Veille_simulation`. Ensuite, par exemple :

- `graphify query "how does AI change managers' decision rights"`
- `graphify explain "algorithmic management"`
- `graphify explain "algorithmic management" --all`
- `graphify path "delegation" "agency theory"`

## 3. Avec Claude Code

Ouvrir une session dans `D:\Claude_Veille_simulation`, puis :
- `/research-watch status` pour le bilan ;
- ou une question en langage courant, par exemple : « Explique-moi la piste LEAD-004 et les articles qui la soutiennent ».
