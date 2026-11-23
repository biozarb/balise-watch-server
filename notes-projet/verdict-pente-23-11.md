# Verdict de pente — 23/11/2026

## 11:29 — Balise Watch (routine) : TROIS RECORDS ABSOLUS en une nuit (durée, bloc hors étapes, 57014), et KAN-5 passe à 4/3

✅ **La nuit du 22 au 23/11 a tourné et elle est entièrement mesurée** :
`lancement=timer`, `result=success`, `exec_status=0`. Registre, timer, contrôle
verbeux, journal de la notation, garde-fou R2, Jira : **tout a été lu, et trois
commentaires délibérés sont partis.**

⛔ **TROIS RECORDS ABSOLUS, tous les trois VÉRIFIÉS sur le registre** (116
relevés, 95 comparables `timer`+`success`) et non repris d'une note :

1. ⛔ **`duree_s` = 5 850 s** — **la plus longue nuit jamais relevée**, +679 s
   en une nuit. Précédent : 5 482 s (21/11).
2. ⛔ **Bloc hors étapes = 2 842,6 s** — **le plus haut du registre**, et
   **77,9 % de la hausse du jour s'y trouve**. Précédent : 2 583,4 s (21/11).
   **Les cinq plus hauts datent tous de novembre.**
3. ⛔ **`n_57014` = 22** — **le record absolu, le DOUBLE du précédent** (12 le
   21/11). **Les vingt-deux sont des `rpc/bw_character_avance`, ZÉRO dans le
   bloc purge.**

⛔ **Et une quatrième grandeur au plus bas** : **marge à 27,78 % du garde**, **la
plus basse de 66 nuits à garde égal** (précédent 32,32 % le 21/11).

✅ **La purge est propre pour la 4ᵉ nuit d'affilée** ⇒ **KAN-5 passe à 4/3 : le
seuil est dépassé, et la décision appartient à Yann.** Voir §6 et §10.

✅ **TROIS COMMENTAIRES DÉLIBÉRÉS POSTÉS ET VÉRIFIÉS** : KAN-3 (46), KAN-4 (64),
KAN-5 (47). **Aucun ticket créé, fermé, rouvert ni transité.**

⚠️ **Une correction de la note d'hier** : le gain de **−8,5 %** des témoins du
mélange au 21/11 **n'est PAS expliqué par la journée venteuse**, contrairement à
ce que j'écrivais le 22/11. Voir §9.

---

### 1. Ce qui s'est passé, dans l'ordre

| | |
|---|---|
| tir **prévu** | 23/11 **07:04:05 UTC** |
| tir **réel** | 23/11 **10:29:48 UTC** ⇒ ⛔ **3 h 25 de retard** |
| étape 0 (deux dépôts, notes, README) | 11:30 CET, **complète** |
| SSH vers le VPS | ✅ **OK du premier coup**, 9ᵉ matin ⇒ le geste du 14/11 (`ssh-add --apple-use-keychain`) **tient** |
| les cinq lectures de l'étape 1 | ✅ **toutes faites** |
| garde-fou R2, états de services, variables du `.env` | ✅ **lus** |
| vérification des records sur le registre | ✅ **faite par calcul**, pas reprise des notes |
| pont vers le Mac | ✅ **tenu de bout en bout**, aucune coupure |
| écritures Jira | ✅ **3 commentaires**, vérifiés par GET avant ET après |

ⓘ **Étape 0 : aucun commit du jour dans aucun des deux dépôts**, et **aucune
note du 23/11** ni sur le disque ni dans le projet. **Pas de collision : cette
session est la première du jour.** Dernier commit du dépôt serveur : `8a140ad`
(note du 22/11 + rattrapage des miroirs 18/11, 17/11, 26/10).

ⓘ **Le pont a tenu, et le tir était diurne (11:29 CET)** — troisième point qui
conforte sans le démontrer l'hypothèse du 21/11 : **un tir tardif mais diurne ne
casse rien, un tir nocturne casse le pont.**

---

### 2. ⛔ LA DURÉE — RECORD ABSOLU, et le mouvement est ENCORE DEHORS

| | 21/11 | 22/11 | **23/11** | Δ (22→23) |
|---|---|---|---|---|
| `duree_s` | 5 482 | 5 171 | ⛔ **5 850** | ⛔ **+679 s** |
| `cpu_s` | 4 033,8 | 3 894,5 | **4 114,2** | **+219,7 s** |
| `marge_s` | 2 618 | 2 929 | **2 250** | **−679 s** |
| marge / garde (8 100 s) | 32,32 % | 36,16 % | ⛔ **27,78 %** | ⛔ **−8,38 pt** |

#### ✅ LES DEUX RECORDS SONT VÉRIFIÉS PAR CALCUL SUR LE REGISTRE

**Les six plus longues nuits** (`timer` + `success`) :

| | jour | `duree_s` |
|---|---|---|
| **1** | ⛔ **23/11** | ⛔ **5 850** |
| 2 | 21/11 | 5 482 |
| 3 | 10/10 | 5 318 |
| 4 | 23/10 | 5 300 |
| 5 | 18/11 | 5 297 |
| 6 | 28/09 | 5 295 |

**Les six plus basses marges à garde égal** (66 nuits à `garde_s = 8 100 s`) :

| | jour | marge / garde |
|---|---|---|
| **1** | ⛔ **23/11** | ⛔ **27,78 %** |
| 2 | 21/11 | 32,32 % |
| 3 | 10/10 | 34,35 % |
| 4 | 23/10 | 34,57 % |
| 5 | 18/11 | 34,60 % |
| 6 | 28/09 | 34,63 % |

⚠️ **La règle du 22/11 est appliquée telle quelle** : la comparaison des marges
n'a de sens **qu'à garde égal**. Le garde a changé trois fois
(2 400 → 3 900 → 5 400 → 8 100 s), et sur **tout** le registre il y a plus bas
(5,87 % le 09/09, à garde 3 900 s). **Ce record est celui des 66 nuits à
8 100 s, et il s'écrit ainsi.**

#### Répartition par étape (s)

| étape | 21/11 | 22/11 | **23/11** | Δ |
|---|---|---|---|---|
| `glissant` | 987,6 | 952,5 | **997,0** | **+44,5** |
| `regime` | 1 546,8 | 1 513,5 | **1 583,5** | **+70,0** |
| `rejeu` | 76,5 | 75,1 | **76,6** | +1,5 |
| `stabilite` | 287,7 | 316,2 | **350,3** | **+34,1** |
| **total étapes** | 2 898,6 | 2 857,3 | **3 007,4** | **+150,1** |
| ⛔ **hors étapes** | 2 583,4 | 2 313,7 | ⛔ **2 842,6** | ⛔ **+528,9** |

**Les six plus hauts blocs hors étapes du registre** (vérifiés) :

| | jour | hors étapes |
|---|---|---|
| **1** | ⛔ **23/11** | ⛔ **2 842,6** |
| 2 | 21/11 | 2 583,4 |
| 3 | 23/10 | 2 361,5 |
| 4 | 18/11 | 2 340,6 |
| 5 | 14/11 | 2 338,3 |
| 6 | 22/11 | 2 313,7 |

- ⇒ ⛔ **77,9 % de la hausse est HORS DES ÉTAPES** (528,9 s sur 679).
  **HUITIÈME FOIS EN TREIZE JOURS** que la réponse est dehors.
- ⛔ **Cinq des cinq plus hauts datent de novembre** (contre quatre des cinq
  hier). **C'est le fait de fond, et il ne dépend plus d'une seule nuit :
  le bloc hors étapes a changé de niveau en novembre.**
- ⛔ **Ce bloc n'est PAS instrumenté** (publication, Murphy, événements,
  pression, duels, purge). ⇒ **Demande reconduite : des jalons de temps dans
  `run.sh`.** C'est une **écriture**, donc c'est Yann. **Et c'est maintenant la
  demande la plus coûteuse du dossier** : la grandeur qui bat tous ses records
  est précisément celle qu'on ne peut pas décomposer.

#### Calcul ou attente : MIXTE, à majorité d'ATTENTE

- `cpu_s` rend **+219,7 s sur +679**, soit **32,4 %**. Les **459,3 s restantes
  (67,6 %) sont de l'attente.**
- ✅ **Et `cpu_s` = 4 114,2 n'est PAS un record** : 4 257,9 (08/10), 4 244,9
  (07/10), 4 237,7 (10/10), 4 199,7 (16/11), 4 199,5 (09/10), 4 185,2 (29/09).
  ⇒ ⚠️ **Le calcul reste dans sa bande habituelle ; c'est l'attente qui
  s'ajoute.** **C'est un fait neuf par rapport au 06 et au 07/10**, où la hausse
  était du calcul.
