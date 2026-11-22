# Verdict de pente — 22/11/2026

## 15:16 — Balise Watch (routine) : la nuit est lue en entier, JIRA MARCHE (la panne d'hier était un artefact), et les trois tickets ont parlé

✅ **La nuit du 21 au 22/11 a tourné et elle est entièrement mesurée** :
`lancement=timer`, `result=success`, `exec_status=0`. Registre, timer, contrôle
verbeux, journal de la notation, garde-fou R2, diagnostic Jira, Jira lui-même :
**tout a été lu, et pour la première fois depuis le 18/11 des commentaires sont
partis.**

⛔→✅ **LE POINT N°1 D'HIER EST TRANCHÉ, ET C'ÉTAIT UNE FAUSSE ALARME.**
`bw_jira_http` attend un **4ᵉ argument** (le fichier de sortie) ; le diagnostic
du 21/11 l'appelait avec trois. Le `.cfg` portait alors `output = ""` et `curl`
échouait **avant d'émettre la requête**, d'où le `000`. Mesuré ce matin dans la
même session :

```
bw_jira_http GET /rest/api/3/myself                 -> 000
bw_jira_http GET /rest/api/3/myself "" <fichier>    -> 200
```

⇒ **Le jeton est valide (192 car.), l'URL est propre (33 octets, sans `/` final
ni CR), et le canal Jira n'a JAMAIS été coupé.** La crainte écrite hier — « si
c'est le jeton, le contrôle de 07:30 est muet aussi » — est **écartée**. Voir §10.

✅ **TROIS COMMENTAIRES DÉLIBÉRÉS POSTÉS** : KAN-3 (45), KAN-4 (63), KAN-5 (46).
Aucun ticket créé, fermé, rouvert ni transité.

⛔ **KAN-5 atteint 3/3 au critère écrit** (20, 21 et 22/11 propres) : **il est
fermable, et la décision appartient à Yann.** Voir §6 et §10.

⚠️ **Deux faits neufs** : **6 balises de position confirmées** contre 4 (un
front, donc **un cri est parti**), et **le total R2 RECULE** à 10,745 Go contre
11,103 Go — ce qui **dément la « trajectoire monotone » annoncée hier.**
Voir §7 et §9.

---

### 1. Ce qui s'est passé, dans l'ordre

| | |
|---|---|
| tir **prévu** | 22/11 **07:04:05 UTC** |
| tir **réel** | 22/11 **14:16:05 UTC** ⇒ ⛔ **7 h 12 de retard** |
| étape 0 (deux dépôts, notes, README) | 14:16 UTC, **complète** |
| SSH vers le VPS | ✅ **OK du premier coup**, 8ᵉ matin ⇒ le geste du 14/11 (`ssh-add --apple-use-keychain`) **tient** |
| les cinq lectures de l'étape 1 | ✅ **toutes faites** |
| garde-fou R2, diagnostic Jira | ✅ **lus** |
| pont vers le Mac | ✅ **tenu de bout en bout**, aucune coupure |
| écritures Jira | ✅ **3 commentaires**, vérifiés par GET après coup |

ⓘ **Aucune coupure du pont cette session**, contrairement aux 19 et 21/11 — et
le tir, bien que tardif, est tombé à **15:16 CET**, en pleine journée. Cela
conforte sans le démontrer le lien « tir tardif → Mac endormi → pont perdu »
soupçonné hier : ici le tir était tardif **mais pas nocturne**, et le pont a
tenu.

---

### 2. La durée RETRACE, mais le mouvement reste DEHORS

| | 20/11 | 21/11 | **22/11** | Δ (21→22) |
|---|---|---|---|---|
| `duree_s` | 4 990 | 5 482 | **5 171** | **−311 s** |
| `cpu_s` | 4 014,2 | 4 033,8 | **3 894,5** | **−139,3 s** |
| `marge_s` | 3 110 | 2 618 | **2 929** | **+311 s** |
| marge / garde (8 100 s) | 38,40 % | 32,32 % | **36,16 %** | **+3,84 pt** |

**Répartition par étape (s) :**

| étape | 21/11 | **22/11** | Δ |
|---|---|---|---|
| `glissant` | 987,6 | **952,5** | −35,1 |
| `regime` | 1 546,8 | **1 513,5** | −33,3 |
| `rejeu` | 76,5 | **75,1** | −1,4 |
| `stabilite` | 287,7 | **316,2** | **+28,5** |
| **total étapes** | 2 898,6 | **2 857,3** | −41,3 |
| ⛔ **hors étapes** | 2 583,4 | **2 313,7** | ⛔ **−269,7** |

- ⇒ ⛔ **86,7 % de la baisse est HORS DES ÉTAPES**, exactement comme **96,5 % de
  la hausse de la veille** l'était. **Le bloc hors étapes bouge dans les deux
  sens, et c'est le seul endroit où l'on ne peut pas aller voir.**
  **Septième fois en douze jours** que la réponse est dehors. ⇒ **Demande
  reconduite : des jalons de temps dans `run.sh`.** C'est une **écriture**,
  donc c'est Yann.
- **Calcul ou attente : mixte, et inversé par rapport à hier.** `cpu_s` rend
  **−139,3 s sur −311**, soit **44,8 %** ; le reste (−171,7 s) est de l'attente
  en moins. La veille, la hausse était de l'attente à **96 %**.
- ⚠️ **Une nuit ne fait pas une pente, et un retour en arrière n'est pas une
  guérison** : +11 s, +492 s, −311 s. La durée **ne revient pas** au niveau du
  20/11 (4 990 s) : il reste **+181 s** par rapport à avant-hier.

#### ✅ LES RECORDS ANNONCÉS HIER SONT MAINTENANT VÉRIFIÉS SUR LE REGISTRE

La note du 21/11 annonçait deux grandeurs « plus basses / plus hautes que ce que
les notes documentent » **en disant explicitement ne pas avoir pu les vérifier
faute de pont**. Le pont a tenu ce matin : **115 relevés, 94 comparables, lus et
triés.**

- ✅ **CONFIRMÉ** : la marge de **32,32 %** du 21/11 est bien **la plus basse du
  registre À GARDE ÉGAL** (65 nuits à `garde_s = 8 100 s`). Suivent 34,35 %
  (10/10), 34,57 % (23/10), 34,60 % (18/11), 34,63 % (28/09), 34,99 % (16/11).
- ⛔ **CORRECTION** : ce n'est **PAS** la plus basse de tout le registre. Il y a
  **5,87 % le 09/09** (marge 229 s sur un garde de 3 900 s), 11,83 % le 01/09,
  13,26 % le 08/09, 17,00 % le 17/09. ⇒ **La comparaison des marges n'a de sens
  qu'à garde égal, et doit s'écrire ainsi.** Le garde a changé trois fois
  (2 400 → 3 900 → 5 400 → 8 100 s) et les notes l'avaient perdu de vue.
- ✅ **CONFIRMÉ** : le bloc hors étapes du 21/11 (**2 583,4 s**) est **le plus
  haut du registre**. Celui de ce matin (**2 313,7 s**) est **le 5ᵉ**. Les cinq
  plus hauts : 21/11, 23/10 (2 361,5), 18/11 (2 340,6), 14/11 (2 338,3), 22/11.
  ⇒ ⛔ **Quatre des cinq plus hauts datent de novembre. C'est le fait de fond,
  et il ne dépend pas d'une seule nuit.**

