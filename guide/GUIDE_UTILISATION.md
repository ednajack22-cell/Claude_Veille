# Guide d'utilisation
Claude_Veille
Veille scientifique et technologique : systèmes d'information × management × IA

## 1. Ce qu'on cherche et l'objectif

**L'objectif** : trouver des **idées d'articles scientifiques nouvelles et publiables**, visant les revues Q1 en systèmes d'information et en management. Une bonne piste naît souvent d'un **lien que personne n'a encore fait** entre trois choses : une nouveauté technologique, un changement dans les organisations et une théorie.

La veille se lit sur deux axes, que le protocole (`notes/00_WATCH_PLAN.md`) distingue.

**Les trois volets : le type d'information collectée**

| Volet | On y cherche |
|---|---|
| **Technologie** | Les nouvelles capacités de l'IA : outils, versions, évaluations, limites, robotique, skills d'agents |
| **Organisations** | Les usages réels : adoption, travail, compétences, décisions, gouvernance, stratégie |
| **Science** | Les articles publiés : études empiriques, théories, résultats contradictoires |

**Les trois disciplines : les communautés de recherche couvertes par le volet Science**

| Discipline | Exemples |
|---|---|
| **Systèmes d'information** | MISQ, ISR, JMIS, EJIS… |
| **Management** (toutes les sciences de gestion) | Organisation, stratégie, RH, entrepreneuriat, finance, comptabilité, marketing, opérations |
| **IA** | Informatique, interaction humain–machine |

Le titre « SI × management × IA » nomme les **disciplines**. Dire « technologie, management et IA » est une autre lecture du même périmètre :

- la technologie est un **volet** : ce qui se passe côté outils ;
- le management est à la fois une **discipline** et, côté pratique, le volet **organisations** ;
- l'IA est le **sujet commun** à tout le reste.

Concrètement, on suit les nouveautés technologiques de l'IA, ce que les organisations en font vraiment, et ce qu'en disent les chercheurs en SI et en management.

**Ce que fait la veille, en quatre verbes**

1. **Repérer** les nouveautés technologiques et les changements dans les organisations.
2. **Vérifier** ce que la littérature en dit déjà.
3. **Trouver les trous** entre les deux, avec la carte d'idées.
4. **Proposer des questions précises et faisables** par un chercheur seul : les pistes LEAD, classées dans la synthèse.

La veille explore large : elle n'est limitée ni au Maroc, ni à l'enseignement supérieur, ni à la thèse, ni aux seuls agents IA. Le chemin complet, de la veille à l'article publié, est décrit en section 15.

## 2. Comment le système fonctionne, du début à la fin

**En une phrase** : chaque soir, un script récupère les nouveautés ; quand vous le décidez, Claude les trie, cherche ce que la littérature en dit, dessine la carte des liens entre sujets, puis classe et approfondit les meilleures pistes ; vous choisissez une piste, et Claude vous aide à passer à l'article.

**L'explication animée** : ouvrez `guide/systeme_anime.html` (double-clic, sans connexion Internet). Sept parcours au choix (vue d'ensemble, chaque soir, collect, ideas, synthesize, de la piste à l'article, reprise après une pause). Lecture et pause (Espace), étape précédente et suivante (flèches), vitesse, enchaînement automatique, « tout afficher » ; un clic sur une boîte dit ce qu'elle est, où elle se trouve et comment l'utiliser.

