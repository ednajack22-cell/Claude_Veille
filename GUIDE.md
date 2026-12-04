# Guide du projet Claude_Veille

> **À lire en premier quand tu reviens sur le projet après une pause.**
> Dernière mise à jour : 21 novembre 2026 (fin du cycle 1). Les schémas s'affichent dans Obsidian (mode lecture).
> Liste détaillée des commandes : [[COMMANDES]]. Lire la carte d'idées et la vue 3D : [[GUIDE_GRAPHE]].
> Guide illustré en PDF (captures annotées) : `Guide_utilisation_veille.pdf`, refait par `python guide/build_guide.py` (texte : `guide/GUIDE_UTILISATION.md`).

---

## 0. Mode d'emploi rapide : je veux…

Toutes les commandes `/…` se tapent dans **Claude Code ouvert dans `D:\Claude_Veille`**. Les commandes `python …` et `graphify …` se tapent dans un terminal ouvert dans le même dossier (0 token).

| Je veux… | Où regarder ou quoi faire |
|---|---|
| **Lire les idées d'articles retenues** | `notes/03_SYNTHESIS_AND_LEADS.md` : § 3 classement des pistes, § 4 les 5 pistes approfondies, § 7 les ajouts récents (mis à jour automatiquement, voir plus bas) |
| Voir le détail d'une piste (question, données, statut) | `notes/01_LEADS_MATRIX.md`, section B (une ligne par LEAD) ; historique en section D |
| Savoir d'où vient une idée du graphe | `notes/05_IDEA_MAP.md` (candidats IM-…, trous structurels en section 10) |
| Savoir où en est la veille et quoi faire ensuite | `notes/04_WATCH_STATE.md`, ligne **Next action** — ou `/research-watch status` (ne modifie rien) |
| Lire un article du corpus | `notes/papers/ART-nnn.md` (dans Obsidian : cliquer sur un lien `[[ART-nnn]]`) |
| Voir la carte d'idées | Double-clic sur `graphify-out\graph3d.html` : trois étapes (explorer les sujets, repérer un trou, vérifier une piste), vue sujets ou vue nœuds, 2D ou 3D — mode d'emploi dans [[GUIDE_GRAPHE]] |
| Poser une question sur ce que la veille contient déjà | `/watch-library ask "ma question"` (réponse citée avec les ART/SIG), ou `graphify query "…"` (0 token) |
| **Préparer un article** | Suivre le § 15 (8 étapes, de la piste au manuscrit) ; outils : `/watch-library export LEAD-nnn` (dossier d'écriture + BibTeX vérifié), `/watch-library review "thème"` (brouillon de revue de littérature) |
| Voir la carte des citations d'une piste | Importer `sources/leads/LEAD-nnn.bib` dans Research Rabbit ou Litmaps |
| Ajouter un article ou un PDF que j'ai trouvé | Le déposer dans `sources/` ; il sera trié au prochain `/research-watch collect` |
| Ajouter un flux RSS | Une ligne dans `tools/feeds.txt` (voir [[COMMANDES]] § 2) |
| Vérifier ce qui a vieilli (prépublications publiées, signaux à vérifier) | `/watch-library refresh` |
| **Suivre l'usage des skills d'agents par domaine** | `sources/trends/SKILLS_TRACKER.md` (mis à jour chaque semaine avec les flux de 21h : dépôts GitHub, articles de presse et publications par domaine, avec l'évolution depuis la semaine d'avant) ; pour le refaire tout de suite : `python tools/skills_tracker.py --force` |
| **Revenir à une version précédente** | `python tools/versions.py list` pour voir les versions, puis `restore N` (tout le dossier) ou `restore N fichier` (un seul fichier) — voir § 16 |
| Lancer le cycle suivant | `/research-watch collect` (effort medium), puis `/research-watch ideas`, puis `/research-watch synthesize` dans une nouvelle session |

### Ce qui se met à jour tout seul
- **La synthèse** (`03_SYNTHESIS_AND_LEADS.md`) : dès qu'une piste est créée, fusionnée, abandonnée ou reclassée — par `collect`, `ideas`, une vérification des trous ou une simple demande dans la conversation — Claude ajoute une entrée datée dans sa **section 7**, met à jour le tableau de classement (§ 3) et la note de la piste concernée (§ 4). Règle inscrite dans `CLAUDE.md` et dans le skill `research-watch` (« Keep the synthesis current »). Au `synthesize` suivant, la section 7 est intégrée au texte principal.
- **La vue 2D/3D et les trous structurels** : régénérés à chaque `/research-watch ideas` (`tools/viz/make_graph3d.py`, `tools/viz/gaps.py`).
- **Les flux RSS** : chaque soir à 21h (§ 4).
- **Le suivi des skills par domaine** : une fois par semaine, à la suite des flux de 21h (`sources/trends/SKILLS_TRACKER.md`).
- **Les sauvegardes** : une version du dossier est enregistrée automatiquement à la fin de chaque réponse de Claude dans ce projet (§ 16).

### Comment lire une piste
Chaque piste (LEAD) donne : le **phénomène**, le **mécanisme** proposé, le **niveau d'analyse**, la **question précise**, les études proches qui y répondent peut-être déjà, l'**apport théorique**, les **données accessibles** à un chercheur seul, les **risques** et **ce qui l'invaliderait**. Trois mentions à ne pas confondre : *evidence* (ce que dit une source), *authors' interpretation* (ce qu'en concluent ses auteurs), *own inference* (hypothèse de la veille, à tester). « Not found » veut dire « non trouvé dans le périmètre exploré », jamais « n'existe pas ».

### Les limites à garder en tête
- Jusqu'ici, **aucun texte intégral n'a été lu** : tout repose sur des résumés. Avant d'écrire, lire les 5 à 8 articles clés de la piste choisie.
- Environ un tiers du corpus est en prépublication (arXiv, SSRN) : vérifier s'ils sont publiés (`/watch-library refresh`).
- Consensus a un quota mensuel gratuit ; s'il est épuisé, la veille passe par OpenAlex et le note dans le journal.

---

## 1. Le projet en une minute

**Quoi ?** Une veille **scientifique et technologique** sur **systèmes d'information × management × IA**.

**Pourquoi ?** Trouver des **idées d'articles nouvelles et publiables** (revues Q1 en SI et en management) en croisant trois mondes :

| Volet | On y cherche | Exemples de sources |
|---|---|---|
| **Technologie** | Nouvelles capacités de l'IA, versions, évaluations, limites | Blogs OpenAI, DeepMind, Microsoft Research, arXiv, GitHub, Hacker News |
| **Organisations** | Usages réels, adoption, travail, gouvernance, régulation | MIT Sloan Management Review, Google News, EU AI Act newsletter |
| **Science** | Articles publiés, théories, résultats contradictoires | MISQ, ISR, JMIS, EJIS, ISJ, JSIS, Organization Science, AMJ… |

**L'idée clé :** une piste d'article naît souvent d'un **lien que personne n'a encore fait** entre une nouveauté technologique, un changement dans les organisations et une théorie. Le graphe Graphify sert à repérer ces liens.

**Comment ?** Tout se fait dans **Claude Code** (abonnement Claude, **aucun autre modèle**). Les résultats sont des fichiers Markdown, lus dans **Obsidian**.

---

## 2. Schéma d'ensemble

```mermaid
flowchart TB
    subgraph AUTO["Chaque soir à 21h, automatique, 0 token"]
        T["Tâche Windows<br/>Claude_Veille_RSS"] --> S["tools/fetch_feeds.py<br/>33 flux RSS"]
        S --> D["sources/feeds/AAAA-MM-JJ.md<br/>digest des nouveautés"]
        S --> L["tools/feeds_runs.log<br/>journal OK / erreur"]
    end

    subgraph CC["Claude Code, quand TU le décides"]
        C1["/research-watch collect<br/>phase 1"] --> C2["/research-watch ideas<br/>carte d'idées"]
        C2 --> C3["/research-watch synthesize<br/>phase 2"]
    end

    D --> C1
    W["Recherches web, OpenAlex,<br/>Crossref, Consensus"] --> C1
    C1 --> N["notes/ : matrices, journal,<br/>état de la veille"]
    C2 --> G["Graphify<br/>graphe des concepts"]
    G --> I["notes/05_IDEA_MAP.md<br/>nouvelles pistes"]
    C3 --> R["notes/03_SYNTHESIS_AND_LEADS.md<br/>+ fichiers .bib"]

    N --> O["Obsidian<br/>lecture, liens, graphe"]
    I --> O
    R --> O
    R --> RR["Research Rabbit / Litmaps<br/>import du .bib"]
```

**À retenir :**
- La **collecte RSS** tourne toute seule et ne coûte rien.
- Les **trois phases** dans Claude Code consomment des tokens : tu les lances toi-même, une phase par session.
- **Obsidian** sert seulement à lire : il ne lance rien.

---

## 3. Le cycle de veille, étape par étape

```mermaid
flowchart LR
    A(["Digests RSS<br/>accumulés"]) --> B["1. COLLECT<br/>effort medium"]
    B --> C{"Phase 1<br/>terminée ?"}
    C -- non, budget épuisé --> B
    C -- oui --> D["2. IDEAS<br/>effort high"]
    D --> E["3. SYNTHESIZE<br/>effort high,<br/>nouvelle session"]
    E --> F(["3 à 5 pistes<br/>approfondies"])
    F -. cycle suivant .-> A
```

### Phase 1 : `/research-watch collect`
1. Lance le script RSS pour récupérer les dernières nouveautés.
2. Trie **tous les digests en attente** (du plus ancien au plus récent) :
   - fusionne les doublons (un même événement = une seule entrée, rattachée à la source primaire) ;
   - note chaque élément de **0 à 10** avec la grille de son volet (voir § 6) ;
   - garde ceux à **7 ou plus**, environ **10 au plus par volet** ;
   - range les digests traités dans `sources/feeds/screened/`.
3. Fait des **recherches ciblées** pour combler ce que les flux ne couvrent pas, avec un **budget** de 24 requêtes et 60 références par lot. Au **premier cycle, 1 seul lot**, puis Claude s'arrête et te demande avant d'en faire un autre.
4. **Mesure les tendances** avec OpenAlex (nombre de publications par an sur un concept).
5. Enregistre :
   - les **signaux** : `SIG-nnn` dans la matrice, plus une fiche dans `sources/web/` ;
   - les **articles** : `ART-nnn` dans la matrice, plus une fiche dans `notes/papers/` ;
   - les **pistes provisoires** (`LEAD-nnn`) ;
   - chaque **requête** (`QRY-nnn`) dans le journal.
6. Met à jour l'état de la veille avec « phase 1 done ». Prochaine étape : `ideas`.

### Carte d'idées : `/research-watch ideas`
1. Construit (ou met à jour) le **graphe Graphify** à partir des fiches SIG et ART.
2. Lit le rapport du graphe :
   - **communautés** de concepts ;
   - **connexions surprenantes** entre technologie et science ;
   - **trous** : sujets très présents dans la technologie mais absents de la science, donc une lacune de recherche possible ;
   - **nœuds centraux**.
3. Vérifie rapidement chaque idée avec 2 ou 3 recherches.
4. Écrit `notes/05_IDEA_MAP.md` et ajoute les nouvelles pistes, d'origine « idea map ».

### Phase 2 : `/research-watch synthesize`
1. Choisit les 3 à 5 pistes les plus prometteuses.
2. Explore leur **voisinage de citations** avec OpenAlex : qui cite les articles clés, et ce qu'ils citent.
3. Cherche les **contre-preuves**, l'apport théorique et la faisabilité.
4. Écrit `notes/03_SYNTHESIS_AND_LEADS.md` et un fichier `sources/leads/LEAD-nnn.bib` par piste.

---

## 4. Le quotidien : les flux RSS de 21h

```mermaid
sequenceDiagram
    participant W as Windows (21h)
    participant S as fetch_feeds.py
    participant F as 33 flux RSS
    participant M as .feeds_state.json
    participant D as sources/feeds/
    participant J as feeds_runs.log
    W->>S: lance run_feeds.bat
    S->>M: quels éléments déjà vus ?
    S->>F: télécharge chaque flux
    F-->>S: articles, billets, publications
    S->>S: garde le nouveau, filtre par mots-clés
    alt il y a du nouveau
        S->>D: écrit AAAA-MM-JJ.md
    else rien de nouveau
        S->>S: aucun fichier
    end
    S->>M: mémorise ce qui a été vu
    S->>J: écrit une ligne OK / erreur
```

**Vérifier que ça a tourné :** ouvre `tools/feeds_runs.log`.

| Ligne du journal | Signification |
|---|---|
| `OK` | Tout va bien |
| `OK, 2 feed(s) in error` | Digest créé, mais 2 flux n'ont pas répondu ; leurs noms sont sur la ligne. Souvent passager : le flux est repris le lendemain |
| `FAILED` | Le script a planté ; le détail est dans `tools/feeds_last_run.txt` |
| Pas de ligne ce jour-là | La tâche ne s'est pas lancée (PC éteint, sans rattrapage) |

**Points importants :**
- Un élément n'apparaît **qu'une fois**, même si tu lances le script plusieurs fois.
- Lance-le au moins **une fois par semaine** : les flux ne gardent que les éléments récents.
- Lancer le script **ne lance pas la veille**. Les digests attendent simplement le prochain `collect`.

---

### Ce qui a été amélioré le 21 novembre 2026
- **85 flux** (contre 33 au départ), dont 4 sur les **skills d'agents** (arXiv, versions de la spécification, Google News « skills en entreprise » et « sécurité des skills ») ;
- auparavant **81 flux** : 7 sources de **robotique et d'IA incarnée** (arXiv robotique, IEEE Spectrum, The Robot Report, Science Robotics, Robotics and Computer-Integrated Manufacturing, 2 recherches Google News sur les robots au travail et les humanoïdes) ; 19 revues de management générales, **16 revues des autres sciences de gestion** (entrepreneuriat, finance, comptabilité, marketing, opérations et logistique — périmètre élargi le 21 novembre, plan v3.2), les revues de SI, et de nouvelles sources pratiques et technologiques — Harvard Business Review, McKinsey Insights, Business Horizons, One Useful Thing (Ethan Mollick), MIT Technology Review, Epoch AI et METR (évaluations indépendantes de l'IA), et deux recherches Google News (rapports de cabinets de conseil, évaluations indépendantes). Les sources généralistes (HBR, McKinsey, Business Horizons) ont un filtre de mots-clés IA.
- **Nouvelle tentative automatique** quand un flux échoue pour une raison passagère (réseau, serveur) : 3 essais espacés.
- **Téléchargements en parallèle** : une dizaine de secondes pour tous les flux.
- **Doublons regroupés** : quand la même information arrive par plusieurs flux (ex. Google News et un blog), elle n'apparaît qu'une fois avec la mention « also in … ».
- **Alerte sur les flux cassés** : un flux en erreur 3 relevés de suite est signalé « PERSISTENT » dans `tools/feeds_runs.log` → vérifier son adresse dans `tools/feeds.txt`.
- Non ajoutés : BCG (accès refusé), Deloitte et California Management Review (pas de flux), Stanford HAI (flux mal formé) ; BCG et Deloitte remontent par la recherche Google News sur les cabinets.

## 5. Où se trouve quoi

```
D:\Claude_Veille\
├── GUIDE.md                      ← ce guide
├── COMMANDES.md                  ← toutes les commandes
├── GUIDE_GRAPHE.md               ← lire la carte d'idées, la vue 3D, les groupes bleus et les trous
├── CLAUDE.md                     ← règles que Claude lit à chaque session
├── README.md                     ← présentation courte (anglais)
├── notes\                        ← LE CŒUR : les résultats de la veille
│   ├── 00_WATCH_PLAN.md          ← le protocole (il prime sur tout)
│   ├── 01_LEADS_MATRIX.md        ← signaux (SIG) + pistes (LEAD) + vérifications
│   ├── 01_PUBLICATIONS_MATRIX.md ← articles scientifiques (ART)
│   ├── 02_SEARCH_LOG.md          ← chaque requête (QRY) + tendances + bilan par cycle
│   ├── 03_SYNTHESIS_AND_LEADS.md ← LES IDÉES RETENUES : classement, pistes approfondies, ajouts datés (§ 7)
│   ├── 04_WATCH_STATE.md         ← OÙ ON EN EST (point de reprise)
│   ├── 05_IDEA_MAP.md            ← carte d'idées issue du graphe (+ trous structurels, § 10)
│   ├── 06_REUSE_GUIDE.md         ← réutiliser la matière (skill watch-library)
│   └── papers\ART-nnn.md         ← une fiche par article
├── sources\
│   ├── feeds\                    ← digests RSS en attente
│   │   └── screened\             ← digests déjà triés
│   ├── web\SIG-nnn.md            ← une fiche par signal technologique ou organisationnel
│   └── leads\LEAD-nnn.bib        ← références d'une piste (Research Rabbit / Litmaps)
├── graphify-out\                 ← graphe : graph.json, graph.html, graph3d.html (vue 2D/3D), GRAPH_REPORT.md
├── graph\                        ← graphe exporté pour Obsidian (graph.canvas)
├── tools\
│   ├── fetch_feeds.py            ← script RSS
│   ├── viz\                      ← vue 2D/3D (make_graph3d.py), trous structurels (gaps.py), bibliothèques locales (lib\)
│   ├── feeds.txt                 ← LISTE DES FLUX (à modifier pour ajouter un flux)
│   ├── run_feeds.bat             ← lanceur de la tâche de 21h
│   ├── feeds_runs.log            ← journal des lancements
│   ├── feeds_last_run.txt        ← détail du dernier lancement
│   └── .feeds_state.json         ← mémoire des éléments déjà vus (ne pas toucher)
├── methods\                      ← méthodes de référence (revue de littérature, etc.)
├── .claude\skills\               ← research-watch et graphify (le « cerveau » des commandes)
└── _archive\                     ← originaux en français du pack v3
```

`graphify-out\`, `graph\`, `03_SYNTHESIS_AND_LEADS.md` et `05_IDEA_MAP.md` n'existent qu'**après** les phases correspondantes.

---

## 6. Les identifiants et comment ils se relient

| ID | Ce que c'est | Où |
|---|---|---|
| `SIG-nnn` | **Signal** : une nouveauté technologique ou organisationnelle | Matrice des pistes (A) + `sources/web/` |
| `ART-nnn` | **Article** scientifique vérifié (DOI) | Matrice des publications + `notes/papers/` |
| `LEAD-nnn` | **Piste d'article** | Matrice des pistes (B, C) + `.bib` |
| `QRY-nnn` | **Requête** effectuée (traçabilité) | Journal de recherche |

```mermaid
flowchart LR
    Q["QRY<br/>requête"] -->|trouve| SIG["SIG<br/>signal"]
    Q -->|trouve| ART["ART<br/>article"]
    SIG -->|inspire| LEAD["LEAD<br/>piste d'article"]
    ART -->|appuie ou contredit| LEAD
    G["Graphe<br/>Graphify"] -->|révèle| LEAD
    LEAD -->|exporte| BIB[".bib<br/>Research Rabbit"]
```

Dans Obsidian, les identifiants sont des liens cliquables (`[[LEAD-001]]`) : un clic ouvre la fiche.

### La grille de tri (de 0 à 10)

| Note | Technologie | Organisations | Science |
|---|---|---|---|
| 9-10 | Capacité qui change l'organisation du travail, évaluée de façon indépendante | Usage documenté à grande échelle, ou régulation contraignante | Revue Q1, théorie nouvelle, en plein dans un axe |
| 7-8 | Version notable, projet open source adopté | Enquête ou cas avec méthode décrite | Bonne revue ou preprint utile |
| 5-6 | Amélioration mineure, démo sans évaluation | Cas d'éditeur, chiffres auto-déclarés | Sujet voisin |
| 0-4 | Correctif, rumeur, marketing | Communiqué, article générique | Hors sujet |

- **7 ou plus** : candidat vérifié.
- **5 à 6** : listé seulement.
- **Moins de 5** : écarté.

### Les niveaux de preuve
Pour chaque signal technologique, on distingue quatre niveaux, du plus faible au plus fort :
1. **annonce** (l'éditeur le dit) ;
2. **démonstration** ;
3. **évaluation indépendante** ;
4. **usage documenté**.

Une annonce d'éditeur prouve ce que l'éditeur affirme, **pas** un bénéfice pour l'organisation.

Abréviations dans les matrices : **NR** = non rapporté par la source, **NE** = non évaluable, **NA** = non applicable.

### Les six axes explorés
1. Décision et collaboration humain–IA
2. Autonomie, agents et coordination des processus
3. Gouvernance, contrôle, confiance et responsabilité
4. Travail, compétences et apprentissage
5. Stratégie, innovation et création de valeur
6. Adoption, intégration et transformation des systèmes d'information

---

## 7. Le graphe (Graphify) : le voir et l'interroger

**À quoi il sert :** il transforme les fiches (SIG, ART) en réseau de concepts. On y voit des groupes de concepts, des ponts inattendus entre technologie et science, et des trous (des lacunes de recherche possibles).

**Il n'existe qu'après `/research-watch ideas`.** Ensuite, trois façons de le voir :
1. **Page interactive** : double-clic sur `graphify-out\graph3d.html`. En haut, trois étapes : explorer les sujets, repérer un trou (avec son statut « déjà traité » ou « à examiner »), vérifier une piste. Au centre, la vue sujets (une bulle par sujet, trous en pointillé orange) ou la vue nœuds, en 2D ou en 3D. À droite, le détail de la sélection avec les fiches et le lien « Ouvrir dans Obsidian ». Tout est expliqué dans [[GUIDE_GRAPHE]].
2. **Obsidian** : `graph\graph.canvas`, ou `Ctrl+G` pour la vue graphe des notes.
3. **Rapport écrit** : `graphify-out\GRAPH_REPORT.md`.

**L'interroger sans token**, dans un terminal ouvert dans `D:\Claude_Veille` :
- `graphify query "question"`
- `graphify explain "concept"`
- `graphify path "concept A" "concept B"`

Les liens marqués **INFERRED** ou **AMBIGUOUS** sont des **hypothèses** à vérifier, jamais des preuves.

---

## 8. Tokens, coûts et effort

| Élément | Coût |
|---|---|
| Script RSS (21h) | **0 token** |
| `graphify query / explain / path` | **0 token** |
| `/research-watch status` | Très faible |
| `/research-watch collect` (1 lot) | Moyen : effort **medium** |
| `/research-watch ideas` (construction du graphe) | **Élevé** la première fois (de l'ordre de 0,7 à 1 million de tokens pour 150 à 250 fichiers), puis faible : seuls les fichiers nouveaux sont réanalysés |
| `/research-watch synthesize` | Élevé : effort **high** |

Tout passe par ton **abonnement Claude Code** : pas de facture à l'usage, mais un quota.

### Pour que Claude ne relise pas tout à chaque fois
- **Les fichiers sont la mémoire, pas la conversation.** Claude commence toujours par `04_WATCH_STATE.md`.
- Il **cherche** un identifiant au lieu d'ouvrir les grosses matrices, et confie les lectures longues à des sous-agents.
- **Une phase = une session.** Si une session devient longue, tape `/compact`, ou ouvre une nouvelle session et retape la même commande : la veille reprend depuis les fichiers.

---

## 9. Les règles à ne pas oublier

1. **Claude uniquement.** Aucun autre modèle, aucune API externe d'IA. Commandes interdites : `graphify label`, `graphify cluster-only` sans `--no-label`, et toute option `--backend` ou `--model`.
2. **Le protocole `00_WATCH_PLAN.md` prime** sur tout le reste.
3. **Rien sans source vérifiée :** un article sans DOI vérifié n'entre pas, et un élément de flux ou un post Reddit ou Hacker News n'est **jamais** une preuve.
4. **Observé ≠ interprété ≠ supposé.** On ne déduit pas l'adoption de la simple existence d'un outil.
5. **Fichiers en anglais**, réponses de Claude en français.
6. La veille **n'est pas limitée** au Maroc, à l'enseignement supérieur ni à ta thèse : elle explore large.

---

## 10. Je reviens après une pause : checklist

```mermaid
flowchart TD
    A["Je reviens sur le projet"] --> B["Ouvrir GUIDE.md<br/>(ce fichier)"]
    B --> C["Ouvrir tools/feeds_runs.log<br/>Le RSS a-t-il tourné ?"]
    C --> D["Ouvrir notes/04_WATCH_STATE.md<br/>Où en est la veille ?"]
    D --> E{"Que dit<br/>Next action ?"}
    E -- "not started / collect" --> F["/research-watch collect"]
    E -- "ideas" --> G["/research-watch ideas"]
    E -- "synthesize" --> H["Nouvelle session :<br/>/research-watch synthesize"]
    E -- "je ne sais pas" --> I["/research-watch status"]
```

Les étapes :
1. Lire ce guide (§ 1 et § 3 suffisent).
2. Vérifier `tools/feeds_runs.log` : les dernières lignes doivent dire `OK`.
3. Lire `notes/04_WATCH_STATE.md` : la ligne **Next action** dit quoi faire.
4. Ouvrir Claude Code **dans `D:\Claude_Veille`** et taper la commande indiquée.
5. En cas de doute : `/research-watch status`. Cette commande ne change rien.

---

## 11. Dépannage

| Problème | Solution |
|---|---|
| Aucune ligne récente dans `feeds_runs.log` | PowerShell : `Get-ScheduledTaskInfo -TaskName Claude_Veille_RSS`, puis `Start-ScheduledTask -TaskName Claude_Veille_RSS` pour lancer tout de suite |
| Un flux toujours en erreur plusieurs jours de suite | Son adresse a peut-être changé : corriger ou commenter (`#`) la ligne dans `tools/feeds.txt` |
| Reddit en erreur 429 | Normal de temps en temps (trop de requêtes) ; repris le lendemain |
| arXiv vide le week-end | Normal |
| `/research-watch` inconnu | Claude Code n'est pas ouvert dans `D:\Claude_Veille` |
| Conversation trop longue | `/compact`, ou nouvelle session + même commande |
| Une modification a tout cassé, ou un fichier a disparu | `python tools/versions.py list`, puis `restore N` vers la dernière version saine (§ 16) |
| Changer un thème Google News | Modifier la partie `q=` de l'adresse dans `tools/feeds.txt` |

---

## 12. La simulation (dossier séparé)

`D:\Claude_Veille_simulation` est une **copie de test** faite le 1er novembre 2026 avec un budget réduit (6 requêtes). Elle a servi à vérifier que toute la chaîne marche, et on la garde pour l'explorer. Elle contient :
- 3 signaux (SIG-001 à 003) ;
- 7 articles (ART-001 à 007) ;
- 4 pistes (LEAD-001 à 004, dont LEAD-004 « nested agency », trouvée grâce au graphe) ;
- un graphe de 43 nœuds et 90 liens (`graphify-out\graph.html`) ;
- un `.bib` pour Research Rabbit.

Ses résultats **ne sont pas** dans la vraie veille : le vrai premier cycle partira de zéro.

---

## 13. Pourquoi ces choix (historique des décisions)

| Date | Décision | Raison |
|---|---|---|
| 1 nov. 2026 | Abandon de Hermes, tout dans Claude Code | Choix de l'utilisateur ; architecture plus simple |
| 1 nov. 2026 | **Claude uniquement** | Qualité des réponses |
| 1 nov. 2026 | Graphify pour trouver des pistes | Il révèle les liens entre technologie, organisations et science |
| 1 nov. 2026 | Pas d'InfraNodus | Abonnement payant |
| 1 nov. 2026 | Research Rabbit et Litmaps via `.bib` | Ils ne peuvent pas être pilotés automatiquement ; OpenAlex fait le voisinage de citations |
| 1 nov. 2026 | Premier cycle limité à **1 lot** (24 requêtes) | Juger la qualité et la consommation avant d'aller plus loin (72 = plafond, pas objectif) |
| 1 nov. 2026 | RSS automatique à 21h, séparé de la veille | 0 token ; la veille réutilise les digests accumulés |
| 21 nov. 2026 | InfraNodus : idées reprises, pas installé | Rôle de passerelle (betweenness), influence des communautés et trous structurels recalculés localement (`tools/viz/gaps.py`), sans abonnement |
| 21 nov. 2026 | Vue 3D avec bibliothèques locales | Pas de connexion Internet nécessaire ; 2D = carte Graphify inchangée |
| 21 nov. 2026 | Gestion élargie à toutes les sciences de gestion | Demande de l'utilisateur : entrepreneuriat, finance, comptabilité, marketing, opérations ; rotation entre domaines dans les requêtes (plan v3.2) |
| 21 nov. 2026 | Synthèse tenue à jour automatiquement | Un seul fichier pour lire les idées retenues (`03`, § 7) |
| 13 nov. 2026 | Horizon : idées reprises, pas installé | Son tri exige une clé API payante ; on a repris les sources (Google News, Hacker News, Reddit, GitHub), la grille de notation, le dédoublonnage et les quotas |

---

## 14. État actuel (21 novembre 2026)

- **Cycle 1 terminé** : collecte (4 lots), carte d'idées, synthèse. Corpus : 36 signaux (SIG), 202 articles (ART), 101 requêtes (QRY), 19 pistes (LEAD) dont 16 actives.
- **Idées retenues** : `notes/03_SYNTHESIS_AND_LEADS.md`. Pistes approfondies : [[LEAD-014]], [[LEAD-004]], [[LEAD-018]], [[LEAD-002]], [[LEAD-013]] ; nouvelle piste [[LEAD-019]] issue des trous structurels.
- **Graphe** : 954 nœuds, 49 communautés ; vue `graphify-out\graph3d.html`.
- **RSS** : 85 flux depuis le 21 novembre (§ 4), dont la robotique et les skills d'agents.
- **Skills d'agents** : piste [[LEAD-020]] (à vérifier) et suivi hebdomadaire de leur usage par domaine (`sources/trends/SKILLS_TRACKER.md`).
- **Périmètre gestion élargi** (plan v3.2) : toutes les sciences de gestion — en plus de l'organisation, de la stratégie et des RH : entrepreneuriat, finance, comptabilité et gouvernance, marketing, opérations et logistique, toujours sous l'angle de l'IA et des SI.
- **À faire** : choisir la piste à mener en premier ; lancer les recherches Consensus de contre-preuves après le renouvellement du quota (1er décembre) ; lire les textes intégraux des articles clés.
- Le détail à jour est toujours dans `notes/04_WATCH_STATE.md`.

---

## 15. Préparer un article à partir de la veille

La veille ne rédige pas l'article à ta place : elle prépare le terrain (question, sources vérifiées, contre-preuves, données possibles) et Claude t'aide ensuite à chaque étape. Compter une piste = un article.

```mermaid
flowchart TD
    A["1. Choisir la piste<br/>03_SYNTHESIS § 3-4"] --> B["2. Vérifier qu'elle tient<br/>contre-preuves, prépublications"]
    B --> C["3. Dossier d'écriture<br/>/watch-library export LEAD-nnn"]
    C --> D["4. Carte des citations<br/>.bib → Zotero / Research Rabbit / Litmaps"]
    D --> E["5. Lire les textes intégraux<br/>PDF dans sources/"]
    E --> F["6. Revue de littérature<br/>/watch-library review"]
    F --> G["7. Concevoir l'étude<br/>théorie, données, méthode"]
    G --> H["8. Rédiger, puis choisir la revue"]
```

| Étape | Quoi faire | Ce que tu obtiens |
|---|---|---|
| **1. Choisir la piste** | Lire `notes/03_SYNTHESIS_AND_LEADS.md` § 3 (classement, critère par critère) et § 4 (pistes approfondies). Critères : l'écart avec la littérature, l'apport théorique, **les données que tu peux réellement obtenir seul**, le risque d'être devancé. | Une piste et sa question précise |
| **2. Vérifier qu'elle tient** | Demander à Claude : « cherche des contre-preuves pour LEAD-nnn » (Consensus, OpenAlex) ; `/watch-library refresh` pour savoir si des prépublications clés sont parues. | Écart confirmé ou piste à reformuler |
| **3. Dossier d'écriture** | `/watch-library export LEAD-nnn` | `sources/leads/LEAD-nnn_pack.md` : question, sources clés avec ce que chacune établit, convergences et contradictions, contre-preuves déjà cherchées, vérifications à faire ; et `LEAD-nnn.bib` (DOI vérifiés) |
| **4. Carte des citations** | Importer `LEAD-nnn.bib` dans Zotero (gestion des références) puis Research Rabbit ou Litmaps (carte de qui cite qui). Les articles que tu y trouves : les déposer dans `sources/`, ils seront triés comme les autres. | Les articles manquants autour de la piste |
| **5. Lire les textes intégraux** | Télécharger les PDF des 5 à 8 articles clés dans `sources/`, puis demander : « lis ART-nnn et complète sa fiche ». Claude ajoute les résultats précis avec la page, la section ou le tableau. | Des fiches fondées sur le texte, plus seulement sur le résumé |
| **6. Revue de littérature** | `/watch-library review "thème de la piste"` | `library/REVIEW_<thème>.md` : un brouillon organisé par mécanisme ou tension (pas article par article), chaque phrase avec son identifiant, et un paragraphe « Méthode » tiré du journal des requêtes |
| **7. Concevoir l'étude** | Repartir de la § 4 de la synthèse : mécanisme, niveau d'analyse, ancrages théoriques (management et SI), données accessibles, risques, ce qui invaliderait la piste. Demander à Claude de détailler le protocole (échantillon, variables, analyses) et ses limites. | Un protocole d'étude |
| **8. Rédiger et choisir la revue** | Plan classique : introduction (problème et écart), cadre théorique, méthode, résultats, discussion (apport, limites, implications). Claude peut rédiger une section à partir des fiches, toujours avec les identifiants ; c'est toi qui décides du contenu. Le choix de la revue vient **à la fin**, une fois l'apport précis. | Le manuscrit |

**Plusieurs articles à partir de la même veille.**
- **Un article empirique par piste approfondie** : chacune a sa question, ses données et sa méthode (§ 4 de la synthèse).
- **Une piste et son cas de contraste** : [[LEAD-004]] (artefacts de gouvernance) et [[LEAD-016]] (registres produits par l'agent) peuvent faire deux articles, ou un article avec un cas de contraste.
- **Un article conceptuel transversal** : les deux mécanismes communs à plusieurs pistes (« absorption » et « récits produits par l'acteur lui-même », § 2 de la synthèse) peuvent fonder un article théorique, à condition de les vérifier d'abord, car ce sont des hypothèses de la veille.
- **Un article de revue de littérature** : le journal des requêtes documente déjà la méthode de recherche (sources, requêtes, dates, nombres).

**Règles à garder en écrivant.**
- Ne jamais citer un article au-delà de ce que sa fiche dit avoir lu ; lire le texte intégral avant de citer un résultat précis.
- Ne jamais inventer une référence, un DOI ou un résultat ; vérifier chaque DOI (les `.bib` de la veille le sont).
- Écrire « peu étudié dans le périmètre exploré », jamais « aucune étude n'existe ».
- Distinguer ce que dit la source, ce qu'en concluent ses auteurs, et ta propre interprétation.

---

## 16. Versions et sauvegardes : revenir à n'importe quel état

**Ce qui est sauvegardé.** Tout le dossier : notes, fiches d'articles, sources, graphe, outils, guides, réglages du projet. Pas sauvegardés : `.versions/` lui-même, `versions_export/`, les fichiers temporaires et la mise en page d'Obsidian (`.obsidian/workspace*`).

**Quand.**
- Automatiquement à la fin de chaque réponse de Claude dans ce projet (réglage `.claude/settings.json`, événement « Stop »). Si rien n'a changé, aucune version n'est créée.
- À la main quand tu veux marquer une étape : `python tools/versions.py save "avant de changer de piste"`.

**Où.** Dans le dossier caché `.versions/` (un historique git privé et local ; rien n'est envoyé sur Internet). Un fichier identique d'une version à l'autre n'est stocké qu'une fois : la première version pèse environ 8 Mo, les suivantes quelques Ko à quelques centaines de Ko.

**Revenir en arrière.**

| Je veux… | Commande |
|---|---|
| voir les versions | `python tools/versions.py list` (ou `list 100` pour en voir plus) |
| savoir ce qu'une version a changé | `python tools/versions.py show 12` |
| regarder une ancienne version sans rien toucher | `python tools/versions.py export 12` → `versions_export/12-<date>.zip` |
| remettre un seul fichier | `python tools/versions.py restore 12 notes/03_SYNTHESIS_AND_LEADS.md` |
| remettre tout le dossier | `python tools/versions.py restore 12` |

Une restauration ne détruit rien : l'état d'avant est d'abord enregistré comme nouvelle version (le numéro est affiché), et l'état restauré devient lui aussi une version. Pour annuler une restauration, il suffit de restaurer la version d'avant. On peut aussi demander à Claude : « reviens à la version d'hier soir » ou « remets la synthèse comme ce matin ».

**Limite.** Ce sont des copies sur le même disque `D:`. Si le disque tombe en panne, elles disparaissent avec lui : copier de temps en temps un `export` (ou tout le dossier) sur une clé USB ou un cloud reste prudent.