#### Ce qu'en dit le contrôle — et pourquoi il se tait, encore

```
ⓘ 115 relevé(s), 94 comparable(s) ; durée : 10 points, pente -306 s/nuit ;
  mémoire : 10 points, pente -16 Mo/nuit ; horizon 30 j ; seuil 2800 Mo
ⓘ rien à dire : pente plate/négative, ou échéance hors horizon
```

⛔ **Le lendemain d'un +492 s, la pente affichée est −306 s/nuit** — plus
négative encore qu'hier. **Deuxième démonstration consécutive de l'angle mort du
25ᵉ centile des différences** : il ignore par construction les plus grosses
hausses, et n'a vu ni le +153 s du 01/10, ni le +336 s du 06/10, ni le +70 s du
07/10, ni le **+492 s du 21/11**.

✅ **Le garde-fou « un commentaire par jour et par motif » n'a donc pas été
sollicité** (le contrôle n'a rien envoyé), et **la routine avait la place du jour
sur les trois motifs. Cette fois elle l'a prise** — voir §10.

⛔ `proposition()` **ne formule rien** (« pente plate/négative »), donc **aucune
remontée du chien de garde n'est proposée**, et ce geste reste celui de Yann.

---

### 3. Mémoire — le jalon ne bouge pas, le swap REMONTE, et l'ordre des jalons change

| | 19/11 | 20/11 | 21/11 | **22/11** |
|---|---|---|---|---|
| `jalon_max_mo` | 3 191 | 3 399 | 3 410 | **3 410** |
| porteur | fenêtre rejouée | fenêtre rejouée | fenêtre rejouée | **fenêtre rejouée** |
| `mem_peak_mo` | 3 617,8 | 3 607,2 | 3 604,9 | **3 625,4** |
| `swap_peak_mo` | 2 172,0 | 2 279,1 | 2 072,3 | **2 344,6** |
| `swap_out_pages` | 2 197 475 | 2 349 055 | 2 460 833 | **2 482 470** |
| `balise_jours_rejeu` | 2 017 263 | 2 015 180 | 2 015 513 | **2 014 267** |

- **Jalon 3 410 Mo, identique au 21/11 au Mo près** = **+610 au-dessus du seuil
  de 2 800.** Porteur inchangé : **l'oubli de la fenêtre rejouée**.
- ⛔ **`swap_peak_mo` REMONTE de +272,3 Mo** (2 072,3 → 2 344,6) et
  `swap_out_pages` monte aussi (+21 637). ⇒ **Le recul du pic noté hier était
  bien un creux d'une nuit, et les deux mesures sont de nouveau d'accord — dans
  le mauvais sens.** **2 344,6 Mo n'est PAS approximativement zéro.**
- ⛔ **`mem_peak_mo` = 3 625,4 Mo est le plus haut des quatre dernières nuits.**
- ⚠️ **FAIT NEUF dans l'ordre des jalons** : le **score par régime (2 983 Mo)
  DÉPASSE le rejeu d'archive (2 943 Mo)** parmi les trois dépassements. La
  veille c'était l'inverse (2 860 contre 2 966). ⚠️ **Mais le 20/11 ce même
  jalon était à 2 777 Mo, SOUS le seuil** : **une nuit ne fait pas une pente**,
  et cette série fait des bonds de ±120 Mo. À surveiller, rien à conclure.
- Les trois jalons franchis cette nuit : rejeu d'archive **2 943**, score par
  régime **2 983**, oubli de la fenêtre rejouée **3 410**.
- ⓘ La pente mémoire du contrôle est **−16 Mo/nuit** sur 10 points : **plate ou
  négative**, donc **aucune échéance de franchissement** à annoncer.

#### Coût par ligne rejouée — 3ᵉ nuit au-dessus de la bande, et UNE CORRECTION DE MÉTHODE

`jalon_max_mo × 1 048 576 / balise_jours_rejeu`, en octets :

| 18/11 | 19/11 | 20/11 | 21/11 | **22/11** |
|---|---|---|---|---|
| 1 722,4 | 1 658,7 | 1 768,6 | 1 774,1 | **1 775,2** |

- **Troisième nuit consécutive au-dessus de 1 744,4 o (04/11)**, le haut de bande
  retenu par la note du 11/11. La hausse est désormais **minuscule** (+1,1 o) :
  **la mesure s'installe sur un palier plutôt qu'elle ne grimpe.**
- ✅ **La fenêtre n'explique rien** : −1 246 lignes cette nuit, **−0,37 % en dix
  nuits** (2 021 768 le 18/11 → 2 014 267). **C'est bien le coût unitaire.**
- ⛔ **CORRECTION de la note du 11/11** : le haut de bande de **1 744,4 o n'est
  PAS « celui de l'ensemble du registre »**. Sur les **67 nuits à fenêtre
  > 1,5 M lignes**, les plus hauts sont **2 174,2 o (15/09)**, 2 120,8 (17/09),
  2 094,3 (18/09), 1 993,8 (20/09), 1 979,8 (21/09), 1 865,5 (22/09),
  1 818,2 (23/09), **1 784,5 (24/09)**. ⇒ **1 775,2 o est encore SOUS le niveau
  de septembre.** 1 744,4 o était le haut de bande **d'octobre-novembre**.
  ⚠️ **C'est exactement le piège du 10/11, retiré le 11/11 — et il s'est
  reformé dans la correction elle-même.** La leçon se précise : **toute bande
  doit dire sur quelle période elle porte.**
- ⛔ **Le jalon de 3 410 Mo n'est pas non plus un record** : 3 510 Mo le 21/09,
  3 452 le 25/10, 3 444 le 12/10, 3 433 le 20/09, 3 429 le 08/10, 3 424 le
  21/10. **Il n'entre même pas dans les six plus hauts.** (Aucune note ne
  l'avait annoncé comme record : c'est une vérification, pas un démenti.)
- Ni `swap_out_pages` (record **2 918 498 le 15/10**) ni le score par régime
  (record **3 071 Mo le 21/09**) ne sont des records cette nuit.