- ⚠️ **Une nuit ne fait pas une pente**, et la série reste heurtée :
  +11, +492, −311, **+679**. ⛔ **Mais la durée n'est jamais revenue au niveau du
  20/11 (4 990 s) : +860 s en trois nuits.**

#### Ce qu'en dit le contrôle — et pourquoi il se tait, pour la troisième fois

```
ⓘ 116 relevé(s), 95 comparable(s) ; durée : 10 points, pente -306 s/nuit ;
  mémoire : 10 points, pente -16 Mo/nuit ; horizon 30 j ; seuil 2800 Mo
ⓘ rien à dire : pente plate/négative, ou échéance hors horizon
```

⛔ **Le lendemain d'un +679 s, la pente affichée est −306 s/nuit — le chiffre
EXACT d'hier, inchangé au s près.** ⇒ ⛔ **TROISIÈME DÉMONSTRATION CONSÉCUTIVE
de l'angle mort du 25ᵉ centile des différences.** Il ignore par construction les
deux plus grosses hausses, et n'a vu ni le +153 s du 01/10, ni le +336 s du
06/10, ni le +70 s du 07/10, ni le +492 s du 21/11, **ni le +679 s de cette
nuit.** ⇒ ⚠️ **Trois des quatre plus grosses hausses du registre sont invisibles
pour l'indicateur qui décide s'il faut parler.** Ce n'est plus un angle mort,
c'est un biais systématique.