![l'explication animée. 1 le choix du parcours, 2 recommencer, précédent, lecture, suivant, 3 la vitesse, 4 le schéma : les points colorés circulent entre les boîtes de l'étape, 5 l'explication de l'étape et l'état de la veille, 6 la barre des étapes (un clic pour y aller).](captures/c13_animation.png)

### 2.1 Les acteurs

| Acteur | Ce qu'il fait | Coût |
|---|---|---|
| **Vous** | Lancez les commandes, lisez la synthèse, choisissez la piste, lisez les textes intégraux, signez l'article | — |
| **La tâche Windows de 21h** | Lance `tools/run_feeds.bat` → `fetch_feeds.py` : 85 flux lus, nouveautés écrites dans un digest | 0 token |
| **Les scripts Python** (`tools/`) | Flux, suivi des skills (chaque semaine), carte 3D et trous, versions après chaque réponse | 0 token |
| **Claude Code** (la session) | Applique le protocole avec les skills `/research-watch` et `/watch-library` ; seul à écrire dans les notes | Tokens |
| **Les sous-agents de Claude** | Lisent les pages, PDF et longues listes de résultats, et renvoient un résumé court ; n'écrivent rien | Tokens |
| **Les sources externes** | OpenAlex (tendances, citations), Crossref et DataCite (DOI), Consensus (forfait Pro), web et arXiv | — |
| **Les fichiers** | La mémoire de la veille : chaque session repart d'eux, jamais de la conversation | — |

### 2.2 Le parcours complet

<div class="flow"><span>Flux RSS<br>21h, 0 token</span><b>→</b><span><b>collect</b><br>3 lots au plus</span><b>→</b><span><b>ideas</b><br>carte et trous</span><b>→</b><span><b>synthesize</b><br>pistes classées</span><b>→</b><span><b>Vous</b><br>choisissez</span><b>→</b><span><b>watch-library</b><br>vers l'article</span></div>

| Étape | Qui la lance | Ce qu'elle lit | Ce qu'elle écrit |
|---|---|---|---|
| Flux du soir | Tâche Windows | `tools/feeds.txt` | `sources/feeds/AAAA-MM-JJ.md`, `tools/feeds_runs.log` |
| Suivi des skills | Script, chaque semaine | GitHub, Google News, OpenAlex | `sources/trends/SKILLS_TRACKER.md` |
| `/research-watch collect` | Vous | État, digests en attente, suivi des skills, sources externes | Fiches `SIG` et `ART`, matrice des pistes, journal `QRY`, état ; digests rangés dans `screened/` |
| `/research-watch ideas` | Vous | Fiches SIG, ART, matrice | Graphe `graphify-out/`, carte `graph3d.html`, `notes/05_IDEA_MAP.md`, nouvelles pistes |
| `/research-watch synthesize` | Vous (nouvelle session) | Pistes, carte d'idées, voisinage de citations, contre-preuves | `notes/03_SYNTHESIS_AND_LEADS.md`, `sources/leads/LEAD-nnn.bib`, nouvelles fiches ART |
| Choix d'une piste | **Vous** | Synthèse sections 3 et 4, carte 3D | — |
| `/watch-library export` puis `review` | Vous | Fiches de la piste, BibTeX, journal | Dossier d'écriture, brouillon de revue de littérature |
| Versions | Automatique, après chaque réponse | Tout le dossier | `.versions/` |

### 2.3 Où en est la veille (4 décembre 2026)

- **Cycle 2 terminé** : trois lots de collecte, la mise à jour de la carte d'idées et la synthèse.
- **Le corpus** : 87 signaux, 403 articles, 186 requêtes, 21 pistes dont 15 actives ; la carte compte 1 568 nœuds et 119 sujets.
- **Pistes approfondies au cycle 2** : LEAD-020 (les skills d'agents, savoir codifié), LEAD-016 (les traces que les agents produisent sur eux-mêmes), LEAD-018 (l'IA comme justification des suppressions d'emplois : régulateurs et investisseurs), LEAD-017 (le contrôle entre organisations).
- **La prochaine étape est la vôtre** : choisir une piste (synthèse, sections 3 et 4), puis `/watch-library export LEAD-nnn`. Sinon, lancer le cycle 3 avec `/research-watch collect`.

### 2.4 L'écran de l'application

Claude_Veille repère les nouveautés technologiques, organisationnelles et scientifiques sur **les systèmes d'information, le management et l'IA**, mesure les tendances, puis transforme les liens entre ces trois mondes en **idées d'articles** publiables. Tout se passe dans le dossier `D:\Claude_Veille`, sur votre ordinateur.

**Ouvrir l'application** : lancez **Claude Code** (application de bureau, onglet Code) sur le dossier `D:\Claude_Veille`. Les commandes `/…` se tapent dans la conversation ; les commandes `python …` et `graphify …` dans un terminal ouvert dans le même dossier (elles ne consomment aucun token).

L'application a cinq parties :

| Partie | Où | À quoi elle sert |
|---|---|---|
| Claude Code | Application de bureau, dossier `D:\Claude_Veille` | Lancer la veille (`/research-watch`) et réutiliser la matière (`/watch-library`) |
| Flux RSS | Tâche Windows de 21h, `tools/fetch_feeds.py` | Récupérer chaque soir les nouveautés de 85 flux, sans IA, 0 token |
| Les notes | Dossier `notes/` (fichiers Markdown) | Les résultats : signaux, articles, pistes, journal, synthèse |
| Carte d'idées | `graphify-out\graph3d.html` (double-clic) | Voir les sujets, les trous et les pistes ; trouver un lien nouveau |
| Obsidian | Coffre `D:\Claude_Veille` | Lire les notes et suivre les liens `[[ART-nnn]]`, `[[LEAD-nnn]]` |

**Astuce** : le fichier à lire en premier est `notes/03_SYNTHESIS_AND_LEADS.md` : ce sont les idées d'articles retenues, classées. Il est tenu à jour automatiquement.

![1 les trois étapes, 2 vue sujets / vue nœuds, 3 2D / 3D, 4 la carte, 5 le panneau de droite, 6 la recherche, 7 les réglages, 8 la légende.](captures/c01_ecran.png)

## 3. Démarrage rapide

**Lire les idées d'articles** (aucune commande) :

1. Ouvrez `notes/03_SYNTHESIS_AND_LEADS.md` dans Obsidian.
2. Section 3 : le classement des pistes, critère par critère.
3. Section 4 : les pistes approfondies (question, mécanisme, données, risques).
4. Section 7 : les ajouts datés depuis la dernière synthèse.

**Lancer un cycle de veille** (trois commandes, une session par commande) :

1. Ouvrez Claude Code dans `D:\Claude_Veille`.
2. Tapez `/research-watch collect` (effort *medium*). Claude trie les flux en attente et cherche les publications.
3. Tapez `/research-watch ideas` (effort *high*). Claude reconstruit la carte d'idées et propose de nouvelles pistes.
4. Ouvrez une **nouvelle session**, puis tapez `/research-watch synthesize` (effort *high*). Claude approfondit 3 à 5 pistes.
5. Lisez la synthèse mise à jour.

**Ouvrir la carte d'idées** : double-cliquez sur `graphify-out\graph3d.html`. Elle marche sans connexion Internet.

**Astuce** : en cas de doute, `/research-watch status` dit où en est la veille et quelle est la prochaine étape. Cette commande ne modifie rien.

## 4. Le cycle de veille

<div class="flow"><span>Flux RSS<br>chaque soir</span><b>→</b><span><b>1. collect</b><br>effort medium</span><b>→</b><span><b>2. ideas</b><br>effort high</span><b>→</b><span><b>3. synthesize</b><br>nouvelle session</span><b>→</b><span>3 à 5 pistes<br>approfondies</span></div>

### Phase 1 : `/research-watch collect`

1. Lance le script RSS pour récupérer les dernières nouveautés.
2. Trie tous les digests en attente, du plus ancien au plus récent : fusionne les doublons, note chaque élément de 0 à 10 (grille, section 6), garde ceux à 7 ou plus (environ 10 au plus par volet), range les digests traités dans `sources/feeds/screened/`.
3. Fait des recherches ciblées (OpenAlex, Crossref, Consensus, web) avec un budget de 24 requêtes et 60 références par lot, puis s'arrête et demande avant un autre lot.
4. Mesure les tendances (nombre de publications par an sur un concept).
5. Enregistre les signaux (`SIG`), les articles (`ART`), les pistes provisoires (`LEAD`) et chaque requête (`QRY`).

### Carte d'idées : `/research-watch ideas`

1. Construit ou met à jour le graphe Graphify à partir des fiches SIG et ART.
2. Lit les communautés de concepts, les connexions surprenantes et les **trous** (deux sujets influents presque sans lien).
3. Vérifie chaque idée par 2 ou 3 recherches, écrit `notes/05_IDEA_MAP.md` et ajoute les nouvelles pistes.
4. Régénère la carte `graph3d.html` (`python tools/viz/make_graph3d.py`).

### Phase 2 : `/research-watch synthesize`

1. Réévalue toutes les pistes, fusionne les reformulations, puis choisit les 3 à 5 plus prometteuses (cycle 2 : 4 pistes, 3 fusions).
2. Explore leur voisinage de citations (qui cite les articles clés, ce qu'ils citent).
3. Cherche les contre-preuves (au moins une recherche Consensus par piste), l'apport théorique et la faisabilité.
4. Écrit `notes/03_SYNTHESIS_AND_LEADS.md` et un fichier `sources/leads/LEAD-nnn.bib` par piste, puis marque le cycle « complete » dans `notes/04_WATCH_STATE.md`.
5. La suite est la vôtre : choisir une piste, puis `/watch-library export LEAD-nnn` (section 15).

**Astuce** : une phase = une session. Si la conversation devient longue, tapez `/compact`, ou ouvrez une nouvelle session et retapez la même commande : la veille reprend depuis les fichiers.

## 5. Les flux RSS de 21h

Chaque soir à 21h, la tâche Windows `Claude_Veille_RSS` lance `tools/run_feeds.bat`, qui télécharge les 85 flux et écrit les nouveautés dans `sources/feeds/AAAA-MM-JJ.md`. Aucune IA n'est utilisée. Si le PC est éteint à 21h, la tâche se lance au démarrage suivant.

**Vérifier que ça a tourné** : ouvrez `tools/feeds_runs.log`, une ligne par lancement.

| Ligne du journal | Signification |
|---|---|
| `OK` | Tout va bien |
| `OK, 2 feed(s) in error` | Digest créé, mais 2 flux n'ont pas répondu (noms sur la ligne) ; souvent passager |
| `PERSISTENT: …` | Un flux en erreur 3 relevés de suite : vérifier son adresse dans `tools/feeds.txt` |
| `FAILED` | Le script a planté ; détail dans `tools/feeds_last_run.txt` |
| Pas de ligne ce jour-là | La tâche ne s'est pas lancée |

**Lancer à la main** :

| Commande | Effet |
|---|---|
| `python tools/fetch_feeds.py` | Nouveautés des 30 derniers jours |
| `python tools/fetch_feeds.py --days 7` | Nouveautés des 7 derniers jours |
| `python tools/fetch_feeds.py --max-per-feed 10` | Au plus 10 éléments par flux |
| `python tools/fetch_feeds.py --dry-run` | Test : affiche le résultat sans rien enregistrer |

**Ajouter un flux** : une ligne dans `tools/feeds.txt`, au format `volet | nom | url | mots-clés`. Les mots-clés sont cherchés en début de mot (« work » trouve « workers ») ; ceux de 3 lettres ou moins doivent être des mots entiers.

À savoir :

- Un élément n'apparaît qu'une fois, même si vous lancez le script plusieurs fois (mémoire dans `tools/.feeds_state.json`, à ne pas toucher).
- Plusieurs lancements le même jour donnent `AAAA-MM-JJ.md`, `AAAA-MM-JJ-2.md`… Rien n'est écrasé.
- Lancer le script ne lance pas la veille : les digests attendent le prochain `collect`.
- Un post Hacker News ou Reddit n'est jamais une preuve : il mène à la source primaire.

## 6. Fichiers, identifiants et grille de tri

| Fichier | Contenu |
|---|---|
| `notes/00_WATCH_PLAN.md` | Le protocole ; il prime sur tout le reste |
| `notes/01_LEADS_MATRIX.md` | Signaux (SIG), pistes (LEAD), vérifications |
| `notes/01_PUBLICATIONS_MATRIX.md` | Une ligne par article scientifique (ART) |
| `notes/02_SEARCH_LOG.md` | Chaque requête (QRY), tendances, bilan par cycle |
| `notes/03_SYNTHESIS_AND_LEADS.md` | **Les idées retenues** : classement, pistes approfondies, ajouts datés |
| `notes/04_WATCH_STATE.md` | Où en est la veille ; ligne **Next action** |
| `notes/05_IDEA_MAP.md` | Carte d'idées : candidats issus du graphe, trous vérifiés (sections 10 et 11) |
| `notes/papers/ART-nnn.md` | Une fiche par article |
| `sources/web/SIG-nnn.md` | Une fiche par signal |
| `sources/leads/LEAD-nnn.bib` | Références vérifiées d'une piste |
| `library/` | Productions de `/watch-library` (rapports, brouillons de revue) |

| Identifiant | Ce que c'est |
|---|---|
| `SIG-nnn` | **Signal** : une nouveauté technologique ou organisationnelle |
| `ART-nnn` | **Article** scientifique dont le DOI a été vérifié |
| `LEAD-nnn` | **Piste d'article** |
| `QRY-nnn` | **Requête** effectuée (traçabilité) |

<div class="flow"><span>QRY<br>requête</span><b>→ trouve →</b><span>SIG / ART</span><b>→ inspire, appuie ou contredit →</b><span>LEAD<br>piste</span><b>→</b><span>.bib<br>Zotero, Research Rabbit</span></div>

**La grille de tri (0 à 10)**

| Note | Technologie | Organisations | Science |
|---|---|---|---|
| 9-10 | Capacité qui change le travail, évaluée de façon indépendante | Usage documenté à grande échelle, régulation contraignante | Revue Q1, théorie nouvelle, en plein dans un axe |
| 7-8 | Version notable, projet open source adopté | Enquête ou cas avec méthode décrite | Bonne revue ou prépublication utile |
| 5-6 | Amélioration mineure, démo sans évaluation | Cas d'éditeur, chiffres auto-déclarés | Sujet voisin |
| 0-4 | Correctif, rumeur, marketing | Communiqué, article générique | Hors sujet |

7 ou plus : candidat vérifié ; 5 à 6 : listé seulement ; moins de 5 : écarté.

**Niveaux de preuve d'un signal**, du plus faible au plus fort : annonce, démonstration, évaluation indépendante, usage documenté. Une annonce d'éditeur prouve ce que l'éditeur affirme, pas un bénéfice pour l'organisation. Dans les matrices : **NR** = non rapporté, **NE** = non évaluable, **NA** = non applicable.

**Les six axes** : décision et collaboration humain–IA ; autonomie, agents et coordination des processus ; gouvernance, contrôle, confiance et responsabilité ; travail, compétences et apprentissage ; stratégie, innovation et création de valeur ; adoption, intégration et transformation des SI.

## 7. La carte d'idées : l'écran

La carte transforme les fiches (SIG, ART, LEAD) en réseau de concepts. Elle sert à repérer un **lien que personne n'a encore fait** entre une nouveauté technologique, un changement dans les organisations et une théorie.

**Ouvrir** : double-clic sur `graphify-out\graph3d.html`. Après chaque `/research-watch ideas`, la carte est régénérée (sinon : `python tools/viz/make_graph3d.py`).

| Zone | Où | À quoi elle sert |
|---|---|---|
| Les trois étapes | En haut au centre | **1 Explorer les sujets → 2 Repérer un trou → 3 Vérifier une piste** : le chemin vers un article |
| Vues | En haut à gauche | **Vue sujets** (une bulle par sujet) ou **Vue nœuds** (fiches et concepts) ; **2D** ou **3D** |
| La carte | Au centre | Clic = choisir ; double-clic sur un sujet = voir ses nœuds ; clic dans le vide = tout réafficher |
| Le panneau | À droite | La liste de l'étape en cours, ou le détail de ce qui est choisi ; tout y est cliquable |
| Recherche | En haut à droite | Un sujet, une fiche (`ART-165`) ou une piste (`LEAD-004`) |
| Réglages | En haut à droite | Noms, nombre de nœuds, liens devinés, triangles bleus, taille, couleur, disposition |

Une seule sélection pilote tout : choisir un élément dans la liste, sur la carte ou par la recherche allume la carte, éteint le reste et remplit le panneau.

**Vue sujets** (à l'ouverture) : une bulle par sujet (communauté de nœuds très liés, 119 en décembre 2026). Taille = **influence** (part du rôle de passerelle tenue par le sujet). Trait = liens entre sujets. **Pointillé orange = un trou.**

## 8. Étape 1 : explorer les sujets

Le panneau liste les 4 sujets principaux, puis les autres, avec leur influence. Plus bas : les **groupes de fiches** (section 11).

Cliquez un sujet dans la liste ou sur la carte. Le panneau montre :

![le détail d'un sujet. 1 retour à la liste, 2 voir ses nœuds (vue nœuds), 3 les pistes qui s'appuient sur ce sujet, 4 les trous qui le touchent ; plus bas, ses fiches et ses concepts principaux.](captures/c02_sujet.png)

**Astuce** : un sujet qui porte déjà beaucoup de pistes est bien couvert ; un sujet influent avec peu de pistes est une zone à creuser.

## 9. Étape 2 : repérer un trou

Un **trou** = deux sujets influents presque sans lien direct (les pistes de la veille ne comptent pas). C'est là qu'une question d'article peut naître.

![l'étape 2. 1 l'étape « Repérer un trou » et le nombre de trous, 2 un trou : les deux sujets, le nombre de liens et son statut.](captures/c03_trous.png)

Chaque trou porte un statut :

| Statut | Signification |
|---|---|
| **déjà traité** | Vérifié par la veille (`notes/05_IDEA_MAP.md`, sections 10 et 11) ; le panneau dit quand, le verdict et la piste qui l'a repris |
| **à examiner** | Nouveau, à vérifier au prochain `/research-watch ideas` |

Cliquez un trou. Sur la carte : le sujet A en orange, le sujet B en bleu, le **sujet pont** en blanc.

![un trou choisi. 1 le numéro du trou, les deux sujets et le verdict de la veille, 2 le sujet pont, 3 les fiches passerelles avec leur chemin A → passerelle → B, 4 les fiches du sujet A (puis celles de B).](captures/c04_trou.png)

Les **fiches passerelles** touchent déjà les deux sujets : ce sont les lectures qui permettent de construire le pont. Une flèche rouge dans un chemin est un lien deviné, à vérifier. Le bouton **Trou suivant** passe au trou d'après.

**Attention** : un trou dans la carte ne prouve pas un vide dans la littérature. Il peut venir de ce que la veille n'a pas encore collecté. Chaque question se vérifie par des recherches avant de devenir une piste.

## 10. Étape 3 : vérifier une piste

La liste montre les 21 pistes de la matrice (`notes/01_LEADS_MATRIX.md`, section B) avec leur statut.

![les 21 pistes. 1 l'étape « Vérifier une piste », 2 une piste : identifiant, titre et statut.](captures/c05_pistes.png)

Cliquez une piste. Ses fiches s'allument sur la carte et le panneau donne :

![une piste choisie (LEAD-004). 1 titre et statut complet, 2 les sujets concernés, 3 les fiches de la piste ; tout en bas, les liens vers la matrice et la synthèse dans Obsidian.](captures/c06_piste.png)

Les fiches ajoutées après la dernière construction de la carte sont signalées « pas encore sur la carte ».

## 11. Vue nœuds, 3D, fiches et groupes

**Vue nœuds** : chaque point est une fiche (SIG, ART, LEAD), un concept ou un résultat tiré d'une fiche.

| Élément | Signification |
|---|---|
| Couleur | Le sujet du nœud ; **or = piste LEAD** |
| Taille | Nombre de liens (ou rôle de passerelle, dans Réglages) |
| Trait gris | Lien écrit dans les fichiers |
| **Trait rouge** | Lien deviné (INFERRED ou AMBIGUOUS) : une hypothèse, jamais une preuve |
| Surface bleue | Un groupe de fiches (voir plus bas) |

Par défaut, seuls les 150 nœuds les plus reliés sont affichés (Réglages : 100 à tous) ; les nœuds de la sélection, les pistes et les membres des groupes restent toujours visibles.

![la vue nœuds en 2D. 1 le bouton Vue nœuds, 2 la légende, 3 le panneau de l'étape en cours.](captures/c07_noeuds2d.png)

**3D** : cliquez **3D**. Glissez pour tourner, molette pour zoomer, clic droit pour déplacer.

![la vue nœuds en 3D. 1 le bouton 3D, 2 la carte en 3D (glisser pour tourner).](captures/c08_noeuds3d.png)

**Une fiche** : cliquez un nœud, ou tapez son identifiant dans la recherche. Le panneau donne le titre, le type, le sujet, les **pistes qui utilisent cette fiche**, le lien **Ouvrir dans Obsidian**, le chemin du fichier, les fiches et concepts liés.

![une fiche trouvée par la recherche. 1 la recherche (ART-165), 2 la fiche : type, nombre de liens, rang de passerelle, 3 les pistes qui l'utilisent, 4 le fichier (Ouvrir dans Obsidian), 5 les fiches liées, 6 les concepts liés.](captures/c09_fiche.png)

**Groupes de fiches (triangles bleus)** : 3 à 8 nœuds que les sous-agents ont réunis parce qu'ils défendent ensemble une même idée, sans forcément se citer (33 groupes). Choisissez-en un dans l'étape 1, liste « Groupes de fiches » : il s'affiche en bleu franc avec ses fiches dans le panneau. Utile pour ébaucher une section de revue de littérature ou voir les preuves d'une piste.

![un groupe de fiches choisi. 1 le nom du groupe, 2 ses fiches (un clic ouvre la fiche).](captures/c11_groupes.png)

## 12. Réglages et carte Graphify d'origine

![les réglages. 1 le bouton Réglages, 2 les réglages d'affichage.](captures/c10_reglages.png)

| Réglage | Effet |
|---|---|
| Noms sur le graphe | Affiche ou masque les étiquettes |
| Nœuds affichés (vue nœuds) | 100, 150… ou tous |
| Liens devinés par graphify | Affiche ou masque les traits rouges |
| Triangles bleus | Affiche ou masque les groupes de fiches |
| Taille des nœuds | Nombre de liens ou rôle de passerelle |
| Couleur des nœuds | Par sujet, par volet ou par type de fiche |
| Disposition | Libre, grands nœuds au centre ou à l'extérieur |

Les réglages sont gardés pour la prochaine ouverture. Le lien `graph.html` en bas ouvre la **carte Graphify d'origine** (copie de travail : `graphify-out\graph2d.html`).

![la carte Graphify d'origine. 1 la carte de tous les nœuds, 2 la recherche, 3 le détail du nœud cliqué, 4 la liste des communautés (cocher pour filtrer).](captures/c12_graphify.png)

On peut aussi ouvrir `graph\graph.canvas` dans Obsidian, ou lire le rapport écrit `graphify-out\GRAPH_REPORT.md`.

## 13. Interroger le graphe sans token

Dans un terminal ouvert dans `D:\Claude_Veille` (0 token) :

| Commande | Effet |
|---|---|
| `graphify query "agent skills and expertise"` | Répond à une question à partir du graphe |
| `graphify explain "Expertise bypass"` | Explique un concept et ses liens principaux (`--all` pour tous) |
| `graphify path "delegation" "managerial authority"` | Chemin entre deux concepts |
| `python tools/viz/gaps.py` | Influence des sujets, trous structurels, sujet pont et fiches passerelles |

`explain` et `path` attendent des noms proches de ceux du graphe : cherchez-les d'abord dans la carte ou dans `GRAPH_REPORT.md`. Si le nom n'existe pas, la commande répond « No node matching ».

**Ne jamais utiliser** : `graphify label`, `graphify cluster-only` sans `--no-label`, ni aucune option `--backend` ou `--model`. Ces commandes enverraient vos notes à un autre modèle que Claude.

## 14. Réutiliser la matière : watch-library

Dans Claude Code :

| Commande | Ce qu'elle fait | Résultat |
|---|---|---|
| `/watch-library ask "question"` | Répond à partir du corpus, chaque affirmation citée avec son identifiant | Réponse dans la conversation |
| `/watch-library refresh` | Liste ce qui a vieilli, cherche si les prépublications sont publiées ; ne modifie rien sans accord | `library/REFRESH_<date>.md` |
| `/watch-library export LEAD-nnn` | Dossier d'écriture d'une piste et sa bibliographie vérifiée | `sources/leads/LEAD-nnn_pack.md` et `.bib` |
| `/watch-library review "thème"` | Brouillon de revue de littérature, organisé par mécanisme | `library/REVIEW_<thème>.md` |

**Comment lire une piste** : phénomène, mécanisme proposé, niveau d'analyse, question précise, études proches, apport théorique, données accessibles, risques, ce qui l'invaliderait. Trois mentions à ne pas confondre : *evidence* (ce que dit la source), *authors' interpretation* (ce qu'en concluent ses auteurs), *own inference* (hypothèse de la veille, à tester). « Not found » veut dire « non trouvé dans le périmètre exploré ».

## 15. De la veille à l'article publié : le processus de A à Z

La veille trouve et vérifie l'idée ; Claude aide à chaque étape ; c'est vous qui décidez du contenu et qui signez l'article. Le chemin complet compte trois parties et seize étapes.

<div class="flow"><span><b>A</b><br>La veille trouve l'idée<br>étapes 1 à 4</span><b>→</b><span><b>B</b><br>De la piste au protocole<br>étapes 5 à 11</span><b>→</b><span><b>C</b><br>De l'étude à l'article publié<br>étapes 12 à 16</span></div>

### Partie A : la veille trouve l'idée

| Étape | Qui | Quoi faire | Ce que vous obtenez |
|---|---|---|---|
| 1. Surveiller | Automatique | Flux RSS chaque soir à 21h (section 5) | Digests des nouveautés dans `sources/feeds/` |
| 2. Collecter | Claude | `/research-watch collect` : tri des flux, recherches ciblées, tendances | Signaux (SIG), articles (ART), pistes provisoires (LEAD) |
| 3. Croiser | Claude | `/research-watch ideas` : carte d'idées, trous entre sujets, vérification rapide | Nouvelles pistes, `notes/05_IDEA_MAP.md` |
| 4. Approfondir | Claude | `/research-watch synthesize` (nouvelle session) : citations, contre-preuves, faisabilité | 3 à 5 pistes approfondies et classées, un `.bib` par piste |

### Partie B : de la piste au protocole d'étude

| Étape | Qui | Quoi faire | Ce que vous obtenez |
|---|---|---|---|
| 5. Choisir la piste | Vous | Synthèse, sections 3 et 4 : écart avec la littérature, apport théorique, **données que vous pouvez réellement obtenir**, risque d'être devancé | Une piste et sa question |
| 6. Vérifier qu'elle tient | Claude | « Cherche des contre-preuves pour LEAD-nnn » ; `/watch-library refresh` pour savoir si des prépublications clés sont parues | Écart confirmé ou piste à reformuler |
| 7. Dossier d'écriture | Claude | `/watch-library export LEAD-nnn` | `sources/leads/LEAD-nnn_pack.md` : sources clés, convergences, contradictions ; `.bib` vérifié |
| 8. Carte des citations | Vous | Importer le `.bib` dans Zotero, puis Research Rabbit ou Litmaps ; déposer les articles trouvés dans `sources/` | Les articles manquants autour de la piste |
| 9. Lire les textes intégraux | Vous + Claude | PDF des 5 à 8 articles clés dans `sources/`, puis « lis ART-nnn et complète sa fiche » | Fiches fondées sur le texte, avec page, section ou tableau |
| 10. Revue de littérature | Claude, relu par vous | `/watch-library review "thème de la piste"` | `library/REVIEW_<thème>.md` : brouillon organisé par mécanisme, chaque phrase citée, paragraphe « Méthode » tiré du journal des requêtes |
| 11. Concevoir l'étude | Vous + Claude | Repartir de la section 4 de la synthèse : mécanisme, niveau d'analyse, ancrage en management et en SI, puis préciser le terrain, l'échantillon, les variables ou les thèmes, la méthode d'analyse et les limites | Un protocole d'étude |

### Partie C : de l'étude à l'article publié

| Étape | Qui | Quoi faire | Ce que vous obtenez |
|---|---|---|---|
| 12. Collecter et analyser les données | Vous + Claude | Enquête, entretiens, cas, données d'archives ou expérience, selon le protocole ; demandes d'accord (consentement, comité d'éthique de votre établissement) si des personnes sont interrogées. Claude peut aider à préparer les outils et l'analyse | Les résultats |
| 13. Rédiger | Vous + Claude | Plan classique : introduction (problème et écart), cadre théorique, méthode, résultats, discussion (apport, limites, implications), conclusion. Claude rédige une section à partir des fiches, toujours avec les identifiants | Le manuscrit |
| 14. Choisir la revue | Vous | **À la fin**, une fois l'apport précis : la revue dont les articles récents dialoguent avec le vôtre (les matrices de la veille montrent où paraissent les travaux proches) | La revue cible |
| 15. Soumettre | Vous | Mettre aux normes de la revue, vérifier chaque référence et chaque DOI, écrire la lettre à l'éditeur | Article soumis |
| 16. Réviser et publier | Vous + Claude | Répondre point par point aux évaluateurs ; relancer une recherche sur la piste pour intégrer les travaux parus entre-temps | Article accepté |

Après la soumission, demandez à Claude de mettre à jour le statut de la piste : la matrice et la section 7 de la synthèse le notent, et le cycle suivant de la veille en tient compte.

**Plusieurs articles à partir de la même veille**

- **Un article empirique par piste approfondie** : chacune a sa question, ses données et sa méthode (section 4 de la synthèse).
- **Une piste et son cas de contraste** : LEAD-004 (artefacts de gouvernance) et LEAD-016 (registres produits par l'agent) peuvent faire deux articles, ou un article avec un cas de contraste.
- **Un article conceptuel** : les mécanismes communs à plusieurs pistes (section 2 de la synthèse), à condition de les vérifier d'abord, car ce sont des hypothèses de la veille.
- **Un article de revue de littérature** : le journal des requêtes documente déjà la méthode de recherche (sources, requêtes, dates, nombres).

**Règles en écrivant** : ne jamais citer un article au-delà de ce que sa fiche dit avoir lu ; ne jamais inventer une référence, un DOI ou un résultat ; écrire « peu étudié dans le périmètre exploré », jamais « aucune étude n'existe » ; distinguer ce que dit la source, ce qu'en concluent ses auteurs et votre propre interprétation.

## 16. Suivi des skills d'agents et versions

**Suivi des skills d'agents par domaine** : une fois par semaine, à la suite des flux de 21h, `tools/skills_tracker.py` mesure l'usage des skills d'agents par domaine (dépôts GitHub, presse, publications) et écrit `sources/trends/SKILLS_TRACKER.md`, avec l'évolution depuis la semaine d'avant. Pour le refaire tout de suite : `python tools/skills_tracker.py --force` (environ 3 minutes).

**Versions et sauvegardes** : une version de tout le dossier est enregistrée automatiquement à la fin de chaque réponse de Claude (dans `.versions/`, un historique local ; rien n'est envoyé sur Internet). Si rien n'a changé, aucune version n'est créée.

| Je veux… | Commande |
|---|---|
| Voir les versions | `python tools/versions.py list` |
| Marquer une étape | `python tools/versions.py save "avant de changer de piste"` |
| Savoir ce qu'une version a changé | `python tools/versions.py show 12` |
| Regarder une version sans rien toucher | `python tools/versions.py export 12` → `versions_export/` |
| Remettre un seul fichier | `python tools/versions.py restore 12 notes/03_SYNTHESIS_AND_LEADS.md` |
| Remettre tout le dossier | `python tools/versions.py restore 12` |

Une restauration ne détruit rien : l'état d'avant est d'abord enregistré comme nouvelle version. Vous pouvez aussi demander à Claude : « remets la synthèse comme ce matin ». Ne supprimez jamais `.versions/`.

**Attention** : ces copies sont sur le même disque `D:`. Copiez de temps en temps un `export` sur une clé USB ou un cloud.

## 17. Tokens, coûts et règles

| Élément | Coût |
|---|---|
| Flux RSS (21h), `graphify query / explain / path`, `gaps.py`, `versions.py` | **0 token** |
| `/research-watch status` | Très faible |
| `/research-watch collect` (1 lot) | Moyen, effort *medium* |
| `/research-watch ideas` | Élevé la première fois, puis faible : seuls les fichiers nouveaux sont réanalysés |
| `/research-watch synthesize` | Élevé, effort *high* |

Tout passe par l'abonnement Claude Code : pas de facture à l'usage, mais un quota. Les fichiers sont la mémoire, pas la conversation : Claude commence toujours par `notes/04_WATCH_STATE.md`.

**Les règles à ne pas oublier**

1. **Claude uniquement** : aucun autre modèle, aucune API d'IA externe.
2. Le protocole `notes/00_WATCH_PLAN.md` prime sur tout le reste.
3. Rien sans source vérifiée : un article sans DOI vérifié n'entre pas ; un élément de flux n'est jamais une preuve.
4. Observé ≠ interprété ≠ supposé. On ne déduit pas l'adoption de la seule existence d'un outil.
5. Les fichiers sont écrits en anglais ; Claude répond en français.
6. Garder les trois disciplines en vue : systèmes d'information, management, IA.

## 18. Problèmes fréquents et reprise après une pause

**Je reviens après une pause**

1. Lisez la synthèse (`notes/03_SYNTHESIS_AND_LEADS.md`, sections 3, 4 et 7).
2. Ouvrez `tools/feeds_runs.log` : les dernières lignes doivent dire `OK`.
3. Ouvrez `notes/04_WATCH_STATE.md` : la ligne **Next action** dit quoi faire.
4. Ouvrez Claude Code dans `D:\Claude_Veille` et tapez la commande indiquée.
5. En cas de doute : `/research-watch status`.

| Problème | Solution |
|---|---|
| Aucune ligne récente dans `feeds_runs.log` | PowerShell : `Get-ScheduledTaskInfo -TaskName Claude_Veille_RSS`, puis `Start-ScheduledTask -TaskName Claude_Veille_RSS` |
| Un flux `PERSISTENT` plusieurs jours | Son adresse a peut-être changé : corriger ou commenter (`#`) la ligne dans `tools/feeds.txt` |
| Reddit en erreur 429 | Trop de requêtes ; repris le lendemain. Erreur durable depuis le 21 novembre 2026 : à revoir |
| arXiv vide le week-end | Normal |
| `/research-watch` inconnu | Claude Code n'est pas ouvert dans `D:\Claude_Veille` |
| Conversation trop longue | `/compact`, ou nouvelle session et même commande |
| La carte ne montre pas les dernières fiches | `python tools/viz/make_graph3d.py` (ou relancer `/research-watch ideas`) |
| `graphify explain` répond « No node matching » | Le nom n'est pas dans le graphe : prendre un nom vu sur la carte |
| Consensus ne répond plus | Forfait Pro actif : le connecteur est sans doute déconnecté ; le reconnecter dans l'application. En attendant, la veille passe par OpenAlex et le note dans le journal |
| Une modification a tout cassé | `python tools/versions.py list`, puis `restore N` vers la dernière version saine |

## 19. Index des commandes de A à Z

| Commande | Où | Effet |
|---|---|---|
| `/clear` | Claude Code | Repart à zéro ; la veille reprend depuis les fichiers |
| `/compact` | Claude Code | Résume une conversation longue |
| `/graphify . --update --mode deep` | Claude Code | Réanalyse seulement les fichiers nouveaux (normalement fait par `ideas`) |
| `/research-watch collect` | Claude Code | Phase 1 : tri des flux, recherches, signaux, articles, pistes |
| `/research-watch ideas` | Claude Code | Carte d'idées et nouvelles pistes |
| `/research-watch status` | Claude Code | Où en est la veille (ne modifie rien) |
| `/research-watch synthesize` | Claude Code | Phase 2 : 3 à 5 pistes approfondies |
| `/watch-library ask "…"` | Claude Code | Réponse citée à partir du corpus |
| `/watch-library export LEAD-nnn` | Claude Code | Dossier d'écriture et `.bib` |
| `/watch-library refresh` | Claude Code | Ce qui a vieilli, prépublications publiées |
| `/watch-library review "…"` | Claude Code | Brouillon de revue de littérature |
| `graphify explain "…"` | Terminal | Un concept et ses liens |
| `graphify path "A" "B"` | Terminal | Chemin entre deux concepts |
| `graphify query "…"` | Terminal | Question au graphe |
| `python guide/build_guide.py` | Terminal | Refait les captures et ce guide PDF (serveur local du port 8765 lancé) |
| `python tools/fetch_feeds.py` | Terminal | Flux RSS à la main (`--days`, `--max-per-feed`, `--dry-run`) |
| `python tools/skills_tracker.py --force` | Terminal | Relevé des skills d'agents tout de suite |
| `python tools/versions.py list / save / show / export / restore` | Terminal | Versions du dossier |
| `python tools/viz/gaps.py` | Terminal | Trous structurels et sujets ponts |
| `python tools/viz/make_graph3d.py` | Terminal | Régénère la carte d'idées |

## 20. Contrôle du guide

Le guide a été mis à jour le 4 décembre 2026, à la fin du cycle 2 ; les captures ont été reprises automatiquement dans Chrome sur la veille réelle.

| Partie testée | Résultat |
|---|---|
| Carte d'idées : 3 étapes, vue sujets, vue nœuds 2D et 3D, sujet, trou, piste, fiche par la recherche, groupe de fiches, réglages | Tout s'affiche (captures 1 à 12) |
| Carte Graphify d'origine (`graph2d.html`) | S'affiche : 1 568 nœuds, 4 142 liens, 119 communautés |
| Explication animée (`guide/systeme_anime.html`) | Les 7 parcours se chargent, aucune erreur ; capture 13 prise sur l'étape 6 de la vue d'ensemble |
| `python tools/versions.py list` | 58 versions listées |
| Cycle 2 complet : `/research-watch collect` (3 lots), `ideas`, `synthesize` | Faits du 28 novembre au 4 décembre 2026 ; résultats dans les notes |

À savoir :

- Les deux flux Reddit sont en erreur depuis le 21 novembre 2026 (`PERSISTENT` dans le journal).
- Pas encore testées sur la veille réelle : les commandes `/watch-library` (export, review), qui serviront au passage à l'article.