- ⛔ **Toujours rien déployé côté mémoire depuis `af25efb` (21/09) : 62 jours.**
  Le remède reste la **ligne en tuple** (§2.6 de l'enquête, ≈ −1 030 o/ligne),
  après la mesure `tuple` vs `namedtuple` à la sonde. L'élagage de `units` avait
  échoué (−124 Mo au lieu de −1 500) : **les gains sont dans la structure.**

---

### 4. `regime` — TROISIÈME baisse consécutive, le critère reste à 0/2

Coût par ligne de `regime` (`etapes_s.regime / lignes_regime × 1000`, en ms) :

| 19/11 | 20/11 | 21/11 | **22/11** |
|---|---|---|---|
| 11,311 | 11,135 | 11,075 | **10,858** |

⇒ ⛔ **TROIS BAISSES CONSÉCUTIVES**, et la dernière est la plus franche
(−0,217 ms). Le critère unique arbitré le 07/10 exige **deux hausses qui
s'additionnent** ; un coût qui recule ne le remplit pas. ⇒ **Compteur à 0/2,
pour la deuxième nuit de suite.**

✅ **La correction du 21/11 (qui corrigeait elle-même le 16/11) tient et
s'affermit** : le critère n'est plus rempli, et il ne l'avait été que le temps
d'une paire de nuits. **Bonne décision le 16/11 de ne rien créer** — un motif
ouvert ce jour-là serait aujourd'hui sans objet depuis trois nuits.
ⓘ La question de **reformuler** le critère (un niveau en plus de la dérivée ?)
reste ouverte — c'est à Yann.

---

### 5. `glissant` — 4ᵉ nuit dans la bande haute, et le bas de bande est à 0,73 ms

`etapes_s.glissant / lignes_glissant × 1000`, en ms :

| 18/11 | 19/11 | 20/11 | 21/11 | **22/11** |
|---|---|---|---|---|
| 97,62 | 93,17 | 92,61 | 96,14 | **92,73** |

La note du 18/11 posait trois issues **sans trou** : sous 92,0 ⇒ clos ; 92,0 à
97,999 ⇒ palier haut ; ≥ 98,0 ⇒ à instruire.

- ⇒ **92,73 ms tombe dans la bande du milieu : palier haut**, **quatrième** nuit
  mesurée dedans.
- ⚠️ **Mais il ne manque que 0,73 ms pour clore l'épisode**, et c'est le
  deuxième passage sous 93 ms en trois nuits. ⓘ **Je ne l'annonce pas comme une
  clôture imminente** : la série fait des allers-retours de ±3,5 ms d'une nuit à
  l'autre, et le 21/11 était remonté à 96,14 après un 92,61.
- ⓘ `lignes_glissant` = **10 272, identique au 21/11** : la baisse de 3,41 ms est
  **entièrement** une baisse de temps, pas un effet de volume.
- ⛔ **L'épisode n'est pas clos** (il faudrait < 92,0). Motif
  `bw-glissant-sensibilite` **demandé et non créé** — c'est Yann.

---

### 6. ✅ La purge est PROPRE — et le compteur écrit de KAN-5 atteint 3/3

| 19/11 | 20/11 | 21/11 | **22/11** |
|---|---|---|---|
| 1 | 0 | 12 | **11** |

✅ **LE TRI A ÉTÉ FAIT (correction de méthode du 10/11, 5ᵉ service) : les ONZE
`57014` sont des `rpc/bw_character_avance`, ZÉRO est dans le bloc purge.**
Onze lignes entre **05:20:01 et 05:24:14 CET**, en quatre grappes de reprises
`1/3`, `2/3`, `3/3`.

✅ **Le bloc purge est propre, pleinement et sans réserve :**

```
→ purge model_score_zone : 155685 ligne(s) effacée(s) en 8 tranche(s)
ⓘ purge model_character : rien avant le 2027-02-04 (première écriture
  2026-08-08, rétention 180 j) — aucune requête lancée.
```

- **Aucune tranche en échec** (aucun `?as_of=eq.J&regime=eq.R` en HTTP 500),
  **aucun avertissement de sonde**, **aucun « des lignes RESTENT »**, et
  **155 685 lignes effacées en 8 tranches** avec un N parfaitement lisible.
- ⓘ **L'absence de sonde qui bronche renforce la lecture** — **sans que j'en
  conclue que rien ne reste** (seul un `select as_of, count(*)` joué par Yann le
  dirait).
- ⚠️ **Le volume effacé suit le volume de la journée purgée** (152 000 à
  156 000) : **il monte et descend sans rien signifier.**

#### ⛔ LE COMPTEUR — 3/3, ET LA DÉCISION EST À YANN

Dernier compteur **inscrit dans le ticket** : **0/3 le 18/11** (une sonde avait
cassé à l'essai 1/2 avant de se rattraper). Depuis :

| nuit | verdict | pourquoi |
|---|---|---|
| **19/11** | ⚠️ **NON OBSERVÉE** | pont coupé ce matin-là ; `n_57014 = 1` au registre mais **provenance inconnue**, journal plus lisible. **Ni propre ni sale.** |
| **20/11** | ✅ **propre** | `n_57014 = 0` sur toute la nuit ⇒ nécessairement zéro dans le bloc |
| **21/11** | ✅ **propre** | 155 466 lignes / 8 tranches, les 12 × 57014 tous `rpc`, aucune sonde en défaut |
| **22/11** | ✅ **propre** | ci-dessus |

⇒ ⛔ **20, 21 et 22/11 forment TROIS NUITS CONSÉCUTIVES propres au sens du
critère écrit dans le sujet du ticket.** Le 19/11 **précède** cette série, il ne
la coupe pas. **COMPTEUR = 3/3, SEUIL ATTEINT.**

⛔ **Je n'ai PAS fermé le ticket**, et c'est délibéré : la consigne demande
l'accord de Yann. **La question est posée pour la 13ᵉ fois, et elle n'est plus
technique du tout — KAN-5 attend une décision, pas une mesure.**
ⓘ **Les deux points de lecture encore ouverts NE SE POSENT PAS cette nuit** (ni
sonde qui bronche, ni tranche rejouée) : une sonde en échec compte-t-elle ? une
tranche rattrapée compte-t-elle ? **À trancher pour les nuits futures.**
ⓘ Troisième lecture, pour mémoire : au critère **strict** (tout 57014 de la nuit
remet à zéro), le compteur est à **0/3** — mais ce n'est pas le critère écrit.

#### ⚠️ Ce qui est inquiétant n'est PAS la purge

⛔ **11 puis 12 time-outs sur `rpc/bw_character_avance` deux nuits de suite,
c'est le niveau le plus haut jamais relevé sur ce point d'appel** (1 à 3 les
nuits précédentes). **Ce n'est pas la purge**, mais c'est exactement le symptôme
« base sous tension » que `diagnostic_base_sous_tension_2026-09-29.sql` devait
instruire — **55ᵉ jour d'attente.** ⇒ ⚠️ **Si la fermeture de KAN-5 est décidée,
ce point mérite SON PROPRE motif plutôt que de disparaître avec lui** — et c'est
une question pour Yann, pas une création de ma part.

#### Lignes traitées — le découplage temps / volume, encore

| | 20/11 | 21/11 | **22/11** | Δ |
|---|---|---|---|---|
| `lignes_daily` | 64 663 | 67 077 | **67 187** | +110 |
| `lignes_glissant` | 10 266 | 10 272 | **10 272** | **0** |
| `lignes_regime` | 139 807 | 139 667 | **139 385** | −282 |
| `lignes_score_zone` | 150 073 | 149 939 | **149 657** | −282 |

ⓘ **La durée baisse de 5,7 % pendant que trois des quatre compteurs baissent de
0,2 % et que le quatrième ne bouge pas.** **Le volume n'explique ni la hausse
d'hier ni la baisse d'aujourd'hui.**

---

### 7. ⛔ R2 — TOUJOURS AU-DESSUS DU PALIER, mais le total RECULE : la note d'hier est démentie

```
│ total compte   :   10.745 Go   (107.5 % du palier 10 Go)
│ objets         :     8697
│ pente mesurée  :   -0.092 Go/mois  (somme des préfixes, 25e centile)
│ seuil d'alerte :     12.0 Go  · seuil d'arrêt chaîne 6 Go
⚠️  palier gratuit DÉPASSÉ : 10.75 Go sur 10 Go — R2 facture déjà
run garde-fou-r2 en ÉCHEC (code 1, 4s) — 12 consécutif(s)
```

- ⛔ **`bw-garde-fou-r2.service` est en `failed` (`Result=exit-code`,
  `ExecMainStatus=1`), 12ᵉ échec consécutif.** **L'échec EST le message** (code
  1 = palier dépassé), pas une panne du garde-fou.
- ⛔ **R2 facture toujours** : 107,5 % du palier. **C'est le seul point du
  dossier qui coûte de l'argent.**
- ⛔ **CORRECTION DE LA NOTE DU 21/11** : elle écrivait « la trajectoire est
  **monotone** depuis dix jours ». **C'est démenti ce matin** :
  **11,103 Go → 10,745 Go, soit −0,358 Go en une nuit.** Série : 108,3 %
  (11/11) · 107,6 % (12/11) · **111,0 % (21/11)** · **107,5 % (22/11)**.
  ⇒ ⚠️ **Elle n'est pas monotone, elle oscille autour de 107-111 % — au-dessus
  du palier dans tous les cas.** **Le fait qui compte n'est pas la pente, c'est
  le NIVEAU : douze nuits au-dessus de 10 Go.**
- ⚠️ **Le seuil d'alerte interne (12,0 Go) n'est pas atteint** : il reste
  1,26 Go. **Rien n'est urgent au sens du garde-fou — mais la facturation, elle,
  continue.**

**Les deux préfixes qui comptent :**

| préfixe | 12/11 | 21/11 | **22/11** | pente |
|---|---|---|---|---|
| `agrume/grille` | 5,323 Go / 766 obj. | 5,323 / 766 | **5,323 Go / 766 obj.** | −0,002 Go/mois |
| `agrume/pi` | 2,184 / 4 483 | 2,184 / 4 959 | **2,205 Go / 5 007 obj.** | ⛔ **+0,586 Go/mois** |

- ✅ **`agrume/grille` : 5,323 Go et 766 objets — le chiffre EXACT des 08, 09,
  11, 12 et 21/11. Stable au Mo et à l'objet près depuis au moins onze nuits.**
  La prédiction du 11/11 tient.
- ⛔ **`agrume/pi` : 5 007 objets, +48 en une nuit, et TOUJOURS pas un seul
  recul** (39ᵉ nuit). Il pèse **+0,586 Go/mois à lui seul** pendant que la
  pente totale affiche **−0,092**. ⇒ **L'illusion du 25ᵉ centile est intacte.**
  ⓘ **Le recul du total vient d'ailleurs** : `arome/rafale` (−0,399 Go/mois),
  `arome/sol` (−0,329), `arome/alt` (−0,093), `agrume/colonnes` (−0,081) —
  **c'est de la rétention qui s'applique, pas un assainissement.**
- ⓘ Répartition par seau : `balise-watch-grids` 9,589 Go / 7 150 obj. ·
  `model-verif` 1,152 Go / 1 334 obj. · `balise-watch-packs` 0,005 Go / 213 obj.
- ⓘ **Les quatre coches « tout est réclamé »** (`agrume/grille` 766/766,
  `agrume/pi/grille` 19/19, `agrume/pi/rafraichissement` 28/28, `agrume/piaf`
  11/11) **ne prouvent rien sur la complétude** : le 10/11 affichait 652/652 et
  le 11/11 766/766 pour le même préfixe. **Leçon conservée.**
- ⓘ Coût de l'audit : 12 opérations classe A (0,04 % du palier) + 4 classe B.
- ⛔ **Le sort d'`agrume/pi` et d'`agrume/grille` est une question ouverte pour
  Yann, et elle est budgétaire depuis hier, plus hygiénique.**

---

### 8. ✅ Le webhook `--ipv4` confirmé DEUX FOIS cette nuit — 7ᵉ et 8ᵉ occasion

**Deux alertes réelles sont parties, chacune par les deux canaux :**

```
2026-11-22T05:25:27Z ⓘ push parti (webhook, HTTP 200)    ← cri de position
  msmtp … mailsize=1141 … smtpstatus=250 … exitcode=EX_OK
2026-11-22T05:25:33Z ⓘ push parti (webhook, HTTP 200)    ← alerte garde-fou R2
  msmtp … mailsize=2808 … smtpstatus=250 … exitcode=EX_OK
```

- ✅ **Deux push HTTP 200 et deux mails 250 sur la même nuit. ZÉRO 429 de ntfy
  sur 72 h.** Le correctif `--ipv4` du 07/10 est **confirmé une 7ᵉ et une 8ᵉ
  fois**, et **pour la première fois depuis longtemps sur deux occasions
  distinctes dans la même nuit.** Notre trafic reste de l'ordre de 2 à 7
  messages/jour : **aucun runner ne s'emballe.**
- ⚠️ **Les 429 que porte le journal sont ceux de l'API AROME-PI**
  (`run-ingest-pi.sh`) : **ils n'ont rien à voir avec ntfy.** Leçon conservée.
- ⛔ **Garde-fou des deux jetons NON SOLLICITÉ, et je l'écris plutôt que de
  compter une confirmation qui n'a pas eu lieu** : le contrôle s'est tu, donc il
  ne pouvait pas y avoir de double commentaire. ⓘ En revanche **les trois
  commentaires de la routine sont passés par `bw_jira_commenter`, qui ne touche
  pas au jeton du jour** : le contrôle de demain 07:30 reste libre de parler.
- ⛔ **`BW_DISCORD_WEBHOOK_URL` : ABSENTE, mesurée** (nom seul, jamais la
  valeur) ⇒ **72ᵉ jour.** ⚠️ **Et le coût était visible deux fois cette nuit :
  deux cris partis par un seul canal.** ⓘ À ne pas confondre avec
  `bw-discord-bridge.service`, qui est **actif** — c'est le pont Discord→Jira
  des forums, pas le canal de push. Yann a un script prêt sur le Mac
  (`~/installer-webhook-discord.sh`) qu'il lance lui-même.

---

### 9. Position, témoins du mélange, recalcul, Murphy

#### ⛔ POSITION — 6 CONFIRMÉES contre 4 : un FRONT, donc un cri, et il est PARTI

```
⛔ position : 17 balise(s) divergent du gel (10 j lus), dont 6 CONFIRMÉE(S)
   ⛔ pioupiou:1334         37 911 m · 10 j · nœud CHANGE · profil CHANGE · CVL JABALCON WEST 1462m
   ⛔ infoclimat:STATIC0491   1 159 m · 10 j · nœud CHANGE · infoclimat STATIC0491
   ⛔ pioupiou:175            1 031 m · 10 j · nœud CHANGE · Col de la Core
   ⛔ pioupiou:1595             746 m · 10 j · nœud CHANGE · profil CHANGE · Petit Mont-Rond 1 535m
   ⛔ pioupiou:2189             466 m · 10 j · nœud CHANGE · Windbird 2189   ← NOUVELLE
   ⛔ mf:05170001               330 m · 10 j · nœud CHANGE · mf 05170001     ← NOUVELLE
⛔ position : 6 balise(s) CONFIRMÉE(S) — cri déposé pour envoi
```

- ⛔ **DEUX NOUVELLES CONFIRMÉES** : `pioupiou:2189` (466 m) et `mf:05170001`
  (330 m) **viennent de franchir le seuil des 10 jours** — elles étaient
  annoncées à 9 j hier, et la note du 21/11 les avait **nommées comme telles.**
  **La prévision de la veille se réalise exactement.**
- ✅ **Le cri est parti** (§8, HTTP 200 + mail 250 à 05:25:27Z). ⇒ ✅ **Le
  comportement « à FRONT, pas à état » est confirmé une 23ᵉ fois, et cette fois
  dans le sens POSITIF** : hier le jeu était identique et il n'y a eu aucun
  cri ; ce matin il change et le cri part. **Les 22 vérifications précédentes
  étaient des non-cris ; celle-ci est un cri.**
- ⚠️ **La question reste ouverte et devient plus coûteuse** : **faut-il qu'il
  recrie quand une balise RESTE confirmée ?** `infoclimat:STATIC0491` est
  confirmée **au mètre près (1 159 m) depuis le 07/10, soit 46 jours**, et elle
  n'a pas fait crier depuis. **Six balises confirmées, dont une depuis 46 jours.**
- ⚠️ **`pioupiou:308` à 665 690 m (665,7 km), 7 j** : inchangé, compteur stable
  ⇒ **aucune échéance annoncée.** ⓘ Dix autres à 2 à 4 j, dont
  `pioupiou:1378` (83,1 km, 3 j) et `pioupiou:367` (6,8 km, 4 j).
- ⛔ **Geste attendu de Yann, inchangé depuis le 07/10 (46ᵉ jour)** : trancher
  chaque cas, puis poser `position_suspecte` + `position_note` sur
  `station_zone` par `.sql`. ⓘ Les retraits pour « doublon d'inscription ou
  position suspecte » dans les duels (**353** et **137** lignes) et dans Murphy
  (**266** balises) montrent que **le mécanisme fonctionne — sur les balises
  déjà marquées.**

#### ⚠️ Témoins du mélange — LA JOURNÉE CALME QU'ON ATTENDAIT, et le verdict s'adoucit

```
⛔ témoins du mélange : sur 7259 balise-jours×échéance, le mélange fait
   3.9547 km/h contre 3.9264 pour le meilleur membre a priori
   (gain -0.7 %, mélange devant dans 48.2 % des cas) ;
   contre la moyenne UNIFORME, sur 1048 : 3.8016 vs 3.975 (gain 4.4 %)
```

- ⚠️ **C'EST LA JOURNÉE CALME que la note du 11/11 posait comme condition** :
  l'erreur du mélange **tombe de moitié**, 7,9883 → **3,9547 km/h**. ⓘ **Je le
  lis comme « journée beaucoup plus calme », pas comme une mesure du vent** :
  c'est un niveau d'erreur, pas un écart à une référence connue — la réserve du
  21/11 reste valable sur le principe, mais une division par deux est difficile
  à attribuer au modèle.
- ⇒ ⛔ **Et sur cette journée calme, le gain reste NÉGATIF (−0,7 %) et le
  « devant » reste SOUS 50 % (48,2 %).** **Cinquième relevé sous 50 %** :
  49,2 % (07/10) · 47,6 % (11/11) · 47,4 % (12/11) · 40,9 % (21/11) · **48,2 %**.
- ✅ **MAIS le verdict s'adoucit beaucoup** : −8,5 % → **−0,7 %** et 40,9 % →
  **48,2 %**. ⇒ ⛔ **Le relevé catastrophique du 21/11 était bien un effet de
  journée venteuse, pas un décrochage du mélange.** **La note du 21/11 avait
  raison de ne rien conclure.**
- ⚠️ **Et les deux mesures ne divergent plus en sens contraire** : le gain
  contre la moyenne **uniforme** redescend à **+4,4 %** (contre +8,0 % hier),
  **tout près de ses valeurs habituelles** (+3,7 % les 11-12/11, +4,8 % le
  07/10). ⇒ **L'écart qui se creusait hier s'est refermé en une nuit.**
- ⇒ ⛔ **Le critère normalisé des témoins du mélange reste à définir, et c'est
  LUI qui bloque pour la 5ᵉ fois.** Mais le dossier a changé de nature : ⚠️ **le
  mélange est à peu près à égalité avec le meilleur membre *a priori* et devant
  l'uniforme — ce n'est plus un sujet d'alerte, c'est un sujet de performance.**
  **Question reposée, rien créé.**
- ⓘ Composition : **8 226** balise×échéance avec poids sur 30 j de cache ·
  +6 h : 2 567 `bw_mix`, 407 témoins uniformes, 246 sans poids · +24 h : 2 473 /
  380 / 148 · +48 h : 2 477 / 407 / 302.
- ✅ **L'écart des deux mélanges est NUL** : `mse_comb` 17,841 contre
  `mse_comb_vec` 17,841 (+0,00 %).

#### ⛔ Recalcul indépendant — 7 écarts (contre 4), tous `fcstagrume`, et les balises CHANGENT encore

```
⚠️ 7 ÉCART(S) — le recalcul indépendant ne retrouve pas la base :
   fcstagrume/infoclimat:000S0      agrume    +6h  — ici None, base 7.9317
   fcstagrume/mf:05136002           agrume    +24h — ici None, base 5.9883
   fcstagrume/pioupiou:1376         agrume_pi +24h — ici None, base 11.3011
   fcstagrume/infoclimat:STATIC0202 agrume    +6h  — ici None, base 1.6
   fcstagrume/mf:65460002           agrume_pi +6h  — ici None, base 2.2625
   fcstagrume/pioupiou:1618         agrume_pi +48h — ici None, base 2.5031
   fcstagrume/windsmobi:ffvl-3435   agrume_pi +48h — ici None, base 0.7
```

- ⛔ **7 contre 4 hier : c'est le plus haut relevé documenté sur ce point.**
- ⛔ **Les SEPT sont `fcstagrume`**, symptôme identique : « 0 ou 1 h appariée ici
  (< 6) mais la base porte une ligne ». ⇒ ✅ **La lecture du 21/11 est
  confirmée, et plus fortement** : les balises changent **entièrement** d'une
  nuit à l'autre (aucune des quatre d'hier n'est dans les sept d'aujourd'hui).
  **Ce n'est pas un lot de balises malades : c'est la strate `fcstagrume`
  elle-même qui n'applique pas le seuil des 6 h comme le recalcul.**
- ⚠️ **Le recoupement signalé hier a DISPARU** : `infoclimat:STATIC0491`
  n'apparaît plus dans la liste des écarts, alors qu'elle reste confirmée en
  position. ⇒ ✅ **Bonne décision hier de ne postuler aucun lien** : c'était
  bien une coïncidence sur 3 400 balises.
- ⇒ ⛔ **Cinquième demande d'un motif `bw-appariement-fcstagrume`, rien créé
  seul.**

#### Murphy — `agrume +48h` reste en TIMING, et les courtes étendent leur avance

- `agrume +48h` : r² +0,214 · biais cond. −0,280 · biais syst. −0,159 ⇒
  **SS −0,347 · TIMING (aucune pente n'y peut rien)**, idem `agrume_pi +48h`.
  **Identique au 21/11 à 0,003 près. Rien de neuf.**
- ⚠️ **Les échéances courtes sont PASSÉES EN POSITIF** : `agrume +6h` SS −0,039
  et `agrume_pi +6h` SS −0,024 restent négatifs, mais `agrume_court_w05 ±1h`
  **+0,052**, `agrume_quart_w05 ±3h` **+0,024**, `arome_r2 +6h` **+0,099**, et
  surtout **`bw_mix +6h` à +0,168 — le meilleur SS de tout le tableau.**
  ⓘ ⚠️ **À rapprocher des témoins du mélange ci-dessus, avec prudence** : Murphy
  dit que `bw_mix` est le mieux décomposé, les témoins disent qu'il perd de peu
  contre le meilleur membre *a priori*. **Les deux ne mesurent pas la même
  chose, et je ne les additionne pas.**
- ⓘ Duels : `agrume_pi ↔ bw_mix` reste **b_better** aux deux échéances (médiane
  +0,494 à +6 h, +0,550 à +24 h) ; `agrume ↔ agrume_pi` (+6 h) est **b_better**
  (médiane +0,016) ; `agrume ↔ arome_france_hd` et `arome_r2 ↔ arome_france_hd`
  restent **not_separable**. **Rien de neuf.**
- ⚠️ **Le cumul des duels est TRONQUÉ par la rétention (30 j)** : le « depuis la
  naissance de la paire » n'est plus vrai (cf. `duel.DUEL_DAYS`). **Relevé, non
  instruit.**
- ⓘ Décomposition de Murphy : **67 912** (balise × modèle × échéance) dont
  **65 208** décomposées, **266** balises tenues dehors.
- ⓘ Événements : 3 115 balises zonées, 1 228 cases fines dont **603 à moins de
  2 balises** (aucun événement retenu, faute de confirmation réseau) ;
  **37 670** combinaisons publiables, 31 453 écartées sous le quorum de 8 ;
  **40 030** lignes non publiées (familles hors `onset`, `drop`, `ramp`,
  `breeze_yield`).
- ⓘ Pression : 17 662 lignes, 712 points portent `pmsl`, **844 appariées**
  (médiane 18,0 km).

---

### 10. ✅ LES TICKETS — trois commentaires, et la panne d'hier était un artefact

**Le contrôle s'est tu (§2), donc la routine avait la place du jour sur les trois
motifs. Elle l'a prise, et c'est assumé** : j'avais les chiffres, la répartition
par étape, **et trois corrections de notes à verser**.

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
| **KAN-3** | Terminé / `done` | 44 | **45** | Yann Mottin, 18/11 |
| **KAN-4** | À faire / `new` | 62 | **63** | Yann Mottin, 18/11 |
| **KAN-5** | À faire / `new` | 45 | **46** | Yann Mottin, 18/11 |

⚠️ **Les trois portaient le même dernier commentaire du 18/11** : **les nuits du
19, 20 et 21/11 n'ont laissé aucune trace dans Jira.** Les commentaires de ce
matin sont les premiers depuis quatre jours.

**Ce qui a été dit, ticket par ticket :**

- **KAN-4 (mémoire)** — ⛔ **reste ouvert, 1 condition de fermeture sur 3.**
  Jalon **3 410 Mo inchangé (+610 au-dessus du seuil)** ⇒ 1ʳᵉ condition **NON** ;
  swap au pic **2 344,6 Mo et en HAUSSE de +272,3** ⇒ 2ᵈᵉ condition **NON** ;
  ✅ le contrôle se tait sur `bw-pente-memoire` ⇒ 3ᵉ condition **OUI**.
  **Commentaire posté** avec les trois conditions chiffrées, le coût par ligne
  (1 775,2 o, 3ᵉ nuit au-dessus de la bande), le changement d'ordre des jalons,
  les 62 jours sans déploiement, **et les deux corrections de bande du §3.**
- **KAN-5 (purge 57014)** — ⛔ **reste ouvert, compteur porté à 3/3 DANS LE
  TICKET.** **Commentaire posté** avec le bloc purge intégral, le tri des onze
  57014, le détail nuit par nuit du compteur (dont **le 19/11 explicitement NON
  compté**), les deux points de lecture encore ouverts, et la mise en garde sur
  `rpc/bw_character_avance`. ⛔ **Je n'ai pas fermé : c'est la décision de Yann,
  et la question est posée pour la 13ᵉ fois.**
- **KAN-3 (durée, « Terminé »)** — ⚠️ **la durée BAISSE ce matin**, donc la
  consigne (« si la durée AUGMENTE, commente ») **n'était pas déclenchée**.
  **J'ai commenté quand même, et voici pourquoi** : le **+492 s du 21/11**
  n'avait **jamais pu être inscrit** faute du canal Jira — c'était « la perte la
  plus concrète » de la session d'hier. **Commentaire posté** avec le +492 s
  rétabli, le −311 s du jour, la répartition par étape, les 86,7 % hors étapes,
  **les deux corrections vérifiées sur le registre**, la pente à −306 s/nuit, et
  l'explication de l'artefact Jira. ⛔ **Avis inchangé : NE PAS ROUVRIR sans
  Yann.** Rien n'a été demandé dans ce commentaire.
- ⛔ **Chien de garde (`10-timeout-s3.conf`) non touché**, et `proposition()` ne
  formule rien. ⚠️ **La marge à 32,32 % d'hier — maintenant vérifiée comme la
  plus basse à garde égal sur 65 nuits — est le chiffre qui justifiera un jour
  qu'on en parle.** Mais **la remontée du garde est un geste de Yann.**
- ✅ **Aucun ticket créé, fermé, rouvert ou transité. Aucun motif neuf créé** —
  et il y en avait **quatre** en attente de décision (`bw-glissant-sensibilite`,
  `bw-appariement-fcstagrume`, les témoins du mélange, et un éventuel motif
  `rpc/bw_character_avance`). **Tous reposés à Yann, aucun créé seul.**

#### ⛔→✅ La panne Jira du 21/11 : instruite et close

- **Le relevé qui tranche**, celui que la note du 21/11 demandait de faire en
  premier : `bw_jira_http` prend **quatre** arguments (méthode, chemin, corps,
  **fichier de sortie**). Le diagnostic d'hier l'appelait avec **trois**. Le
  `.cfg` portait alors `output = ""`, `curl` échouait **avant d'émettre**, et le
  `|| code="000"` de la ligne 170 rendait `000`.
- ✅ **Les deux pistes d'hier sont écartées, toutes les deux** : le jeton **n'est
  pas** expiré (GET `/myself` rend **HTTP 200** avec un `accountId` réel), et la
  construction du `.cfg` **n'est pas** en cause hors de `run.sh` — c'est
  **l'appel du diagnostic** qui était incomplet.
- ✅ **Conséquence rassurante** : le canal Jira du VPS **n'a jamais été muet**,
  donc **le contrôle de 07:30 n'a jamais été empêché d'écrire.** La crainte
  d'hier est levée.
- ⚠️ **Leçon à garder** : `bw_jira_http` **avale `stderr`** (`2>/dev/null`) et
  **rend `000` pour toute défaillance locale** — y compris un appel mal formé.
  ⓘ **Proposition pour Yann (non appliquée, ce serait une écriture)** : faire
  que `bw_jira_http` **refuse** un `$4` vide avec un message explicite, au lieu
  de rendre un `000` qui ressemble à une panne réseau. **Trois sessions ont
  perdu du temps sur ce `000`.**
- ⚠️ **Et une leçon de méthode** : hier j'ai écrit « Jira est injoignable » en
  m'appuyant sur un `curl` nu qui répondait 401. **Le bon réflexe aurait été de
  comparer l'appel du diagnostic à l'appel réel de `run.sh`, pas le serveur à
  lui-même.** ⇒ **Quand un outil maison rend un code que le réseau ne rend pas,
  soupçonner l'appel avant le réseau.**

---

### 11. Les dettes qui dorment

- ⛔ **`bw-model-oracle.service` : `failed`, mesuré ce matin ⇒ 21 jours** (depuis
  le 01/11 10:08:50 CET). **Dette non reprise, personne ne l'a regardée depuis
  le 12/11.** ⓘ Elle n'est pas dans le périmètre de cette routine, mais elle
  reste `failed` et je continue de la relever.
- ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** (lecture seule, 9 blocs,
  SQL Editor) **attend toujours d'être joué par Yann : 55ᵉ jour.** ⚠️ **Et il
  reprend du sens deux nuits de suite** : 12 puis **11** `57014` sur
  `rpc/bw_character_avance`, le niveau le plus haut jamais vu sur ce point
  d'appel. **C'est exactement le symptôme que ce diagnostic devait instruire.**
- `mutations_memoire` : **3 mutations non vues (2, 5, 13)**, dette antérieure,
  **inchangée** (rien dans le journal de cette nuit).
- ⓘ `bw-discord-bridge.service` : **actif** (pont Discord→Jira des forums).
- ⓘ Accumulateurs écartés : **5 383** (seconde inscription, lot L17) et **347**
  (antérieures à la naissance, lot L15-bis). Volumes habituels.

---

### 12. ⛔ L'HORAIRE DE LA ROUTINE — 7 h 12, mais le pont a tenu

| matin | retard |
|---|---|
| 16/11 | 6 h 12 |
| 17/11 | 4 h 45 |
| 18/11 | 7 h 43 |
| 19/11 | 5 h 03 |
| 20/11 | ⛔ **AUCUN TIR** |
| 21/11 | ⛔ **16 h 08** |
| **22/11** | ⛔ **7 h 12** (prévu 07:04:05, réel 14:16:05 UTC) |

- ⛔ **Septième matin de suite sans tir à l'heure.** Le retard revient dans la
  bande des 4 h 45 – 7 h 43 après la rupture de 16 h 08 d'hier, mais **il ne se
  corrige pas.**
- ⇒ **Sur sept matins : zéro à l'heure, cinq en retard de 4 h 45 à 7 h 43, un
  sans tir, un à 16 h 08.**
- ✅ **Le VPS, lui, est à l'heure et c'est VÉRIFIÉ** :
  `bw-model-controle.timer` LAST = `Sun 2026-11-22 07:31:05 CET`,
  NEXT = `Mon 2026-11-23 07:30:17 CET`, et le contrôle a bien parlé dans le
  journal à 07:31:05. ⇒ ⛔ **Le trou est entièrement côté planification de la
  routine.**
- ✅ **ET LE RETARD N'A RIEN COÛTÉ CETTE FOIS** : le tir est tombé à **15:16
  CET**, en pleine journée, et **le pont vers le Mac a tenu de bout en bout.**
  ⇒ ⚠️ **Cela conforte, sans le démontrer, l'hypothèse d'hier** : les coupures
  du pont des 19 et 21/11 sont arrivées sur des tirs **nocturnes** (00:08 CET
  pour le pire), et un Mac qui s'endort en est l'explication la plus simple.
  **Un tir tardif mais diurne ne casse rien. Un tir nocturne, si.**
- ⇒ ⚠️ **Le point reste à instruire, mais il perd de son urgence** : ce n'est pas
  le retard en soi qui coûte, c'est de tomber la nuit.

ⓘ **Piège d'horaire conservé** (il avait failli coûter une fausse conclusion
hier) : au-delà de 23:00 UTC, `journalctl --since today` est rendu **vide** parce
qu'on est déjà au lendemain en heure locale CET. **Utiliser `--since yesterday`
ou `--since "-18h"`.** ⓘ Ce matin à 14:16 UTC le problème ne se posait pas, et
`--since today` a bien rendu la ligne du contrôle.

---

### 13. La dette de miroirs et de notes — elle RECULE pour la première fois

⛔ **Étape 0 : aucun commit du jour dans aucun des deux dépôts** au moment du
tir. Dernier commit du dépôt serveur : **`cb7d119`, la note du 16/11** —
inchangé depuis six jours.

**État au moment du tir :**

| note | sur le disque | dans le projet |
|---|---|---|
| 17/11 | ✅ (non commitée) | ✅ |
| 18/11 | ✅ (36 048 o, 592 l.) | ⛔ **ABSENTE** |
| 19/11 | ⛔ absente | ✅ |
| 20/11 | ⛔ absente (pas de run) | ⛔ absente (pas de run) |
| 21/11 | ⛔ absente | ✅ |
| 26/10 | ✅ (non commitée) | ✅ |

**Ce que cette session a fait :**

- ✅ **Le 18/11 est DÉBLOQUÉ** : le pont a tenu, donc le fichier a été **stagé et
  passé à `project_write` par `local_path`** — **sans retranscription**, comme la
  méthode du 07/10 le prescrit. **Les 592 lignes n'ont pas traversé mon
  contexte**, donc aucun risque d'erreur subtile.
- ✅ **La note du jour** est écrite ici, puis déposée dans le projet par le même
  chemin.
- ✅ **Commit local depuis la RACINE du dépôt serveur** (jamais depuis un
  sous-dossier — cas documenté dans `BUGS.md`), **vérifié par `git log`** et non
  par l'absence d'erreur (leçon du 18/11).
- ✅ **Les deux fichiers temporaires de la session d'hier sont nettoyés** :
  `notes-projet/_tmp_jira_get.sh` et `notes-projet/_tmp_jira_diag.sh`.
- ⛔ **CE QUI RESTE : les miroirs des 19/11 et 21/11.** Ils existent **dans le
  projet** mais **pas sur le disque**, et les reconstituer demanderait de
  **retranscrire** leur texte depuis le document projet. ⛔ **Je ne le fais pas,
  et c'est délibéré — même raison qu'hier : un miroir subtilement faux serait
  pire qu'un miroir absent.** ⓘ **Le geste propre, pour Yann ou une session
  future** : exporter ces deux documents du projet vers des fichiers, puis les
  déposer dans `notes-projet/` et commiter. ⓘ Le **20/11 n'existe nulle part et
  n'existera jamais** : il n'y a pas eu de run.
- ⇒ **La dette passe de « trois écrits non commités + six absents + deux
  documents projet manquants » à « deux miroirs absents », tout le reste
  commité.** **Premier recul de cette dette depuis qu'elle est suivie.**

---

### 14. Les points ouverts — six tranchés, et ce qui attend Yann

**Tranchés ce matin :**

- ✅ **La panne Jira du 21/11 était un ARTEFACT du diagnostic** (§10). Le jeton
  est valide, le canal n'a jamais été coupé.
- ✅ **Les deux records annoncés hier sans vérification sont vérifiés** : la marge
  de 32,32 % **est** la plus basse à garde égal (65 nuits) mais **pas** du
  registre entier ; le bloc hors étapes du 21/11 **est** le plus haut (§2).
- ✅ **Le haut de bande du coût par ligne (1 744,4 o) n'était PAS celui du
  registre** mais celui d'octobre-novembre : septembre montait à 2 174,2 o (§3).
- ✅ **La « trajectoire monotone » de R2 est démentie** : 111,0 % → 107,5 % (§7).
  **Le niveau reste le fait, pas la pente.**
- ✅ **Le cri de position est bien à FRONT — démontré cette fois par un CRI** et
  non par un non-cri (§9), 23ᵉ vérification.
- ✅ **Le relevé catastrophique des témoins du mélange (21/11) était un effet de
  journée venteuse** : sur une journée calme, −8,5 % devient −0,7 % (§9).
- ✅ **Le recoupement `STATIC0491` position / appariement était une coïncidence**
  (§9) : elle a disparu de la liste des écarts en une nuit.

**Neufs :**

- ⚠️ **Le score par régime dépasse le rejeu d'archive** parmi les jalons (§3) —
  une nuit, rien à conclure.
- ⛔ **`rpc/bw_character_avance` : 12 puis 11 time-outs, le niveau le plus haut
  jamais vu sur ce point d'appel** (§6, §11). ⇒ **Faut-il son propre motif
  Jira ?** Question pour Yann, rien créé.
- ⚠️ **7 écarts de recalcul contre 4, tous `fcstagrume`** (§9) — le plus haut
  relevé.
- ⓘ **Proposition technique** : faire que `bw_jira_http` refuse un 4ᵉ argument
  vide au lieu de rendre `000` (§10). **C'est une écriture, donc c'est Yann.**
- ⚠️ **Le cumul des duels est tronqué par la rétention de 30 j** (§9) — relevé,
  non instruit.

**⛔ CE QUI ATTEND UNE DÉCISION DE YANN, par ordre de coût :**

1. ⛔ **R2 facture depuis douze nuits** (§7) — le seul point qui coûte de
   l'argent. Sort d'`agrume/pi` (+0,586 Go/mois, 39ᵉ nuit sans recul) et
   d'`agrume/grille` (5,323 Go figés).
2. ⛔ **KAN-5 est à 3/3 : fermer ou non** (§6, §10) — **13ᵉ fois posée.**
3. ⛔ **Des jalons de temps dans `run.sh`** (§2) — 7ᵉ fois en douze jours que la
   réponse est hors étapes et qu'on ne peut pas aller la chercher.
4. ⛔ **La ligne en tuple** (§3) — **62 jours** sans rien déployer côté mémoire.
5. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** (§11) — **55ᵉ jour**, et
   il reprend du sens.
6. ⛔ **Les six balises de position confirmées** (§9) — **46ᵉ jour** depuis le
   geste attendu ; `position_suspecte` + `position_note` par `.sql`.
7. ⛔ **`BW_DISCORD_WEBHOOK_URL`** (§8) — **72ᵉ jour**, et deux cris sont partis
   par un seul canal cette nuit.
8. ⛔ **L'horaire de la routine** (§12) — septième matin sans tir à l'heure.
9. ⛔ **Les quatre motifs demandés et non créés** : `bw-glissant-sensibilite`,
   `bw-appariement-fcstagrume`, les témoins du mélange, `rpc/bw_character_avance`.
10. ⛔ **La reformulation du critère `bw-regime-sensibilite`** (§4) : faut-il un
    niveau en plus de la dérivée ?
11. ⛔ **Le critère normalisé des témoins du mélange** (§9) — il bloque pour la
    5ᵉ fois, mais le dossier s'est adouci.
12. ⛔ **Les deux points de lecture du compteur KAN-5** (§6) : la sonde
    compte-t-elle ? une tranche rattrapée compte-t-elle ?
13. ⛔ **Le cri de position doit-il RECRIER** quand une balise reste confirmée ?
    (§9) — une balise l'est depuis 46 jours sans un mot.
14. ⛔ **L'oracle** (§11) — 21 jours en `failed`.
15. ⛔ **Les deux miroirs manquants (19 et 21/11)** (§13) — à exporter du projet.
16. ⛔ **`mutations_memoire`** : 3 mutations non vues, dette antérieure.

---

### 15. Hygiène de la session

- ✅ **VPS en LECTURE SEULE pleine et entière.** Aucun `systemctl
  start/restart`, aucun `daemon-reload`, aucun `enable`, aucun SQL joué, aucun
  rsync, rien écrit dans `~/balise-watch` ni dans `/etc`. Le
  `controle_quotidien.py --verbeux` est une lecture ; les seuls fichiers créés
  sur le VPS sont les `mktemp -d` que `bw_jira.sh` utilise lui-même pour ses
  appels HTTP, **effacés dans la même commande**.
- ✅ **Les seules écritures de cette session sont les TROIS COMMENTAIRES JIRA**,
  ce que la consigne autorise nommément. **Aucun ticket créé, fermé, rouvert ou
  transité.**
- ✅ **Aucun secret lu par valeur.** `~/.balise-watch-alertes.env` a été
  **sourcé**, jamais lu. Seuls ont été rapportés : des **noms** de variables
  (`BW_JIRA_*` présentes, `BW_DISCORD_WEBHOOK_URL` absente), des **longueurs**
  (URL 33, mail 17, jeton 192 caractères) et l'URL publique du serveur Jira. Le
  `.cfg` qui porte le jeton encodé n'a **jamais** été affiché, et le GET de
  diagnostic n'a rendu que `self` et `accountId`.
- ✅ **Chien de garde non touché**, et aucune remontée proposée (§2, §10).
- ✅ **Aucun `git push`.** Un commit **local** a été fait depuis la racine du
  dépôt serveur, et **vérifié par `git log`**.
- ✅ **Nettoyage fait** : les deux fichiers temporaires laissés par la session du
  21/11 sur le Mac sont supprimés (§13).
- ⛔ **Aucune décision prise seul.** Rien créé, rien fermé, rien rouvert ; le
  compteur KAN-5 a été **inscrit** dans le ticket (c'est un relevé) mais la
  fermeture qu'il autorise a été **laissée à Yann**. Les quatre motifs demandés
  restent non créés.
- ⚠️ **Trois notes antérieures ont été corrigées explicitement** (11/11, 21/11 à
  deux reprises) plutôt que silencieusement reprises. **« Une nuit ne fait pas
  une pente » a resservi quatre fois ce matin** : le swap, le score par régime,
  R2 et les témoins du mélange.