✅ **Le garde-fou « un commentaire par jour et par motif » n'a donc pas été
sollicité** (le contrôle n'a rien envoyé), et **la routine avait la place du jour
sur les trois motifs. Elle l'a prise** — voir §10.

⛔ `proposition()` **ne formule rien** (« pente plate/négative »), donc **aucune
remontée du chien de garde n'est proposée**, et ce geste reste celui de Yann.
⚠️ **Il reste 2 250 s avant le garde. C'est la première fois que ce chiffre
descend sous 2 500 s.**

---

### 3. Mémoire — le jalon ne bouge pas, le swap RECULE franchement, et l'ordre des jalons se défait

| | 20/11 | 21/11 | 22/11 | **23/11** |
|---|---|---|---|---|
| `jalon_max_mo` | 3 399 | 3 410 | 3 410 | **3 406** |
| porteur | fenêtre rejouée | fenêtre rejouée | fenêtre rejouée | **fenêtre rejouée** |
| `mem_peak_mo` | 3 607,2 | 3 604,9 | 3 625,4 | **3 605,2** |
| `swap_peak_mo` | 2 279,1 | 2 072,3 | 2 344,6 | **2 000,0** |
| `swap_out_pages` | 2 349 055 | 2 460 833 | 2 482 470 | **2 204 966** |
| `balise_jours_rejeu` | 2 015 180 | 2 015 513 | 2 014 267 | **2 012 508** |

- **Jalon 3 406 Mo, −4 Mo** = **+606 au-dessus du seuil de 2 800.** Porteur
  inchangé : **l'oubli de la fenêtre rejouée**.
- ✅ **`swap_peak_mo` RECULE de −344,6 Mo** (2 344,6 → 2 000,0) **et
  `swap_out_pages` recule aussi** (−277 504). ⇒ **Les deux mesures sont
  d'accord, dans le bon sens cette fois.** ⚠️ **Mais 2 000 Mo n'est PAS
  approximativement zéro**, et la série fait des allers-retours de ±300 Mo :
  2 279 → 2 072 → 2 345 → 2 000. **Une nuit ne fait pas une pente.**
- ✅ **`mem_peak_mo` = 3 605,2 Mo redescend** de −20,2.
- ⛔ **LE « FAIT NEUF » D'HIER EST DÉJÀ DÉFAIT.** Le 22/11, le **score par
  régime (2 983 Mo) dépassait le rejeu d'archive (2 943 Mo)** et la note le
  signalait comme un fait neuf **en précisant qu'une nuit ne fait pas une
  pente**. Cette nuit **l'ordre est revenu** : rejeu d'archive **2 984**, score
  par régime **2 841**. Série du score par régime : **2 777** (20/11) · **2 860**
  (21/11) · **2 983** (22/11) · **2 841** (23/11). ⇒ ✅ **Des bonds de ±120 Mo
  sans direction. La prudence d'hier était la bonne, et je la confirme en la
  démentant comme fait.**
- Les trois jalons franchis cette nuit : rejeu d'archive **2 984**, score par
  régime **2 841**, oubli de la fenêtre rejouée **3 406**.
- ⓘ La pente mémoire du contrôle est **−16 Mo/nuit** sur 10 points : **plate ou
  négative**, donc **aucune échéance de franchissement** à annoncer.

#### ✅ AUCUN RECORD MÉMOIRE CETTE NUIT — vérifié, et c'est une vérification, pas un démenti

- **Les six plus hauts `jalon_max_mo`** : 3 510 (21/09), 3 452 (25/10), 3 444
  (12/10), 3 433 (20/09), 3 429 (08/10), 3 424 (21/10). ⇒ **3 406 Mo n'entre
  même pas dans les six.**
- **`swap_out_pages`** : record **2 918 498 le 15/10**, puis 2 851 116 (20/09),
  2 756 422 (20/10). ⇒ **2 204 966 est loin derrière.**

#### Coût par ligne rejouée — 4ᵉ nuit au-dessus de la bande, et la mesure est devenue PLATE

`jalon_max_mo × 1 048 576 / balise_jours_rejeu`, en octets :

| 18/11 | 19/11 | 20/11 | 21/11 | 22/11 | **23/11** |
|---|---|---|---|---|---|
| 1 722,4 | 1 658,7 | 1 768,6 | 1 774,1 | 1 775,2 | **1 774,9** |

- **Quatrième nuit consécutive au-dessus de 1 744,4 o**, le haut de bande
  **d'octobre-novembre**.
- ✅ **La mesure est désormais PLATE** : **−0,3 o** cette nuit après **+1,1 o**
  la veille. ⇒ ⛔ **Ce n'est pas une pente, c'est un PALIER.** Trois nuits à
  1 774–1 775 o. **Et c'est une information : la dérive annoncée début novembre
  s'est arrêtée à ce niveau au lieu de continuer.**
- ✅ **La fenêtre n'explique rien** : −1 759 lignes cette nuit, **−0,46 % en onze
  nuits** (2 021 768 le 18/11 → 2 012 508). **C'est bien le coût unitaire.**
- ✅ **LA CORRECTION DU 22/11 EST REVÉRIFIÉE PAR CALCUL ce matin** (et non
  reprise) : sur les nuits à fenêtre > 1,5 M lignes, les plus hauts coûts sont
  **2 174,2 o (15/09)**, 2 120,8 (17/09), 2 094,3 (18/09), 1 993,8 (20/09),
  1 979,8 (21/09), 1 865,5 (22/09). ⇒ **1 774,9 o reste SOUS le niveau de
  septembre.** **Toute bande doit dire sur quelle période elle porte** — leçon
  du 11/11, corrigée le 22/11, tenue aujourd'hui.
- ⛔ **Toujours rien déployé côté mémoire depuis `af25efb` (21/09) : 63 jours.**
  Le remède reste la **ligne en tuple** (§2.6 de l'enquête, ≈ −1 030 o/ligne),
  après la mesure `tuple` vs `namedtuple` à la sonde. L'élagage de `units` avait
  échoué (−124 Mo au lieu de −1 500) : **les gains sont dans la structure.**

---

### 4. `regime` — une HAUSSE après trois baisses, le critère reste à 1/2

Coût par ligne de `regime` (`etapes_s.regime / lignes_regime × 1000`, en ms) :

| 18/11 | 19/11 | 20/11 | 21/11 | 22/11 | **23/11** |
|---|---|---|---|---|---|
| 10,740 | 11,311 | 11,135 | 11,075 | 10,858 | **11,458** |

⇒ ⛔ **+0,600 ms, la hausse la plus franche de la série, et elle arrive APRÈS
TROIS BAISSES.** Le critère unique arbitré le 07/10 exige **deux hausses qui
s'additionnent** : **une seule hausse ne le remplit pas.** ⇒ **Compteur à 1/2.**

⚠️ **Donc rien n'est créé, et c'est le critère qui le dit, pas moi.**
⚠️ **Mais le compteur est armé** : si `regime` remonte demain, le critère sera
**rempli**, et la question devra être reposée à Yann comme elle l'a été le 16/11.
ⓘ **Rappel de ce qui s'est passé la dernière fois** : le critère a été rempli le
16/11, **rien n'a été créé**, et **trois nuits plus tard il ne l'était plus** —
un motif ouvert ce jour-là serait aujourd'hui sans objet. **La décision de ne
rien créer seul a été payante une fois ; cela ne garantit pas qu'elle le soit
toujours.**
ⓘ La question de **reformuler** le critère (un niveau en plus de la dérivée ?)
reste ouverte — c'est à Yann.

---

### 5. ⛔ `glissant` — la quasi-clôture annoncée hier est DÉMENTIE

`etapes_s.glissant / lignes_glissant × 1000`, en ms :

| 16/11 | 17/11 | 18/11 | 19/11 | 20/11 | 21/11 | 22/11 | **23/11** |
|---|---|---|---|---|---|---|---|
| 101,09 | 95,98 | 97,62 | 93,17 | 92,61 | 96,14 | 92,73 | **97,18** |

La note du 18/11 posait trois issues **sans trou** : sous 92,0 ⇒ clos ; 92,0 à
97,999 ⇒ palier haut ; ≥ 98,0 ⇒ à instruire.

- ⇒ **97,18 ms tombe dans la bande du milieu : palier haut**, **cinquième** nuit
  mesurée dedans.
- ⛔ **CORRECTION DE LA NOTE DU 22/11** : elle relevait qu'« il ne manque que
  0,73 ms pour clore l'épisode » et que c'était « le deuxième passage sous 93 ms
  en trois nuits ». **La nuit suivante repart de +4,45 ms dans l'autre sens.**
  ⇒ ✅ **La note avait pris soin de ne PAS l'annoncer comme une clôture
  imminente, en invoquant les allers-retours de ±3,5 ms. Cette réserve était
  exactement justifiée, et l'écart réel a été de +4,45 ms.**
- ⓘ `lignes_glissant` = **10 259, soit −13** : la hausse de 4,45 ms est
  **entièrement** une hausse de temps, pas un effet de volume.
- ⛔ **L'épisode n'est pas clos** (il faudrait < 92,0), **et il n'est pas non
  plus à instruire** (il faudrait ≥ 98,0 ; il manque 0,82 ms). Motif
  `bw-glissant-sensibilite` **demandé et non créé** — c'est Yann.
- ⚠️ **Six semaines dans la même bande sans que le critère tranche d'un côté ou
  de l'autre** : c'est peut-être la bande qu'il faut revoir, et c'est une
  question pour Yann.

---

### 6. ✅ La purge est PROPRE — compteur de KAN-5 à 4/3 — mais `rpc/bw_character_avance` DOUBLE son record

| 19/11 | 20/11 | 21/11 | 22/11 | **23/11** |
|---|---|---|---|---|
| 1 | 0 | 12 | 11 | ⛔ **22** |

✅ **LE TRI A ÉTÉ FAIT (correction de méthode du 10/11, 6ᵉ service) : les
VINGT-DEUX `57014` sont des `rpc/bw_character_avance`, ZÉRO est dans le bloc
purge.** Vingt-deux lignes entre **05:23:03 et 05:33:07 CET**, en huit grappes de
reprises `1/3`, `2/3`, `3/3` et `4/3`.

✅ **Le bloc purge est propre, pleinement et sans réserve :**

```
06:37:34 CET  → purge model_score_zone : 155652 ligne(s) effacée(s) en 8 tranche(s)
06:37:34 CET  ⓘ purge model_character : rien avant le 2027-02-04
              (première écriture 2026-08-08, rétention 180 j) — aucune requête lancée.
```

- **Aucune tranche en échec** (aucun `?as_of=eq.J&regime=eq.R` en HTTP 500),
  **aucun avertissement de sonde**, **aucun « des lignes RESTENT »**, et
  **155 652 lignes effacées en 8 tranches** avec un N parfaitement lisible.
- ⓘ **L'absence de sonde qui bronche renforce la lecture** — **sans que j'en
  conclue que rien ne reste** (seul un `select as_of, count(*)` joué par Yann le
  dirait).
- ⚠️ **Le volume effacé suit le volume de la journée purgée** (152 000 à
  156 000) : **il monte et descend sans rien signifier.**

#### ⛔ LE COMPTEUR — 4/3, LE SEUIL EST DÉPASSÉ, ET LA DÉCISION EST À YANN

Dernier compteur **inscrit dans le ticket** : **3/3 le 22/11**.

| nuit | verdict | pourquoi |
|---|---|---|
| **19/11** | ⚠️ **NON OBSERVÉE** | pont coupé ce matin-là ; `n_57014 = 1` au registre mais **provenance inconnue**. **Ni propre ni sale.** Cette nuit **précède** la série, elle ne la coupe pas. |
| **20/11** | ✅ **propre** | `n_57014 = 0` sur toute la nuit ⇒ nécessairement zéro dans le bloc |
| **21/11** | ✅ **propre** | 155 466 lignes / 8 tranches, les 12 × 57014 tous `rpc` |
| **22/11** | ✅ **propre** | 155 685 lignes / 8 tranches, les 11 × 57014 tous `rpc` |
| **23/11** | ✅ **propre** | 155 652 lignes / 8 tranches, les 22 × 57014 tous `rpc` |

⇒ ⛔ **QUATRE NUITS CONSÉCUTIVES PROPRES au sens du critère écrit dans le sujet
du ticket. COMPTEUR = 4/3, SEUIL DÉPASSÉ DEPUIS HIER.**

⛔ **Je n'ai PAS fermé le ticket**, et c'est délibéré : la consigne demande
l'accord de Yann. **La question est posée pour la 14ᵉ fois, et elle n'est plus
technique du tout — KAN-5 attend une décision, pas une mesure.**
ⓘ **Les deux points de lecture encore ouverts NE SE POSENT PAS cette nuit** (ni
sonde qui bronche, ni tranche rejouée) : une sonde en échec compte-t-elle ? une
tranche rattrapée compte-t-elle ? **À trancher pour les nuits futures.**
ⓘ Troisième lecture, pour mémoire : au critère **strict** (tout 57014 de la nuit
remet à zéro), le compteur est à **0/3** — mais ce n'est pas le critère écrit.

#### ⛔ CE QUI EST INQUIÉTANT N'EST PAS LA PURGE — et le signal a DOUBLÉ

**Les huit plus hauts `n_57014` du registre** (vérifiés par calcul) :

| | jour | `n_57014` |
|---|---|---|
| **1** | ⛔ **23/11** | ⛔ **22** |
| 2 | 21/11 | 12 |
| 3 | 22/11 | 11 |
| 4 | 14/09 | 9 |
| 5 | 17/09 | 8 |
| 6 | 10/09 | 7 |
| 7 | 13/09 | 6 |
| 8 | 12/09 | 5 |

- ⛔ **Trois nuits de suite au-dessus de tout ce qui précède, et un DOUBLEMENT en
  une nuit.** Le niveau de septembre plafonnait à 9.
- ⛔ **QUATRE LOTS DE 2000 SONT TOMBÉS** et ont dû être coupés en deux
  (1000 + 1000) puis rejoués, à **05:24:02, 05:25:56, 05:30:28 et 05:32:24 CET**.
- ✅ **Aucune perte de données** : `model_character : 467 751 accumulateurs
  avancés sur 467 751 envoyés`. **Le travail a fini par passer**, au prix de
  reprises que le journal porte en « reprise **4/3** », **au-delà des trois
  annoncées** — ⓘ détail de lecture relevé, non instruit.
- ⛔ **Ce n'est pas la purge**, mais c'est exactement le symptôme « base sous
  tension » que `diagnostic_base_sous_tension_2026-09-29.sql` devait instruire —
  **56ᵉ jour d'attente, et le signal a doublé pendant cette attente.**
- ⇒ ⚠️ **Si la fermeture de KAN-5 est décidée, ce point mérite SON PROPRE motif
  plutôt que de disparaître avec lui** — et c'est une question pour Yann, pas une
  création de ma part.

#### Lignes traitées — le découplage temps / volume, une fois de plus

| | 21/11 | 22/11 | **23/11** | Δ |
|---|---|---|---|---|
| `lignes_daily` | 67 077 | 67 187 | **66 849** | −338 |
| `lignes_glissant` | 10 272 | 10 272 | **10 259** | −13 |
| `lignes_regime` | 139 667 | 139 385 | **138 200** | −1 185 |
| `lignes_score_zone` | 149 939 | 149 657 | **148 459** | −1 198 |

⇒ ⛔ **La durée monte de 13,1 % pendant que LES QUATRE compteurs BAISSENT de
0,1 à 0,9 %.** **Découplage complet. Le volume n'explique ni la hausse d'hier,
ni la baisse d'avant-hier, ni la hausse record de cette nuit.**

---

### 7. ⛔ R2 — PLUS HAUT DE LA SÉRIE à 111,6 %, 13ᵉ échec consécutif

```
│ total compte   :   11.157 Go   (111.6 % du palier 10 Go)
│ objets         :     8763
│ pente mesurée  :   -0.068 Go/mois  (somme des préfixes, 25e centile)
│ seuil d'alerte :     12.0 Go  · seuil d'arrêt chaîne 6 Go
│ couverture     : complète (tous les buckets du compte)
⚠️  palier gratuit DÉPASSÉ : 11.16 Go sur 10 Go — R2 facture déjà
run garde-fou-r2 en ÉCHEC (code 1, 5s) — 13 consécutif(s)
```

- ⛔ **`bw-garde-fou-r2.service` est en `failed` (`Result=exit-code`,
  `ExecMainStatus=1`, `NRestarts=0`), 13ᵉ échec consécutif.** **L'échec EST le
  message** (code 1 = palier dépassé), pas une panne du garde-fou.
- ⛔ **11,157 Go, soit +0,412 Go en une nuit** (10,745 hier), et **8 763 objets**
  (+66). **C'est le point le plus haut de la série.**
- ✅ **La correction du 22/11 tient et se renforce** : la trajectoire **n'est pas
  monotone, elle OSCILLE** — 108,3 % (11/11) · 107,6 % (12/11) · 111,0 %
  (21/11) · 107,5 % (22/11) · **111,6 % (23/11)**. ⇒ ⛔ **Mais elle oscille
  ENTIÈREMENT AU-DESSUS du palier : treize nuits de facturation.** **Le fait
  n'est pas la pente, c'est le NIVEAU.**
- ⚠️ **Le seuil d'alerte interne (12,0 Go) n'est pas atteint** : il reste
  **0,84 Go**, contre 1,26 hier. ⇒ **On s'en rapproche, mais rien n'est urgent au
  sens du garde-fou — la facturation, elle, continue.**

**Les deux préfixes qui comptent :**

| préfixe | 12/11 | 21/11 | 22/11 | **23/11** | pente |
|---|---|---|---|---|---|
| `agrume/grille` | 5,323 Go / 766 obj. | 5,323 / 766 | 5,323 / 766 | **5,323 Go / 766 obj.** | −0,001 Go/mois |
| `agrume/pi` | 2,184 / 4 483 | 2,184 / 4 959 | 2,205 / 5 007 | ⛔ **2,225 Go / 5 055 obj.** | ⛔ **+0,586 Go/mois** |

- ✅ **`agrume/grille` : 5,323 Go et 766 objets — le chiffre EXACT des 08, 09,
  11, 12, 21 et 22/11. Stable au Mo et à l'objet près depuis au moins douze
  nuits.** La prédiction du 11/11 tient.
- ⛔ **`agrume/pi` : 5 055 objets, +48 en une nuit — exactement le même pas
  qu'hier — et TOUJOURS pas un seul recul** (40ᵉ nuit). Il pèse **+0,586 Go/mois
  à lui seul** pendant que la pente totale affiche **−0,068**. ⇒ **L'illusion du
  25ᵉ centile est intacte, et c'est le même mécanisme qu'au §2 pour la durée :
  le même indicateur rend invisibles les deux seules dérives du dossier.**
- ⓘ **Le mouvement du total vient d'ailleurs** : `arome/rafale`
  (−0,399 Go/mois), `arome/sol` (−0,316), `arome/alt` (−0,092),
  `agrume/colonnes` (−0,071) — **c'est de la rétention qui s'applique, pas un
  assainissement** ; et à la hausse `model-verif:fcst/2026` (+0,085),
  `fcstreduit/2026` (+0,062).
- ⓘ Répartition par seau : `balise-watch-grids` **9,991 Go / 7 202 obj.** ·
  `model-verif` **1,162 Go / 1 348 obj.** · `balise-watch-packs` 0,005 Go /
  213 obj.
- ⓘ **Les quatre coches « tout est réclamé »** (`agrume/grille` 766/766,
  `agrume/pi/grille` 19/19, `agrume/pi/rafraichissement` 28/28, `agrume/piaf`
  11/11) **ne prouvent rien sur la complétude** : le 10/11 affichait 652/652 et
  le 11/11 766/766 pour le même préfixe. **Leçon conservée.**
- ⓘ Coût de l'audit : 12 opérations classe A (0,04 % du palier) + 4 classe B.
- ⛔ **Le sort d'`agrume/pi` et d'`agrume/grille` reste la question la plus chère
  du dossier, et la seule qui coûte de l'argent.**

---

### 8. ✅ Le webhook `--ipv4` confirmé une 9ᵉ fois

**Une alerte réelle est partie, par les deux canaux :**

```
2026-11-23T05:37:52Z ⓘ push parti (webhook, HTTP 200)     ← alerte garde-fou R2
  msmtp … host=smtp.gmail.com … mailsize=2808 … smtpstatus=250 … exitcode=EX_OK
```

- ✅ **Un push HTTP 200 et un mail 250. ZÉRO 429 de ntfy sur 96 h.** Le correctif
  `--ipv4` du 07/10 est **confirmé une 9ᵉ fois.** Notre trafic reste de l'ordre
  de 2 à 7 messages/jour : **aucun runner ne s'emballe.**
- ⓘ **Un seul cri cette nuit, et c'est normal** : le garde-fou R2 a crié, la
  position **n'avait pas de front** (§9).
- ⚠️ **Les 429 que porte le journal sont ceux de l'API AROME-PI**
  (`run-ingest-pi.sh`, `run-ingest-pi-rafale.sh` : 2 × 429 sur 310 requêtes à
  04:42, 2 × 429 à 08:42) : **ils n'ont rien à voir avec ntfy.** Leçon
  conservée, 3ᵉ service.
- ⛔ **Garde-fou des deux jetons NON SOLLICITÉ, et je l'écris plutôt que de
  compter une confirmation qui n'a pas eu lieu** : le contrôle s'est tu, donc il
  ne pouvait pas y avoir de double commentaire. ⓘ En revanche **les trois
  commentaires de la routine sont passés par `bw_jira_commenter`, qui ne touche
  pas au jeton du jour** : **le contrôle de demain 07:30 reste libre de parler.**
- ⛔ **`BW_DISCORD_WEBHOOK_URL` : ABSENTE, mesurée ce matin** (longueur 0 ; nom
  seul, jamais la valeur) ⇒ **73ᵉ jour.** ⓘ À ne pas confondre avec
  `bw-discord-bridge.service`, qui est **actif** — c'est le pont Discord→Jira
  des forums, pas le canal de push. Yann a un script prêt sur le Mac
  (`~/installer-webhook-discord.sh`) qu'il lance lui-même.
- ⓘ Les trois variables Jira sont présentes, longueurs inchangées : URL **33**,
  mail **17**, jeton **192** caractères. **Aucune valeur lue.**

---

### 9. Position, témoins du mélange, recalcul, Murphy

#### ✅ POSITION — les SIX MÊMES, donc pas de front, donc pas de cri (24ᵉ vérification)

```
⛔ position : 17 balise(s) divergent du gel (10 j lus), dont 6 CONFIRMÉE(S) (≥ 10 j)
   ⛔ pioupiou:1334          37 911 m · 10 j · nœud CHANGE · profil CHANGE · CVL JABALCON WEST 1462m
   ⛔ infoclimat:STATIC0491    1 159 m · 10 j · nœud CHANGE · infoclimat STATIC0491
   ⛔ pioupiou:175             1 031 m · 10 j · nœud CHANGE · Col de la Core
   ⛔ pioupiou:1595              746 m · 10 j · nœud CHANGE · profil CHANGE · Petit Mont-Rond 1 535m
   ⛔ pioupiou:2189              466 m · 10 j · nœud CHANGE · Windbird 2189
   ⛔ mf:05170001                330 m · 10 j · nœud CHANGE · mf 05170001
```

- ✅ **Les six confirmées sont EXACTEMENT celles d'hier, aux mêmes distances au
  mètre près.** **Aucune nouvelle, aucune sortie.**
- ✅ **Et AUCUN cri n'est parti** (le seul push de la nuit est celui du garde-fou
  R2, §8). ⇒ ✅ **Le comportement « à FRONT, pas à état » est confirmé une 24ᵉ
  fois.** ⓘ **La vérification d'hier était un CRI sur un jeu qui changeait ;
  celle d'aujourd'hui est un NON-CRI sur un jeu identique. Les deux sens sont
  maintenant démontrés à un jour d'intervalle.**
- ⚠️ **La question reste ouverte et devient plus coûteuse** : **faut-il qu'il
  recrie quand une balise RESTE confirmée ?** `infoclimat:STATIC0491` est
  confirmée **au mètre près (1 159 m) depuis le 07/10, soit 47 jours**, et elle
  n'a jamais refait crier. **Six balises confirmées, dont une depuis 47 jours,
  et le téléphone n'a rien dit cette nuit.**
- ⚠️ **ÉCHÉANCE À DEUX NUITS** : **`pioupiou:308` passe de 7 à 8 j** (665 690 m,
  soit **665,7 km** — nœud et profil CHANGENT). ⇒ **Elle confirmera le 25/11 si
  elle continue.** ⓘ **Je l'annonce comme une échéance, pas comme un fait** : le
  compteur était resté bloqué à 7 j plusieurs nuits, il a bougé cette nuit.
- ⓘ **Un peloton de huit balises à 4 j** : `pioupiou:1378` (83,1 km),
  `pioupiou:1374` (3,2 km), `pioupiou:1715`, `pioupiou:1407`, `pioupiou:1363`,
  `windsmobi:ffvl-3552`, `pioupiou:1552`, `pioupiou:1562`. ⇒ **Échéance au
  29/11 si elles tiennent.** Puis `pioupiou:367` (3 j) et `pioupiou:84` (2 j).
- ⛔ **Geste attendu de Yann, inchangé depuis le 07/10 (47ᵉ jour)** : trancher
  chaque cas, puis poser `position_suspecte` + `position_note` sur
  `station_zone` par `.sql`. ⓘ Les retraits pour « doublon d'inscription ou
  position suspecte » dans les duels (**353** et **137** lignes) et dans Murphy
  (**266** balises) montrent que **le mécanisme fonctionne — sur les balises déjà
  marquées.**

#### ⛔ Témoins du mélange — LA NOTE D'HIER EST DÉMENTIE : le vent n'expliquait pas le −8,5 %

```
⛔ témoins du mélange : sur 7228 balise-jours×échéance, le mélange fait
   7.1409 km/h contre 7.0839 pour le meilleur membre a priori
   (gain -0.8 %, mélange devant dans 46.8 % des cas) ;
   contre la moyenne UNIFORME, sur 1044 : 7.1551 vs 7.4187 (gain 3.6 %)
```

| | 21/11 | 22/11 | **23/11** |
|---|---|---|---|
| erreur du mélange (km/h) | 7,9883 | 3,9547 | **7,1409** |
| gain vs meilleur membre *a priori* | **−8,5 %** | −0,7 % | **−0,8 %** |
| « devant » | 40,9 % | 48,2 % | **46,8 %** |
| gain vs moyenne uniforme | +8,0 % | +4,4 % | **+3,6 %** |

- ⛔ **CORRECTION DE LA NOTE DU 22/11.** Elle concluait : « Le relevé
  catastrophique du 21/11 était bien un effet de journée venteuse, pas un
  décrochage du mélange. » ⇒ ⛔ **C'est démenti ce matin.** La journée est
  **redevenue venteuse** (erreur 7,14 km/h, soit **89 % du niveau du 21/11**) et
  pourtant **le gain reste à −0,8 %, pas à −8,5 %.** ⇒ **Le niveau d'erreur
  n'explique donc PAS l'écart du 21/11 : à erreur presque égale, le gain est
  dix fois moins mauvais.** **Le −8,5 % du 21/11 reste inexpliqué.**
- ⚠️ **C'est la cinquième fois en dix jours qu'« une nuit ne fait pas une pente »
  s'applique à ce dossier — et cette fois elle s'applique à une EXPLICATION,
  pas à une mesure.** ⇒ **Leçon : une explication tirée d'une seule nuit est
  aussi fragile qu'une tendance tirée d'une seule nuit.**
- ⛔ **« Devant » à 46,8 % : SIXIÈME relevé sous 50 %** — 49,2 % (07/10) ·
  47,6 % (11/11) · 47,4 % (12/11) · 40,9 % (21/11) · 48,2 % (22/11) · **46,8 %**.
  ⇒ **Six relevés sur six sous la barre depuis le 07/10. Ce n'est plus une
  oscillation autour de 50 %, c'est un niveau.**
- ⚠️ **Le gain contre la moyenne uniforme descend à +3,6 %**, le plus bas de la
  série récente (+8,0 · +4,4 · **+3,6**), mais **il reste positif et dans la
  bande habituelle** (+3,7 % les 11-12/11, +4,8 % le 07/10). **Rien à conclure.**
- ⇒ ⛔ **Le critère normalisé des témoins du mélange reste à définir, et c'est
  LUI qui bloque pour la 6ᵉ fois.** ⚠️ **Mais le dossier se durcit à nouveau** :
  le mélange perd contre le meilleur membre *a priori* **six fois sur six**, et
  l'explication par le vent vient de tomber. **Question reposée, rien créé.**
- ⓘ Composition : **8 223** balise×échéance avec poids sur 30 j de cache ·
  +6 h : 2 565 `bw_mix`, 405 témoins uniformes, 247 sans poids · +24 h : 2 470 /
  378 / 147 · +48 h : 2 470 / 408 / 303.
- ✅ **L'écart des deux mélanges est NUL** : `mse_comb` 17,841 contre
  `mse_comb_vec` 17,841 (+0,00 %).
- ✅ **Self-test VERT** : prévision = observation → 0,000000 km/h ; prévision
  permutée → rms(perm)/rms(clim) = 2,198 (attendu 1,0 à 3,0), skill contre la
  persistance −2,2604 (attendu ≤ 0).
- ⓘ Témoin du corrigé : le vrai antécédent gagne **16,7 %**, celui d'une AUTRE
  balise **−8,9 %** ⇒ part imputable au site **25,5 pt**. Témoin FIN : S2 gagne
  15,9 % sur le brut, le fin **+12,3 pt** de plus, contre −1,9 aux cellules
  tournées ⇒ part du secteur et de l'heure **14,2 pt**.

#### ⛔ Recalcul indépendant — 6 écarts, tous `fcstagrume`, et les balises CHANGENT une 3ᵉ fois

```
13 balise-jours comparés, 7 sous le seuil de 6 h
⚠️ 6 ÉCART(S) — le recalcul indépendant ne retrouve pas la base :
   fcstagrume/infoclimat:STATIC0288  agrume    +6h  — ici None, base 2.4
   fcstagrume/mf:01071001            agrume_pi +48h — ici None, base 3.7164
   fcstagrume/pioupiou:163           agrume    +48h — ici None, base 6.6197
   fcstagrume/windsmobi:ffvl-101     agrume_pi +6h  — ici None, base 15.6621
   fcstagrume/mf:74105002            agrume_pi +24h — ici None, base 6.7199
   fcstagrume/windsmobi:ffvl-10      agrume    +6h  — ici None, base 23.5057
```

- **6 écarts contre 7 hier et 4 avant-hier.**
- ⛔ **LES SIX SONT `fcstagrume`**, symptôme identique : « 0 ou 1 h appariée ici
  (< 6) mais la base porte une ligne ». ⇒ ✅ **TROISIÈME confirmation, et la plus
  nette** : **aucune des six n'était dans les sept d'hier, aucune des sept
  d'hier n'était dans les quatre d'avant-hier.** **Ce n'est pas un lot de
  balises malades : c'est la strate `fcstagrume` elle-même qui n'applique pas le
  seuil des 6 h comme le recalcul.** Trois nuits, dix-sept balises, zéro
  répétition.
- ⇒ ⛔ **Sixième demande d'un motif `bw-appariement-fcstagrume`, rien créé seul.**
  ⚠️ **Le diagnostic est maintenant solide à trois nuits : ce n'est plus une
  observation, c'est un constat.**
- ⓘ 77 258 lignes de prévision, 3 427 balises observées, 13 strates présentes,
  tirage de 20 sur graine 464706354.

#### Murphy — `agrume +48h` reste en TIMING, les courtes s'améliorent encore

- `agrume +48h` : r² **+0,228** · biais cond. **−0,242** · biais syst. **−0,163**
  ⇒ **SS −0,324 · TIMING (aucune pente n'y peut rien)**, idem `agrume_pi +48h`.
  ⓘ **Légèrement moins mauvais qu'hier** (−0,347) mais **le verdict ne change
  pas**, et l'écart est dans le bruit de la série.
- ⚠️ **`bw_mix +6h` reste le meilleur SS du tableau à +0,167** (hier +0,168) :
  **stable au millième.** Puis `bw_mix +24h` **+0,126**, `bw_mix_u +6h` +0,123,
  `arome_r2 +6h` +0,097.
- ✅ **Les échéances courtes progressent** : `agrume_court_w05 ±1h` **+0,077**
  (hier +0,052), `agrume_quart_w05 ±3h` **+0,041** (hier +0,024),
  `agrume_court_w05 ±2h` +0,047. ⓘ **Deux nuits de hausse — je le relève sans
  l'appeler une tendance.**
- ⓘ ⚠️ **À rapprocher des témoins du mélange ci-dessus, avec prudence** : Murphy
  dit que `bw_mix` est le mieux décomposé, les témoins disent qu'il perd de peu
  contre le meilleur membre *a priori*. **Les deux ne mesurent pas la même
  chose, et je ne les additionne pas.**
- ⓘ Duels : `agrume_pi ↔ bw_mix` reste **b_better** aux deux échéances (médiane
  **+0,492** à +6 h, **+0,553** à +24 h) ; `agrume ↔ agrume_pi` (+6 h) est
  **b_better** (médiane **+0,015**) ; `agrume ↔ arome_france_hd` (médiane −0,001)
  et `arome_r2 ↔ arome_france_hd` (médiane +0,041) restent **not_separable**.
  **Rien de neuf.**
- ⚠️ **Le cumul des duels est TRONQUÉ par la rétention (30 j)** : le « depuis la
  naissance de la paire » n'est plus vrai (cf. `duel.DUEL_DAYS`). **Relevé, non
  instruit**, 3ᵉ nuit.
- ⓘ Décomposition de Murphy : **67 701** (balise × modèle × échéance) dont
  **64 678** décomposées, **266** balises tenues dehors.
- ⓘ Événements : 3 110 balises zonées, 1 223 cases fines dont **598 à moins de
  2 balises** (aucun événement retenu, faute de confirmation réseau) ;
  **38 832** combinaisons publiables, 32 709 écartées sous le quorum de 8 ;
  **42 622** lignes non publiées (familles hors `onset`, `drop`, `ramp`,
  `breeze_yield`). `model_verif_event` : 89 320 lignes.
- ⓘ Pression : 17 610 lignes, 712 points portent `pmsl`, **842 appariées**
  (médiane 18,0 km) ; refusées : 193 hors rayon, 23 hors Δz, 4 trop haute.
- ⓘ FDR : 1 617 survivants sur 6 388 tests (brut, BH α=0,1) ⇒ 83 rangs retirés
  sur 795 ; 1 033 sur 6 103 (corrigé) ⇒ 103 retirés sur 501.
- ⓘ Référence combinée : médiane **k = 0,260** sur 3 405 balises / 3 785
  climatologisées ; 230 balises avaient un ρ hors [0, 1], ramené à la borne.
- ⓘ Manches : **87 nuits suivies** depuis le 24/08, 926 cases zone×lead×modèle
  avec au moins une manche gagnée.

---

### 10. ✅ LES TICKETS — trois commentaires délibérés, vérifiés avant et après

**Le contrôle s'est tu (§2), donc la routine avait la place du jour sur les trois
motifs. Elle l'a prise, et c'est assumé** : j'avais les chiffres, la répartition
par étape, **trois records vérifiés par calcul** et **deux corrections de notes
à verser**.

⚠️ **Choix de canal, dit explicitement comme la consigne le demande** : les trois
commentaires sont passés par **`bw_jira_commenter`** (canal délibéré) et non par
`bw_jira_signaler`. **Raisons** : (1) KAN-3 est « Terminé », `bw_jira_signaler`
y **créerait un ticket neuf** puisque `bw_jira_chercher` filtre sur
`statusCategory != Done` ; (2) pour KAN-4 et KAN-5 j'avais des **corrections de
la veille** et la **répartition par étape**, les deux cas que la consigne du
07/10 attribue nommément au canal délibéré ; (3) **`bw_jira_commenter` ne touche
pas au jeton du jour**, donc **le contrôle de demain 07:30 reste libre de
parler** — ce qui n'aurait pas été le cas avec `signaler`.

**État vérifié par GET AVANT écriture, puis re-vérifié APRÈS :**

| ticket | statut | commentaires avant | **après** | dernier auteur avant |
|---|---|---|---|---|
| **KAN-3** | Terminé / `done` | 45 | **46** | Yann Mottin, 22/11 15:22 |
| **KAN-4** | À faire / `new` | 63 | **64** | Yann Mottin, 22/11 15:22 |
| **KAN-5** | À faire / `new` | 46 | **47** | Yann Mottin, 22/11 15:23 |

✅ **Les trois portaient le commentaire d'hier comme dernier : personne d'autre
n'a écrit entre-temps.** Les trois nouveaux portent `2026-11-23T11:35`.

**Ce qui a été dit, ticket par ticket :**

- **KAN-3 (durée, « Terminé »)** — ⛔ **la consigne EST déclenchée cette fois** :
  la durée **augmente** de +679 s. **Commentaire posté** avec le record absolu
  vérifié sur 95 nuits comparables, la marge à 27,78 % (la plus basse de 66
  nuits à garde égal), la répartition par étape, les 77,9 % hors étapes et le
  record de ce bloc, le découplage temps/volume sur les quatre compteurs, le
  fait que **la hausse est à 68 % de l'attente et que `cpu_s` n'est PAS un
  record**, le rappel du 25ᵉ centile avec les cinq hausses qu'il n'a pas vues,
  **la correction du §5 sur `glissant`**, et le fait que `proposition()` ne
  formule rien. ⛔ **Avis inchangé : NE PAS ROUVRIR sans Yann.** Rien n'a été
  demandé dans ce commentaire.
- **KAN-4 (mémoire)** — ⛔ **reste ouvert, 1 condition de fermeture sur 3.**
  Jalon **3 406 Mo (+606 au-dessus du seuil)** ⇒ 1ʳᵉ condition **NON** ; swap au
  pic **2 000,0 Mo**, en baisse de −344,6 mais **pas nul** ⇒ 2ᵈᵉ condition
  **NON** ; ✅ le contrôle se tait sur `bw-pente-memoire` ⇒ 3ᵉ condition **OUI**.
  **Commentaire posté** avec les trois conditions chiffrées, le coût par ligne
  (**1 774,9 o, plat**, 4ᵉ nuit au-dessus de la bande), **la vérification qu'il
  n'y a aucun record mémoire cette nuit**, **le démenti du « fait neuf » d'hier
  sur l'ordre des jalons**, un **calcul à taux constant explicitement présenté
  comme une arithmétique sur une pente non établie**, et les 63 jours sans
  déploiement.
- **KAN-5 (purge 57014)** — ⛔ **reste ouvert, compteur porté à 4/3 DANS LE
  TICKET.** **Commentaire posté** avec le bloc purge intégral, le tri des
  vingt-deux 57014, le détail nuit par nuit du compteur (dont **le 19/11
  explicitement NON compté**), les deux points de lecture encore ouverts, **le
  tableau des huit plus hauts `n_57014` du registre**, les quatre lots tombés
  avec leur horaire, et le fait que **rien n'a été perdu**. ⛔ **Je n'ai pas
  fermé : c'est la décision de Yann, et la question est posée pour la 14ᵉ
  fois.** ⚠️ **Et j'y ai écrit que si la fermeture est décidée,
  `rpc/bw_character_avance` mérite son propre motif.**
- ⛔ **Chien de garde (`10-timeout-s3.conf`) non touché**, et `proposition()` ne
  formule rien. ⚠️ **La marge à 27,78 % est maintenant la plus basse de 66 nuits
  à garde égal, et il ne reste que 2 250 s. C'est le chiffre qui justifiera un
  jour qu'on en parle** — mais **la remontée du garde est un geste de Yann.**
- ✅ **Aucun ticket créé, fermé, rouvert ou transité. Aucun motif neuf créé** —
  et il y en avait **quatre** en attente de décision
  (`bw-glissant-sensibilite`, `bw-appariement-fcstagrume`, les témoins du
  mélange, et un éventuel motif `rpc/bw_character_avance`). **Tous reposés à
  Yann, aucun créé seul.**

---

### 11. Les dettes qui dorment

- ⛔ **`bw-model-oracle.service` : `failed` (`Result=exit-code`,
  `ExecMainStatus=1`), mesuré ce matin ⇒ 22 jours** (depuis le 01/11 10:08:50
  CET, `ActiveEnterTimestamp` vide). **Dette non reprise, personne ne l'a
  regardée depuis le 12/11.** ⓘ Elle n'est pas dans le périmètre de cette
  routine, mais elle reste `failed` et je continue de la relever.
- ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** (lecture seule, 9 blocs,
  SQL Editor) **attend toujours d'être joué par Yann : 56ᵉ jour.** ⛔ **Et il
  reprend du sens pour la troisième nuit de suite, en doublant** : 12, puis 11,
  puis **22** `57014` sur `rpc/bw_character_avance`. **C'est exactement le
  symptôme que ce diagnostic devait instruire, et il s'aggrave pendant
  l'attente.**
- `mutations_memoire` : **3 mutations non vues (2, 5, 13)**, dette antérieure,
  **inchangée** (rien dans le journal de cette nuit).
- ⓘ `bw-discord-bridge.service` : **actif** (pont Discord→Jira des forums).
- ⓘ Accumulateurs écartés : **7 511** (seconde inscription, lot L17) et **505**
  (antérieures à la naissance, lot L15-bis). ⚠️ **En hausse sensible** (5 383 et
  347 hier) — ⓘ **je le relève sans l'instruire** : ces volumes ont déjà varié
  d'un facteur comparable sans conséquence.
- ⓘ 9 balises nées sous leur identifiant (`notee_depuis`, lot L15-bis), toutes
  au 25/09, dont `pioupiou:1595` et `pioupiou:2189` — **les deux qui figurent
  parmi les six positions confirmées.** ⓘ **Recoupement relevé, et je ne postule
  aucun lien** : la leçon du 22/11 (le faux recoupement `STATIC0491`) est encore
  fraîche.

---

### 12. ⛔ L'HORAIRE DE LA ROUTINE — 3 h 25, le plus court retard de la série

| matin | retard |
|---|---|
| 16/11 | 6 h 12 |
| 17/11 | 4 h 45 |
| 18/11 | 7 h 43 |
| 19/11 | 5 h 03 |
| 20/11 | ⛔ **AUCUN TIR** |
| 21/11 | ⛔ **16 h 08** |
| 22/11 | 7 h 12 |
| **23/11** | ⛔ **3 h 25** (prévu 07:04:05, réel 10:29:48 UTC) |

- ⛔ **Huitième matin de suite sans tir à l'heure.**
- ✅ **Mais c'est le retard le PLUS COURT de la série** : 3 h 25 contre une bande
  de 4 h 45 – 7 h 43. ⓘ **Je ne l'appelle pas une amélioration** : un point ne
  fait pas une pente, et le 21/11 était à 16 h 08.
- ⇒ **Sur huit matins : zéro à l'heure, six en retard de 3 h 25 à 7 h 43, un
  sans tir, un à 16 h 08.**
- ✅ **Le VPS, lui, est à l'heure et c'est VÉRIFIÉ** :
  `bw-model-controle.timer` LAST = `Mon 2026-11-23 07:30:21 CET`,
  NEXT = `Tue 2026-11-24 07:30:16 CET`, et le contrôle a bien parlé dans le
  journal à 07:30:21. ⇒ ⛔ **Le trou est entièrement côté planification de la
  routine.**
- ✅ **ET LE RETARD N'A RIEN COÛTÉ** : le tir est tombé à **11:29 CET**, en
  pleine journée, et **le pont vers le Mac a tenu de bout en bout.** ⇒ ⚠️
  **Troisième point qui conforte, sans le démontrer, l'hypothèse du 21/11** : les
  coupures du pont des 19 et 21/11 sont arrivées sur des tirs **nocturnes**
  (00:08 CET pour le pire). **Un tir tardif mais diurne ne casse rien.**

ⓘ **Piège d'horaire conservé** : au-delà de 23:00 UTC, `journalctl --since today`
est rendu **vide** parce qu'on est déjà au lendemain en heure locale CET.
**Utiliser `--since yesterday` ou `--since "-18h"`.** ⓘ Ce matin j'ai utilisé
`--since "-18h"` pour le journal de la notation **par principe**, même si à
10:30 UTC `--since today` aurait suffi.

---

### 13. La dette de miroirs et de notes

⛔ **Étape 0 : aucun commit du jour dans aucun des deux dépôts** au moment du
tir, et **aucune note du 23/11** ni sur le disque ni dans le projet. **Pas de
collision.** Dernier commit du dépôt serveur : **`8a140ad`** (note du 22/11 +
rattrapage des miroirs 18/11, 17/11, 26/10).

**État au moment du tir :**

| note | sur le disque | dans le projet |
|---|---|---|
| 17/11 | ✅ commitée | ✅ |
| 18/11 | ✅ commitée | ✅ |
| 19/11 | ⛔ **absente** | ✅ |
| 20/11 | ⛔ absente (pas de run) | ⛔ absente (pas de run) |
| 21/11 | ⛔ **absente** | ✅ |
| 22/11 | ✅ commitée | ✅ |

**Ce que cette session a fait :**

- ✅ **La note du jour** est écrite ici, puis déposée dans le projet **par
  `local_path`** (staging + `project_write`), **sans retranscription** — méthode
  du 07/10. **Le texte n'a pas traversé mon contexte deux fois**, donc aucun
  risque d'erreur subtile.
- ✅ **Commit local depuis la RACINE du dépôt serveur** (jamais depuis un
  sous-dossier — cas documenté dans `BUGS.md`), **vérifié par `git log`** et non
  par l'absence d'erreur (leçon du 18/11).
- ✅ **Les trois fichiers temporaires de cette session sont nettoyés** :
  `notes-projet/_tmp_kan3.txt`, `_tmp_kan4.txt`, `_tmp_kan5.txt`.
- ⛔ **CE QUI RESTE : les miroirs des 19/11 et 21/11.** Ils existent **dans le
  projet** mais **pas sur le disque**, et les reconstituer demanderait de
  **retranscrire** leur texte depuis le document projet. ⛔ **Je ne le fais pas,
  et c'est délibéré — même raison que les 22 et 21/11 : un miroir subtilement
  faux serait pire qu'un miroir absent.** ⓘ **Le geste propre, pour Yann ou une
  session future** : exporter ces deux documents du projet vers des fichiers,
  puis les déposer dans `notes-projet/` et commiter. ⓘ Le **20/11 n'existe
  nulle part et n'existera jamais** : il n'y a pas eu de run.
- ⇒ **La dette est stable à « deux miroirs absents ». Elle n'a ni reculé ni
  grandi cette nuit.**

---

### 14. Les points ouverts — ce qui est tranché, ce qui est neuf, ce qui attend Yann

**Tranchés ce matin, et tous par CALCUL sur le registre, pas par reprise :**

- ✅ **Les trois records sont réels et vérifiés** : `duree_s` 5 850 s (1ʳᵉ sur 95
  nuits comparables), bloc hors étapes 2 842,6 s (1ᵉʳ), `n_57014` 22 (1ᵉʳ, le
  double du précédent). **Et la marge à 27,78 % est la plus basse de 66 nuits à
  garde égal** (§2, §6).
- ✅ **Aucun record mémoire cette nuit** : le jalon de 3 406 Mo n'entre pas dans
  les six plus hauts, `swap_out_pages` est loin du record (§3).
- ✅ **`cpu_s` = 4 114,2 n'est PAS un record** — donc la hausse de la durée est
  **majoritairement de l'attente** (67,6 %), et c'est un fait neuf par rapport
  aux 06 et 07/10 (§2).
- ✅ **La correction du 22/11 sur le coût par ligne est revérifiée** : septembre
  monte à 2 174,2 o, donc 1 774,9 o reste sous le niveau de septembre (§3).
- ⛔ **DÉMENTI : la quasi-clôture de `glissant` annoncée hier** (0,73 ms sous la
  barre) **est repartie de +4,45 ms dans l'autre sens** (§5). La réserve
  explicite de la note du 22/11 était exactement justifiée.
- ⛔ **DÉMENTI : « le relevé catastrophique des témoins du mélange était un effet
  de journée venteuse »** (note du 22/11). **À erreur presque égale (7,14 contre
  7,99 km/h), le gain est de −0,8 % et non −8,5 %.** Le vent n'explique rien
  (§9). ⇒ **Leçon : une explication tirée d'une seule nuit est aussi fragile
  qu'une tendance tirée d'une seule nuit.**
- ⛔ **DÉMENTI : le « fait neuf » de l'ordre des jalons** (score par régime
  au-dessus du rejeu d'archive) **est défait en une nuit** (§3). La prudence
  d'hier était la bonne.
- ✅ **La correction du 22/11 sur R2 (« pas monotone, mais au-dessus »)
  se renforce** : 111,0 → 107,5 → **111,6 %** (§7).
- ✅ **Le cri de position est à FRONT : démontré hier par un CRI, aujourd'hui par
  un NON-CRI sur un jeu identique** (§9), 24ᵉ vérification.
- ✅ **Le recalcul `fcstagrume` est un constat, plus une observation** : trois
  nuits, dix-sept balises, **zéro répétition** (§9).

**Neufs :**

- ⛔ **Cinq des cinq plus hauts blocs hors étapes datent de novembre** (§2). **Ce
  n'est plus une nuit, c'est un changement de niveau** — et c'est précisément
  la grandeur qu'on ne peut pas décomposer.
- ⛔ **Le 25ᵉ centile n'a pas vu trois des quatre plus grosses hausses du
  registre** (§2). **Ce n'est plus un angle mort, c'est un biais systématique**
  — et le même indicateur masque aussi `agrume/pi` dans R2 (§7).
- ⛔ **`rpc/bw_character_avance` double son record** (§6) ⇒ **faut-il son propre
  motif Jira ?** Question pour Yann, rien créé.
- ⚠️ **Le compteur `bw-regime-sensibilite` est ARMÉ à 1/2** (§4) : une hausse
  demain remplirait le critère.
- ⚠️ **`pioupiou:308` passe à 8 j** (665,7 km) ⇒ **confirmerait le 25/11** ; un
  peloton de **huit balises à 4 j** ⇒ **29/11** (§9).
- ⚠️ **Le coût par ligne rejouée est devenu PLAT** à 1 774–1 775 o sur trois
  nuits (§3) : la dérive de début novembre s'est arrêtée à ce palier.
- ⚠️ **Accumulateurs écartés en hausse** : 7 511 et 505 contre 5 383 et 347 (§11)
  — relevé, non instruit.
- ⓘ **Le journal porte « reprise 4/3 »**, au-delà des trois reprises annoncées
  (§6) — détail de lecture relevé, non instruit.
- ⓘ **`glissant` est dans la même bande depuis six semaines sans que le critère
  tranche** (§5) : c'est peut-être la bande qu'il faut revoir.

**⛔ CE QUI ATTEND UNE DÉCISION DE YANN, par ordre de coût :**

1. ⛔ **R2 facture depuis treize nuits** (§7) — le seul point qui coûte de
   l'argent, et il est au plus haut de sa série (111,6 %). Sort d'`agrume/pi`
   (+0,586 Go/mois, 40ᵉ nuit sans recul) et d'`agrume/grille` (5,323 Go figés).
2. ⛔ **KAN-5 est à 4/3 : fermer ou non** (§6, §10) — **14ᵉ fois posée.** Et si
   fermeture, un motif propre pour `rpc/bw_character_avance`.
3. ⛔ **Des jalons de temps dans `run.sh`** (§2) — **8ᵉ fois en treize jours**, et
   c'est désormais la demande la plus coûteuse : la grandeur qui bat tous ses
   records est celle qu'on ne peut pas décomposer.
4. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** (§11) — **56ᵉ jour**, et
   le symptôme a DOUBLÉ cette nuit.
5. ⛔ **La ligne en tuple** (§3) — **63 jours** sans rien déployer côté mémoire.
6. ⛔ **Les six balises de position confirmées** (§9) — **47ᵉ jour** depuis le
   geste attendu ; `position_suspecte` + `position_note` par `.sql`.
7. ⛔ **`BW_DISCORD_WEBHOOK_URL`** (§8) — **73ᵉ jour.**
8. ⛔ **L'horaire de la routine** (§12) — huitième matin sans tir à l'heure,
   mais le retard le plus court de la série.
9. ⛔ **Les quatre motifs demandés et non créés** : `bw-glissant-sensibilite`,
   `bw-appariement-fcstagrume`, les témoins du mélange, `rpc/bw_character_avance`.
10. ⛔ **La reformulation du critère `bw-regime-sensibilite`** (§4) : faut-il un
    niveau en plus de la dérivée ? **Le compteur est armé à 1/2.**
11. ⛔ **Le critère normalisé des témoins du mélange** (§9) — il bloque pour la
    6ᵉ fois, **et le dossier se durcit de nouveau** : six relevés sur six sous
    50 %, et l'explication par le vent vient de tomber.
12. ⛔ **Les deux points de lecture du compteur KAN-5** (§6) : la sonde
    compte-t-elle ? une tranche rattrapée compte-t-elle ?
13. ⛔ **Le cri de position doit-il RECRIER** quand une balise reste confirmée ?
    (§9) — une balise l'est depuis 47 jours sans un mot.
14. ⛔ **La remontée du chien de garde** (§2, §10) — `proposition()` ne la
    formule pas, mais il ne reste que 2 250 s de marge, un plancher historique
    à garde égal.
15. ⛔ **L'oracle** (§11) — 22 jours en `failed`.
16. ⛔ **Les deux miroirs manquants (19 et 21/11)** (§13) — à exporter du projet.
17. ⛔ **`mutations_memoire`** : 3 mutations non vues, dette antérieure.
18. ⓘ **Proposition technique reconduite du 22/11** : faire que `bw_jira_http`
    **refuse** un 4ᵉ argument vide au lieu de rendre `000`. **C'est une
    écriture, donc c'est Yann.**

---

### 15. Hygiène de la session

- ✅ **VPS en LECTURE SEULE pleine et entière.** Aucun `systemctl
  start/restart`, aucun `daemon-reload`, aucun `enable`, aucun SQL joué, aucun
  rsync, rien écrit dans `~/balise-watch` ni dans `/etc`. Le
  `controle_quotidien.py --verbeux` et les deux calculs sur `historique.jsonl`
  sont des **lectures** ; les seuls fichiers créés sur le VPS sont les
  `mktemp -d` que `bw_jira.sh` utilise lui-même pour ses appels HTTP, **effacés
  dans la même commande**.
- ✅ **Les seules écritures de cette session sont les TROIS COMMENTAIRES JIRA**,
  ce que la consigne autorise nommément. **Aucun ticket créé, fermé, rouvert ou
  transité.**
- ✅ **Aucun secret lu par valeur.** `~/.balise-watch-alertes.env` a été
  **sourcé**, jamais lu. Seuls ont été rapportés : des **noms** de variables
  (`BW_JIRA_*` présentes, `BW_DISCORD_WEBHOOK_URL` absente) et des **longueurs**
  (URL 33, mail 17, jeton 192 caractères, Discord 0). `bw_jira.sh` passe par
  `curl -K -`, jamais `-u`.
- ✅ **Chien de garde non touché**, et aucune remontée proposée (§2, §10).
- ✅ **Aucun `git push.`** Un commit **local** a été fait depuis la racine du
  dépôt serveur, et **vérifié par `git log`**.
- ✅ **Nettoyage fait** : les trois fichiers temporaires de cette session sont
  supprimés (§13).
- ⛔ **Aucune décision prise seul.** Rien créé, rien fermé, rien rouvert ; le
  compteur KAN-5 a été **inscrit** dans le ticket (c'est un relevé) mais la
  fermeture que le seuil dépassé autorise a été **laissée à Yann**. Les quatre
  motifs demandés restent non créés, et le critère `bw-regime-sensibilite`
  n'étant pas rempli (1/2), **le critère lui-même a dit de ne rien faire**.
- ⚠️ **Trois notes antérieures ont été corrigées explicitement** (22/11 à trois
  reprises : `glissant`, les témoins du mélange, l'ordre des jalons) plutôt que
  silencieusement reprises. ⚠️ **« Une nuit ne fait pas une pente » a resservi
  cinq fois ce matin** : le swap, le score par régime, le retard de la routine,
  les échéances courtes de Murphy, et — fait nouveau — **une EXPLICATION et non
  une mesure** (les témoins du mélange).
- ✅ **Tous les records annoncés dans cette note ont été VÉRIFIÉS PAR CALCUL sur
  `historique.jsonl`** (116 relevés, 95 comparables), et non repris d'une note
  antérieure. C'est la leçon du 21/11, appliquée en amont cette fois.
