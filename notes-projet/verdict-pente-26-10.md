# Verdict de pente du 26/10/2026 — ✅ **La purge a abouti et rattrapé le retard du 25/10 (16 tranches au lieu de 8).** ⛔ **Mais un défaut NEUF est démontré : l'échec de la sonde de purge n'arrive JAMAIS au contrôle de pente.** ✅ **Jalon mémoire au plancher des neuf nuits, durée en baisse : les deux alarmes d'hier retombent.**

Quatre faits, dans l'ordre d'importance. **(1)** La purge de
`model_score_zone` a **abouti** : 168 198 lignes en **16 tranches** — le
double de l'habituel — aucune tranche en échec, aucune mention « des lignes
RESTENT ». Le retard de la journée 2026-10-17 a été repris. **(2)** Mais la
**sonde** a bronché (essai 1/2), et surtout : son échec **n'est pas enregistré
dans `incidents`**, donc la branche que `controle_quotidien.constats()` lui
consacre est du **code mort** — démontré en jouant le motif de
`registre_nuit._INCIDENT` sur les trois formes de ligne. **(3)** Le jalon
mémoire tombe à **3 151 Mo**, le **point le plus bas des neuf nuits**, au
lendemain du record de 3 452 : le refus posé hier est validé en 24 h.
**(4)** La durée **baisse de 119 s** : la deuxième hausse annoncée possible
hier n'a pas eu lieu, et la réouverture de KAN-3 n'a pas lieu d'être.

⚠️ **Un seul témoin se dégrade, et il se dégrade pour la deuxième nuit
consécutive** : le gain du mélange contre le meilleur membre a priori
(−4,0 % puis **−2,2 %**), et l'excuse d'hier (« journée calme, peu à
gagner ») **tombe** : cette nuit l'erreur absolue remonte de 22 % et le gain
reste négatif. **Question posée à Yann, rien créé.**

## 08:11–08:40 (Paris, CET) — routine Balise Watch, run COMPLET

**Étape 0 : faite en entier.**

- `git log --oneline --since=midnight` dans `balise-watch-server` **et** dans
  `surveillance balise` : **aucun commit aujourd'hui** dans les deux dépôts
  ⇒ aucun autre run n'a tourné ce matin. Dernier commit serveur : `a74c626`
  (miroir de la note du 25/10) — le miroir d'hier est bien déposé.
- `claude/verdict-pente-26-10.md` **absent** du projet (`project_read` répond
  « No doc at… ») ⇒ cette note est une **création**, pas une fusion.
- `claude/verdict-pente-25-10.md` lu en entier.
- `notes-projet/README.md` relu : les quatre règles.
- ⛔ **Toujours en souffrance** : `verdict-pente-24-10.md` n'a **pas** de
  miroir git (confirmé par `ls` du dossier). Rien fabriqué après coup.

## 1. Le relevé de la nuit du 25→26/10

`lancement = timer` · `result = success` · `exec_status = 0` · `oom = 0`
Début 04:57:40, fin 06:23:26 (heure locale du VPS, CET).
En UTC le run part à **03:57:40 Z** contre 03:57:06 Z la veille — **34 s
d'écart**. Le contrôle est passé à 07:30:29 CET, suivant armé pour le
**27/10 à 07:30:19 CET**. Relevé **comparable** : le verdict porte.

| | 24/10 | 25/10 | 26/10 | Δ nuit |
|---|---:|---:|---:|---:|
| `duree_s` | 5 064 | 5 252 | ✅ **5 133** | ✅ **−119** |
| `cpu_s` | 3 982,9 | 4 144,7 | **4 021,5** | **−123,2** |
| `marge_s` | 3 036 | 2 848 | **2 967** | +119 |
| marge / garde (8 100 s) | 37,48 % | 35,16 % | **36,63 %** | +1,47 pt |
| étapes (somme) | 2 910,0 | 3 089,3 | **2 957,6** | ✅ **−131,7** |
| hors étapes | 2 154,0 | 2 162,7 | ⚠️ **2 175,4** | ⚠️ **+12,7** |
| `jalon_max_mo` | 3 411 | 3 452 | ✅ **3 151** | ✅ **−301 (PLANCHER)** |
| `mem_peak_mo` | 3 616,4 | 3 611,9 | **3 611,1** | −0,8 |
| `swap_peak_mo` | 2 541,0 | 2 491,2 | **2 398,9** | −92,3 |
| `swap_out_pages` | 2 737 964 | 2 573 946 | **2 521 164** | −52 782 |
| `n_57014` | 0 | 3 | **1** | −2 |
| `incidents` | 2 | 5 | **3** | −2 |
| `lignes_regime` | 137 769 | 138 279 | **139 112** | +833 |
| `lignes_score_zone` | 148 173 | 148 683 | **149 592** | +909 |
| `lignes_daily` | 68 608 | 68 009 | **65 089** | −2 920 |
| `lignes_glissant` | 10 404 | 10 404 | **10 480** | +76 |
| `balise_jours_rejeu` | 2 074 830 | 2 075 594 | **2 070 596** | −4 998 |

Les trois `incidents` sont **tous** de mémoire (rejeu d'archive 3 014, score
par régime 2 813, oubli de la fenêtre rejouée 3 151 Mo). ✅ **Les deux
incidents de purge du 25/10 ont disparu.**

Répartition par étape : `glissant` 993,0 → **992,5** (−0,5) · `regime`
1 685,7 → **1 591,7** (**−94,0**) · `stabilite` 328,8 → **293,4** (−35,4) ·
`rejeu` 81,8 → **80,0** (−1,8).

### Les deux rapports qui valent mieux que les valeurs brutes

**Coût par ligne rejouée** (`jalon_max_mo × 1048576 / balise_jours_rejeu`) :

```
16/10 1 701,4 o · 17/10 1 701,4 o · 18/10 1 706,1 o · 19/10 1 702,0 o
20/10 1 608,0 o · 21/10 1 726,1 o · 22/10 1 722,2 o · 23/10 1 621,3 o
24/10 1 723,8 o · 25/10 1 743,9 o · 26/10 1 595,7 o
```

⇒ ✅ **1 595,7 o est le PLANCHER de la série** (−148,2 o en une nuit), juste
après le plafond de la veille. La bande va désormais de **1 596 à 1 744 o** :
l'élargissement d'amplitude signalé depuis le 21/10 tient une **sixième**
nuit, et cette fois c'est son **bord inférieur** qui bouge — hier c'était le
supérieur. ⚠️ Sur onze nuits, toujours **aucune pente nette** dans un sens ni
dans l'autre.
ⓘ Et ce n'est **pas** un artefact de fenêtre : `balise_jours_rejeu` **recule**
de 4 998, donc le jalon baisse plus vite que la fenêtre, pas grâce à elle.

**Coût par ligne de `regime`** (`etapes_s.regime / lignes_regime × 1000`) :

```
19/10 12,37 ms · 20/10 13,13 ms · 21/10 12,14 ms · 22/10 12,59 ms
23/10 11,97 ms · 24/10 11,42 ms · 25/10 12,19 ms · 26/10 11,44 ms
```

⇒ ✅ **−6,2 % en une nuit**, après +6,7 % la veille. Le volume n'explique
rien : `lignes_regime` fait **+0,6 %** pendant que l'étape fait **−5,6 %**.
⇒ **critère `bw-regime-sensibilite` : retombe à 0 / 2.** La note du 25/10
annonçait « si la hausse se répète demain, le critère sera rempli et la
question sera posée à Yann » : **elle ne s'est pas répétée**. Rien posé,
aucune question, aucun motif.

**Calcul ou attente ?** La durée fait **−119 s** pendant que `cpu_s` fait
**−123,2 s** ⇒ la seconde d'horloge rendue **est** une seconde de CPU : c'est
du **calcul qui reflue**. Image en miroir du 25/10 (hausse de calcul), et
l'inverse du 23/10 (`cpu_s` −219,5 pendant que la durée **montait** : de
l'attente pure).

## 2. ✅ LE FAIT DU JOUR, versant favorable : la purge a abouti ET rattrapé

Le bloc purge, ligne par ligne :

```
06:23:02  ⚠️ purge model_score_zone : plus vieille journée illisible
          (essai 1/2 : {"code":"57014", "message":"canceling statement
          due to statement timeout"})
06:23:10  → purge model_score_zone : 168 198 ligne(s) effacée(s)
          en 16 tranche(s)
06:23:10  ⓘ purge model_character : rien avant le 2027-02-04 — aucune requête
```

Lecture, selon les règles établies depuis le 28/09 :

| test | verdict |
|---|---|
| tranche en échec | ✅ **✘ aucune** : pas une seule ligne `?as_of=eq.J&regime=eq.R` : HTTP 500. L'échec du 25/10 **ne se reproduit pas** |
| bilan chiffré | ✅ ✔ 168 198 lignes, **16 tranches** — le **double** des 8 habituelles ⇒ le retard du 2026-10-17 a été repris |
| « des lignes RESTENT » | ✅ ✘ **absent** de la ligne de bilan |
| sonde en défaut | ⚠️ **✔ essai 1/2 expiré** ⇒ l'absence de « RESTENT » est **moins concluante** cette nuit-là (règle du 28/09) |

⇒ ⚠️ **Ce que je peux dire** : la purge a abouti, aucune tranche n'a lâché, et
le journal ne porte **aucun signe** qu'il reste quelque chose en base.
⇒ ⛔ **Ce que je ne dis PAS** : que la base est propre. La sonde — qui est
justement ce qui lit la base **après** la purge — a bronché à son premier
essai. Seul un `select as_of, count(*) from model_score_zone group by as_of
order by as_of limit 5` le dirait, et **aucun SQL n'a été joué**.

### 2.1 Le volume — la mécanique d'auto-amplification se vérifie au chiffre près

```
24/10   138 331 lignes en  8 tranches, rien ne reste
25/10   108 479 lignes en  8 tranches, DES LIGNES RESTENT     (−29 852)
26/10   168 198 lignes en 16 tranches, rien au journal        (+29 867 / 24-10)
```

⇒ ✅ « **Chaque nuit vraiment ratée double la suivante** »
(`enquete-pente-10-09.md` §1.4) : **16 tranches au lieu de 8**, exactement le
double. C'est la vérification la plus nette qu'on ait eue de ce mécanisme.
ⓘ **Coïncidence numérique, donnée comme telle et NON comme une preuve** :
l'excédent de cette nuit sur le 24/10 (+29 867) tombe à **15 lignes** du
déficit de la veille (29 852). La journée purgée n'est pas la même ; je ne
prétends donc pas que la tranche manquante valait 29 852 lignes.

### 2.2 `n_57014 = 1` — et c'est la sonde, pas une tranche

Recherche élargie à **toutes les unités sur 24 h** : exactement **1**
occurrence de « 57014 », celle de la sonde à 06:23:02.

```
13/10 0 · 14/10 1 · 15/10 0 · 16/10 1 · 17/10 0 · 18/10 0 · 19/10 0
20/10 0 · 21/10 0 · 22/10 1 · 23/10 4 · 24/10 0 · 25/10 3 · 26/10 1
```

ⓘ Ni `model_verif_event` ni `rpc/bw_character_avance` n'ont bronché
(**79 742 lignes** écrites, **485 617 accumulateurs avancés sur 485 617**) :
**troisième nuit sans reproduction** du motif nommé le 23/10. ⇒ Toujours
**aucun motif Jira créé** pour eux, et l'argument pour attendre se renforce
encore.

### 2.3 ⛔ Compteur de fermeture KAN-5 : 0 / 3, INCHANGÉ

Le critère écrit est « **trois nuits consécutives sans 57014 dans le bloc
purge** ET avec un nombre de lignes lisible ». Le bloc en porte un, celui de
la sonde. Cette nuit ne compte donc **pas** comme nuit propre : le compteur
reste à **0 / 3** depuis la rupture du 25/10, qui avait mis fin à 17 nuits.

⚠️ **C'est une lecture stricte, et je l'assume comme telle.** Si la sonde ne
devait pas compter, le compteur serait à **1 / 3**. C'est une question posée
à Yann, pas une décision prise seul — et dans les deux cas la fermeture
reste hors de portée ce matin.

## 3. ⛔ LE FAIT DU JOUR, versant défavorable : l'échec de la SONDE n'arrive JAMAIS au contrôle

Le contrôle de **07:30:29 CET** n'a produit qu'une ligne :

```
2026-10-26T06:30:30Z rien à dire : pente plate ou négative, ou échéance hors horizon
```

Verbeux, relancé à la main en lecture seule :

```
ⓘ 88 relevé(s), 67 comparable(s) ; durée : 10 points, pente -119 s/nuit ;
  mémoire : 10 points, pente -188 Mo/nuit ; horizon 30 j ; seuil 2800 Mo
ⓘ rien à dire : pente plate/négative, ou échéance hors horizon
```

**Aucun constat de purge** — et cette fois, **au fond, le silence est juste**
(purge aboutie, pas de « RESTENT »). ⛔ **Mais il est juste par la mauvaise
porte, et c'est le défaut neuf du jour.**

### 3.1 La démonstration (lecture seule, code du VPS)

`controle_quotidien.constats()` **sait** distinguer la sonde de la tranche —
le code est explicite, et son commentaire aussi :

```python
# controle_quotidien.py:240-263
avertis     = [i for i in (releve_nuit.get("incidents") or [])
               if i.startswith("⚠️ purge ")]
tranches_ko = [i for i in avertis if "HTTP" in i and "illisible" not in i]
sonde_ko    = [i for i in avertis if "illisible" in i]
if not tranches_ko and not sonde_ko:
    return out
...
if not tranches_ko and sonde_ko and bilan and bilan.get("lignes") is not None:
    # Seule la sonde a bronché : la purge a abouti. Rien à crier —
    # mais la lecture de « rien ne RESTE en base » est, cette
    # nuit-là, moins concluante. Dit au journal, pas à Jira.
    return out
```

Or ce n'est **pas** le journal qui remplit `incidents`, c'est
`registre_nuit._INCIDENT` :

```python
# registre_nuit.py:122-124
_INCIDENT = re.compile(r"(⚠️ purge [^:]+ : HTTP \d+|⚠️ compte [^:]+ : HTTP \d+"
                       r"|SELF-TEST [A-Z ]+|⛔ [^—]{0,60}— AU-DESSUS DU SEUIL"
                       r"|Failed with result '[a-z-]+')")
```

La ligne de sonde n'a pas la forme « **: HTTP &lt;nombre&gt;** » : elle ne
correspond à **aucune** alternative. Vérifié en jouant le motif sur les trois
formes, avec le python du VPS :

```
PAS DE MATCH   ⚠️ purge model_score_zone : plus vieille journée illisible (essai 1/2 : …)
MATCH          ⚠️ purge model_score_zone (?as_of=…&regime=…) : HTTP 500
MATCH          ⚠️ purge model_verif_daily : HTTP 500
```

⇒ ⛔ **`sonde_ko` est TOUJOURS vide. La branche écrite pour la sonde est du
code mort.** Le relevé de cette nuit le prouve de lui-même : ses `incidents`
ne portent **que** les trois jalons de mémoire, aucun avertissement de purge,
alors que le journal porte bien la ligne de sonde. Le contrôle est donc sorti
par la toute première porte — « aucun avertissement de purge » — et **il n'a
même pas appris que la sonde avait bronché.**

### 3.2 Pourquoi ça compte, alors que cette nuit c'est sans conséquence

Une nuit où la sonde échoue à ses **DEUX** essais laisserait le contrôle
**entièrement aveugle** : pas d'avertissement dans `incidents`, donc pas de
constat, quoi que dise le bilan. Et la ligne de bilan pourrait n'omettre
« des lignes RESTENT » **que** parce que la sonde n'a pas pu lire la base.
C'est un **second chemin vers un faux silence**, indépendant de celui du
25/10.

### 3.3 Les DEUX correctifs — ⛔ aucun déployé, aucun écrit

Ce sont des **écritures dans le code**, donc c'est Yann qui tranche.

1. **(a) — proposé le 25/10, toujours entier.** `bilan_purge` rend un
   troisième champ (`restent`), et la condition de la ligne 254 devient
   « bilan chiffré **ET** rien ne reste ». Deux lignes, une entrée `BUGS.md`.
   **Sans lui, une purge qui laisse des lignes en base est muette côté Jira**
   — c'est exactement ce qui s'est passé le 25/10.
2. **(b) — NOUVEAU ce matin.** `registre_nuit._INCIDENT` reconnaît aussi la
   ligne de sonde, pour que `sonde_ko` cesse d'être vide. **Sans lui, la
   branche (a) ne sera jamais atteinte sur une nuit de sonde.** Une
   alternative à ajouter au motif, une entrée `BUGS.md`.

ⓘ Et le point accessoire du 25/10 tient toujours : `_RE_AVERTI` ne reconnaît
que `⚠️ purge model_score_zone`, donc un avertissement sur **une autre table**
(le `model_verif_daily` du 25/10) ne déplace pas le repère du « dernier
averti ».

ⓘ **Ce n'est toujours PAS une raison de retirer le correctif du 07/10** :
sans lui, KAN-5 recevrait « purge en échec » toutes les nuits où une tranche
est rejouée puis rattrapée, ce qui est le cas normal. Le correctif est bon ;
il lui manque **deux** tests.

## 4. ✅ Mémoire — le jalon au PLANCHER des neuf nuits, au lendemain du record

```
rejeu d'archive         3 029 → 3 014 Mo   (−15)    ⛔ au-dessus du seuil : +214
score par régime        2 901 → 2 813 Mo   (−88)    ⛔ au-dessus du seuil :  +13
oubli fenêtre rejouée   3 452 → 3 151 Mo  (−301)    ⛔ au-dessus du seuil : +351
```

```
18/10 3 393 · 19/10 3 381 · 20/10 3 193 · 21/10 3 424
22/10 3 412 · 23/10 3 210 · 24/10 3 411 · 25/10 3 452 · 26/10 3 151
```

⇒ ✅ **3 151 Mo est le point le plus BAS de la série.** Le plancher précédent
était 3 193 Mo (20/10) : il est enfoncé de 42 Mo. **Deux nuits consécutives
portent le MAXIMUM et le MINIMUM de la série**, 301 Mo d'écart.

✅ **Le refus posé hier est validé en vingt-quatre heures.** La note du 25/10
écrivait, au matin du record : « un record n'est pas une pente — à revérifier
demain, et c'est tout ce que ce point autorise ». Vérifié : le record est
effacé dès la nuit suivante.
⚠️ **Et la lecture symétrique vaut tout autant** : ce plancher n'est **pas**
une baisse de fond. Neuf nuits, trois montées, trois descentes, **aucune
pente nette**. Ce serait l'erreur déjà commise les 05/10 (à la hausse),
06/10 (à la baisse) et 21/10 — elle n'est pas commise ici.

### 4.1 L'estimateur de pente, sixième matin contradictoire

| matin | pente affichée | échéance annoncée |
|---|---:|---|
| 21/10 | −22 Mo/nuit | 18/11 |
| 22/10 | −12 Mo/nuit | 12/12 |
| 23/10 | −188 Mo/nuit | **25/10** ⇒ démenti dès le 24/10 (+201 Mo) |
| 24/10 | −12 Mo/nuit | ≈ 14/12 |
| 25/10 | −12 Mo/nuit | ≈ 18/12 — **le matin d'un record de +41 Mo** |
| 26/10 | **−188 Mo/nuit** | hors horizon — **le matin d'une chute de −301 Mo** |

⇒ Il affiche **−188 Mo/nuit** le matin d'une chute de 301 Mo : il ne la voit
pas davantage qu'il n'avait vu le record. C'est le **25ᵉ centile des
différences**, qui ignore par construction les deux plus grosses variations.
Conclusion posée le 23/10, répétée les 24 et 25/10, **confirmée une
quatrième fois** : **cet estimateur n'est pas utilisable en prévision** sur
cette série. ⓘ L'échéance étant hors horizon (30 j), le contrôle se tait — et
sur ce point précis **il a raison de se taire**.

### 4.2 ⚠️ Bornes de lecture, pour ne pas surjouer dans l'autre sens

`mem_peak` à **3 611,1 Mo est strictement plat** (−0,8 Mo) : le pic du
processus n'a pas bougé d'un pouce, c'est **le jalon seul** qui recule. Et le
swap au pic à **2 398,9 Mo n'est pas un plancher** (2 180,7 Mo le 23/10) ; il
baisse de 92,3 Mo, et `swap_out_pages` de 52 782 pages. ⇒ **Le mouvement de
cette nuit porte sur le JALON, pas sur l'empreinte globale.**

### 4.3 Le remède, inchangé — et toujours le seul à la bonne échelle

La **ligne en tuple** (§2.6 de l'enquête du 10/09) : ≈ **−1 030 o/ligne**,
soit ≈ **−2 034 Mo** sur les 2 070 596 balise-jours rejoués de cette nuit — à
comparer aux **351 Mo** qui séparent le jalon du seuil. ⛔ **Rien de déployé
côté mémoire depuis `af25efb` (21/09) — 35ᵉ jour.** ⚠️ L'élagage de `units`
avait rendu −124 Mo au lieu de −1 500 : les gains sont dans la **structure**.
La mesure `tuple` vs `namedtuple` à la sonde reste le préalable.

## 5. ✅ Durée — −119 s, et la deuxième hausse n'a PAS eu lieu

```
            étapes     hors étapes   total
24/10      2 910,0       2 154,0     5 064
25/10      3 089,3       2 162,7     5 252
26/10      2 957,6       2 175,4     5 133
Δ nuit       −131,7         +12,7     −119
```

⇒ ✅ **La baisse est ENTIÈREMENT dans les étapes** : −131,7 s d'étapes pour
−119 s au total, dont **71 % dans `regime` seul** (−94,0 s). Image en miroir
exacte du 25/10 (+179,3 dans les étapes, dont +113,0 dans `regime`).

### 5.1 ⚠️ Le seul point qui ne rend rien : le bloc hors étapes

```
2 154,0 (24/10) → 2 162,7 (25/10) → 2 175,4 (26/10)      +8,7 puis +12,7
```

Classement sur les **67 relevés comparables** :

```
1.  23/10   2 361,5 s
2.  18/09   2 254,2 s
3.  01/10   2 219,7 s
4.  26/10   2 175,4 s   ← cette nuit
5.  25/10   2 162,7 s
6.  24/10   2 154,0 s
médiane    ≈ 1 960 s  (1 960,4 s relevés sur 66 comparables le 25/10)
```

⚠️ **Trois nuits consécutives au-dessus de 2 150 s, et quatre des six
premières places sont les quatre dernières nuits.** Ce n'est **pas encore une
pente** — trois points, deux hausses de 9 et 13 secondes — mais ce n'est
**plus** le « pic d'une nuit » décrit le 24/10, et c'est le seul endroit du
run qui ne rend rien ce matin.
⛔ Ce bloc n'est **pas instrumenté** (publication, Murphy, événements,
pression, duels, purge). La demande de **jalons de temps dans `run.sh`**
passe donc de ⬇️ « utile sans urgence » à ⬆️ **« utile »**. C'est une
**écriture** : non faite.

### 5.2 Bornes de lecture, et le garde

⚠️ 5 133 s n'est ni un record ni un plancher — le maximum des comparables
reste **5 318 s (10/10)**. La marge remonte à **36,63 %** et quitte le
voisinage de son plancher de série (34,57 %, le 23/10).
⚠️ **Une nuit ne fait pas une pente, deux non plus** : 23/10 **+58**, 24/10
**−236**, 25/10 **+188**, 26/10 **−119**. **Solde des quatre nuits : −167 s.**

⛔ **Remontée du chien de garde : NON LANCÉE et NON PROPOSÉE.**
`controle_quotidien.proposition()` ne se déclenche pas (pente négative,
échéance hors horizon). La forme reste connue : écrire la mesure dans
l'en-tête de `10-timeout-s3.conf` (135 → 140/145 min), déployer, vérifier par
`systemctl show`. **C'est Yann qui décide et qui lance.** Avec 2 967 s de
réserve sur 8 100, aucune urgence mécanique.

ⓘ Rappel, qui vaut pour KAN-3 : la pente du contrôle est le **25ᵉ centile des
différences**. Elle n'a vu ni le +153 s du 01/10, ni le +336 s du 06/10, ni
le +70 s du 07/10, ni le +188 s du 25/10. Ce matin elle affiche −119 s/nuit,
ce qui pour une fois ne contredit rien.

## 6. ⚠️ LE SEUL TÉMOIN QUI SE DÉGRADE, et il le fait deux nuits de suite

```
⛔ témoins du mélange : sur 6 895 balise-jours×échéance, le mélange fait
   7,4695 km/h contre 7,3116 pour le meilleur membre a priori
   (gain −2,2 %, mélange devant dans 45,0 % des cas) ;
   contre la moyenne UNIFORME, sur 1 105 : 7,2026 vs 7,5364 (gain +4,4 %)
```

Série du gain contre le **meilleur membre a priori** :

```
−0,6 % (07/10) · +2,5 · +1,7 · −0,3 · +0,9 · −0,9 · +0,1 · +0,8
· −4,0 % (25/10) · −2,2 % (26/10)
```

⇒ ⛔ **Deux points négatifs CONSÉCUTIFS, et ce sont les deux plus mauvais de
la série.** La part « devant » reste sous la barre : 44,1 % puis **45,0 %**.

⛔ **Et l'argument qui amortissait le point d'hier TOMBE.** La note du 25/10
pondérait le −4,0 % ainsi : « l'erreur absolue retombe de 7,83 à 6,11 km/h
(−22 %) — journée beaucoup plus calme, et le mélange perd justement quand il
y a peu à gagner ». Cette nuit l'erreur absolue **remonte** de 6,11 à
**7,47 km/h (+22 %)** — journée bien plus venteuse — et **le gain reste
négatif**. L'explication par le calme ne tient donc pas sur ce point-ci.

⚠️ **À pondérer tout de même, dans l'autre sens** : le gain contre la moyenne
**uniforme** tient toujours (**+4,4 %**, après +5,9 % hier), donc le mélange
reste meilleur que la pondération naïve ; il n'est pas « cassé », il perd son
avance sur le meilleur membre choisi a priori. Et deux points sur dix, même
consécutifs, ne sont pas une pente.

⇒ ❓ **QUESTION POSÉE À YANN, RIEN CRÉÉ.** La consigne dit « si la série
confirme, demander à Yann s'il veut un motif Jira ». **La série vient de
confirmer** : deux nuits consécutives, les deux pires de la série, et
l'explication par la météo écartée par les chiffres. ⇒ **Veux-tu un motif
`bw-melange-sans-gain` ?** Je ne l'ai pas créé — et je le reverrai demain
dans les deux cas.

## 7. R2 — le total BAISSE pendant que l'accumulation continue : 7ᵉ vérification

```
26/10   10,312 Go   (103,1 %)   ⛔ DÉPASSÉ de 312 Mo   7 035 objets
25/10   10,363 Go   (103,6 %)   ⛔ DÉPASSÉ de 363 Mo   6 980 objets
```

⇒ ⛔ **−51 Mo, mais +55 objets.** C'est le mécanisme du §7.1 du 24/10,
vérifié une **septième** fois, et dans le sens « rassurant » cette fois : *le
total du compte n'est pas un indicateur de l'accumulation.* Le total recule
de 51 Mo et **rien ne va mieux**.

```
            agrume/pi            agrume/grille        arome/rafale  arome/sol
25/10   1,628 Go  3 669 obj    5,366 Go  772 obj      0,902 Go      0,631 Go
26/10   1,649 Go  3 717 obj    5,323 Go  766 obj      0,883 Go      0,616 Go
Δ         +21 Mo     +48 obj     −43 Mo   −6 obj        −19 Mo        −15 Mo
```

⇒ ⛔ **`agrume/pi` fait +48 objets exactement pour la TREIZIÈME nuit
consécutive**, sans un seul recul. Pente affichée du préfixe : **+0,579
Go/mois**, contre **+0,047 Go/mois** pour le total du compte (hier +0,077).
⛔ Le point 6 de la liste (borner à zéro les pentes négatives dans
`audit_r2.py`) reste **entier**, et l'écart entre les deux pentes s'élargit :
les fenêtres glissantes affichent −0,364, −0,282, −0,090 et −0,047 Go/mois,
et c'est ce qui tire la pente du total vers zéro. Une **écriture**, non faite.

### 7.1 ✅ `agrume/grille` : la question d'hier est tranchée — c'était un à-coup

Le 25/10, `agrume/grille` avait gagné 6 objets et 43 Mo après **onze nuits
strictement inchangé**, et la note concluait : « à revérifier demain pour
savoir si c'est une reprise de production ou un à-coup ». ⇒ ✅ **Réponse :
un à-coup.** Retour **exact** à 5,323 Go et **766 objets**, la valeur des
onze nuits précédentes, et toujours **766 / 766 réclamées**.
⇒ `agrume/pi` reste le coupable du dossier R2 ; **`agrume/grille` reste hors
de cause**, et il l'est maintenant par deux mesures au lieu d'une.

### 7.2 ⛔ L'écart non réclamé grossit au rythme exact de l'accumulation

```
│ agrume/pi/grille/                        19 présentes /   19 réclamées   ✓
│ agrume/pi/rafraichissement/              28 présentes /   28 réclamées   ✓
```

47 objets couverts sur **3 717** ⇒ **3 670 objets non réclamés par aucun
index** (3 622 hier). **+48 par nuit, exactement le rythme d'accumulation.**
ⓘ Ce n'est pas la preuve qu'ils sont orphelins ; c'est la constatation qu'on
n'en sait rien. **L'inventaire reste le geste à faire avant toute rétention.**

### 7.3 ⓘ `bw-garde-fou-r2.service` est `failed` pour la 11ᵉ fois — toujours PAS une panne

```
⚠️  palier gratuit DÉPASSÉ : 10.31 Go sur 10 Go — R2 facture déjà
   run garde-fou-r2 en ÉCHEC (code 1, 5s) — 11 consécutif(s)
```

La démonstration du 21/10 tient : `code 1` veut dire « j'ai quelque chose à
dire ». ⇒ **rien à corriger.** Et **deux cris partent pour le même fait**
(avertissement R2 + alerte générique « service en échec »).

## 8. ✅ Position — 4 confirmées → 3, un cri EST parti : le « à front » vérifié sur un DÉPART

```
⛔ position : 17 balise(s) divergent du gel (10 j lus), dont 3 CONFIRMÉE(S)
   ⛔ pioupiou:2171          38 915 m · 10 j · nœud + profil CHANGENT
   ⛔ pioupiou:84             9 748 m · 10 j · nœud + profil CHANGENT
   ⛔ infoclimat:STATIC0491   1 159 m · 10 j · nœud 0,01 CHANGE
⛔ position : 3 balise(s) CONFIRMÉE(S) — cri déposé pour envoi
```

**`pioupiou:367` (6 764 m) est passée de 10 j à 9 j** et quitte les
confirmées. Le cri le dit explicitement :
« *pioupiou:367 : rentrée dans l'ordre (le référentiel et le gel se sont
rejoints, ou la balise n'est plus vue)* ».

⇒ ✅ **7ᵉ vérification du mécanisme « à front, pas à état » — et la première
sur un DÉPART.** Les six précédentes étaient toutes de la forme « liste
identique ⇒ pas de cri ». Cette nuit la liste **change par soustraction**, et
le cri part : `cri déposé pour envoi`, puis `ⓘ push parti (webhook, HTTP 200)`
à 05:23:24 Z, puis un mail `smtpstatus=250`. **Le front se déclenche donc
aussi quand une balise sort, pas seulement quand une entre.**
ⓘ La question du 01/10 reste ouverte — faut-il qu'il recrie à état constant ?
— mais elle se pose maintenant avec un mécanisme mieux compris.

⚠️ **`pioupiou:1378` reste bloquée à 9 j pour la QUATRIÈME journée**, écart
inchangé à **340 941 m**. Elle re-clignote, donc **le compteur de jours ne la
confirmera jamais seule.** 341 km n'est pas un décalage de coordonnées
plausible : candidate nette « AUTRE balise », à trancher à la main.

ⓘ **Les onze balises à 4 j hier sont toutes à 5 j** (327, 1749, 1568, 1558,
70, 1724, 1715, 1435, 175, 2058, 633) : la fenêtre se remplit, aucune n'a
disparu — elles atteindraient 10 j le **31/10**. Et `mf:05170001` passe de
1 à **2 j** (330 m) : rien à en conclure.

## 9. Les trois correctifs du 07/10 — verdict correctif par correctif

| correctif | verdict du 26/10 |
|---|---|
| **1. webhook `--ipv4`** | ✅ **tient.** Deux `ⓘ push parti (webhook, HTTP 200)` — 05:23:24 Z (position) et 05:23:32 Z (garde-fou R2) — chacun suivi d'un mail `smtpstatus=250`. **Aucun HTTP 429 ntfy** : recherche dédiée sur 24 h, les 429 du journal viennent **tous** de `run-ingest-pi.sh` / `run-ingest-pi-rafale.sh` (quota de l'API aromepi), sans rapport. Volume du jour : **2 pushes**, dans la fourchette normale de 2 à 7 ⇒ aucun runner qui s'emballe. |
| **2. garde-fou des deux jetons** | ✅ **tient** mécaniquement : le contrôle de 07:30:29 s'est tu, aucun jeton posé, aucun doublon possible. `controle_quotidien.sh` conserve son `$ETAT` — **non touché**. |
| **3. rejeu de purge ≠ échec** | ⓘ **ni confirmé ni mis en défaut cette nuit.** Il s'est tu, et le silence était juste au fond — mais il s'est tu **avant** d'atteindre sa propre logique, par la porte « aucun avertissement de purge » (§3). Son faux négatif du 25/10 reste **entier et non corrigé**, et un **second** chemin vers un faux silence est maintenant démontré (§3.2). |

## 10. Les autres témoins

- ✅ **La journée AROME/R2 perdue du 25/10 se lit exactement où elle était
  annoncée.** Le §6 du 25/10 écrivait : « `arome_r2` est l'un des modèles des
  duels suivis (n = 17 135) ; la journée du 25/10 lui manquera, et ça se
  verra dans le relevé de demain ». ⇒ **Vérifié au mot** : le duel
  `arome_r2 ↔ meteofrance_arome_france_hd (+6 h)` porte **n = 16 569**
  (−566) **sur 29 j**, fenêtre **2026-09-26→2026-10-24** quand tous les
  autres duels vont jusqu'au **2026-10-25**. Le verdict ne change pas
  (médiane +0,092, IC95 [+0,070 ; +0,114] → `b_better`).
- ✅ **Et l'incident ne s'est PAS reproduit ce matin** : le workflow
  `arome-wind.yml` a été déclenché à 06:56:07 CET (**HTTP 204**), aucun échec,
  aucun cri, aucune ligne « les tuiles en ligne portent le run… ». ⇒
  L'hypothèse du changement d'heure (§6 du 25/10) tient : un coup unique. ⓘ
  Hors mission, et je n'ai pas examiné l'Action elle-même.
- ⚠️ **Témoin du corrigé : 27,1 pt** (27,6 hier), sur 8 593 balise-jours —
  vrai antécédent **+16,5 %**, autre balise **−10,6 %**. Série de la part
  site : 24,1 (18/10) → 22,9 → 18,0 → 16,6 → 23,3 → 20,4 → 27,8 → 27,6 →
  **27,1 pt**. Version FIN, part secteur+heure : 14,3 → 12,7 → 8,5 → 9,8 →
  10,5 → 12,6 → 12,2 → 13,3 → **13,4 pt** (6 374 balise-jours). ⓘ **Ça
  oscille**, comme conclu les 22, 23, 24 et 25/10. **Rien à surveiller.**
- ⚠️ **Écarts du recalcul indépendant : 5** (7 le 25/10, 4 le 24/10, 7 le
  23/10). Série : 3 · 5 · 4 · 7 · 4 · 7 · **5** ⇒ **elle va de 3 à 7 et
  revient** ; rien à en tirer. ⓘ **La nuance du 25/10 se répète** : **quatre
  des cinq** portent `0 h appariées ici (< 6)` et non `1 h` — soit **10 sur
  12** en deux nuits. Même signature de fond (« la base porte une ligne »),
  récurrente, antérieure — mais le `0 h` s'installe et mérite d'être
  resuivi.
- ⓘ **Écart des deux mélanges** : `mse_comb` 17,841 contre `mse_comb_vec`
  17,841 (**+0,00 %**) — les deux chemins restent confondus.
- **Duels** : `agrume ↔ agrume_pi (+6 h)` n = 7 160, médiane +0,009 →
  `b_better` · `agrume_pi ↔ bw_mix (+6 h)` n = 7 115, médiane +0,421 →
  `b_better` · `agrume ↔ meteofrance_arome_france_hd (+6 h)` médiane −0,001,
  IC95 [−0,002 ; +0,001] → **`not_separable`** · `agrume_pi ↔ bw_mix (+24 h)`
  n = 7 102, médiane +0,506 → `b_better`. Cumul toujours **tronqué par la
  rétention 30 j** (dette connue, `duel.DUEL_DAYS`).
- **Murphy** : 66 269 triplets, **63 942** décomposés, 266 balises dehors.
- **Volumes de la nuit** : 65 089 agrégats quotidiens (−2 920), **79 742**
  `model_verif_event` (contre 69 053 — journée plus chargée : 3 695 balises
  observées contre 3 688, 1 421 cases fines contre 1 414), **485 617**
  accumulateurs avancés sur 485 617, `model_events.json` 9 734 Ko,
  `model_scores.json` 131 080 Ko. **797 752 lignes écrites en base**
  (782 776 la veille).
- **Second canal du téléphone (Discord)** : ⛔ **`BW_DISCORD_WEBHOOK_URL`
  toujours ABSENTE** du `.env` (recherche sur le **nom seul**, `grep -c` = 0,
  aucune valeur lue). Aucun `ⓘ push Discord parti` au journal — cohérent.
  **45ᵉ jour.** ⓘ *Mea culpa d'outillage* : j'ai d'abord cherché
  `installer-webhook-discord.sh` **sur le VPS**, où il n'a jamais eu à être —
  il est sur le Mac. Corrigé, et noté ici pour que la prochaine session ne
  refasse pas la même erreur.
- **`mutations_memoire`** : ⓘ **aucune ligne au journal cette nuit non plus**
  (`grep -c` = 0) — rien conclu : la dette de 3 mutations non vues (2, 5, 13)
  est reportée telle quelle.
- ⓘ `bw-model-oracle.service` : **non examiné ce matin, hors mission.** Je ne
  dis pas qu'il va mieux, je dis que je n'ai pas regardé.

## 11. ✅ Les tickets — trois commentaires postés, aucun ticket touché

**États revérifiés par GET AVANT toute écriture :**

```
KAN-3 | Terminé | done | updated 2026-10-25T08:30:04+0100 | 31 comm.
KAN-4 | À faire | new  | updated 2026-10-25T08:30:03+0100 | 45 comm.
KAN-5 | À faire | new  | updated 2026-10-25T08:28:54+0100 | 28 comm.
```

⇒ ✅ Les trois `updated` sont exactement ceux laissés par le run du 25/10 :
**aucun tiers n'a écrit depuis**, pas de collision.

**Vérifié par GET APRÈS écriture :**

```
KAN-3 | Terminé | done | updated 2026-10-26T08:35:57+0100 | 32 comm.  (+1)
KAN-4 | À faire | new  | updated 2026-10-26T08:34:47+0100 | 46 comm.  (+1)
KAN-5 | À faire | new  | updated 2026-10-26T08:33:40+0100 | 29 comm.  (+1)
```

⇒ ✅ **+1 chacun, exactement** : aucun doublon, et **aucun changement
d'état**.

| ticket | ce qui a été posté | état |
|---|---|---|
| **KAN-5** | Le bloc purge ligne par ligne ; purge **aboutie**, 168 198 lignes en **16 tranches** (le double), **aucune** tranche en échec ; la réserve de la sonde et ce qu'elle interdit de conclure ; le compteur **0 / 3 inchangé**, avec sa raison et la question qu'elle soulève ; `n_57014 = 1`, la sonde ; et le **défaut neuf démontré**, code des deux fichiers cité et résultat du motif joué sur les trois formes de ligne ; les **deux** correctifs (a) et (b), non déployés ; quatre questions. | ✅ **posté ×1** — reste **ouvert** |
| **KAN-4** | Les trois jalons et leurs deltas ; **3 151 Mo = plancher des neuf nuits au lendemain du record**, et le refus du 25/10 validé en 24 h ; coût par ligne rejouée **1 595,7 o = plancher de la série**, avec la démonstration que ce n'est pas un artefact de fenêtre (`balise_jours_rejeu` recule) ; sixième matin contradictoire de l'estimateur ; les **trois conditions de fermeture** (muet ✔, plafond ✘ **+351**, swap ✘ **2 398,9 Mo**) ⇒ **non réunies** ; le remède tuple à ≈ −2 034 Mo, **35ᵉ jour** ; un calcul à taux constant donné **et** réfuté. | ✅ **posté ×1** — reste **ouvert** |
| **KAN-3** | **Commenté** (canal délibéré) pour **refermer la question posée le 25/10** : pas de deuxième hausse. −119 s, solde de quatre nuits **−167 s**, marge **36,63 %**, répartition par étape, découplage temps/volume, critère `regime` retombé à **0 / 2**, le rappel du 25ᵉ centile, la remontée du garde **décrite sans être demandée**, et la seule réserve (bloc hors étapes, 3ᵉ nuit > 2 150 s, non instrumenté). **Avis donné : NE PAS rouvrir.** ⛔ **Non rouvert, non transité** : reste « Terminé ». | ✅ **posté ×1** — reste **Terminé** |
| `bw-melange-sans-gain` | ⛔ **non créé.** Question posée à Yann (§6). | — |
| `bw-r2-palier` | ⛔ **non créé.** Décision de Yann. | — |
| motifs `model_verif_event` / `bw_character_avance` | ⛔ **aucun motif créé** — troisième nuit sans reproduction. | — |
| `bw-regime-sensibilite` | ⛔ **non posé**, critère **retombé à 0 / 2**. | — |
| motif pour la purge | ⛔ **aucun motif neuf** : le motif existe, c'est **KAN-5**, et il est ouvert. | — |

ⓘ **Pourquoi `bw_jira_commenter` trois fois et `bw_jira_signaler` zéro fois** :
le contrôle s'est tu ce matin, donc le jeton du jour était libre — mais
`bw_jira_signaler` aurait **créé un ticket neuf** sur un motif « Terminé »
(KAN-3, puisque `bw_jira_chercher` filtre sur `statusCategory != Done`), et
sur les deux autres il n'apportait rien de plus. `bw_jira_commenter` prend une
**clé**, ne cherche rien, ne crée rien, ne touche pas au jeton du jour. C'est
le choix assumé de l'arbitrage du 07/10, et il se dit ici comme il doit.

## 12. ⓘ Horaire de la routine — ✅ à l'heure, TROISIÈME matin de suite

Programmée pour **07:09:05 UTC**, première commande jouée à **07:11:27 UTC**
(08:11:27 CET) : **≈ +2 min**.

```
15/10 +7 h 37 · 16/10 +4 h 03 · 17/10 +1 h 56 · 18/10 +1 h 39 · 19/10 +7 h 43
20/10 +3 h 41 · 21/10 +8 h 50 · 22/10 +4 h 23 · 23/10 +4 h 21 · 24/10 +0 h 02
25/10 +0 h 01 · 26/10 +0 h 02
```

✅ **Trois matins nets d'affilée, après dix de dérive.** ⚠️ Trois ne font pas
encore une correction définitive, mais c'est la meilleure série du mois.
ⓘ Le VPS est à l'heure lui aussi : notation à 04:57:40 CET (= 03:57:40 Z,
34 s après l'instant UTC de la veille), contrôle à 07:30:29 CET, **timer
suivant armé pour le 27/10 à 07:30:19 CET**.

## 13. Décisions en attente de Yann — la liste à jour

0. ⛔ **Reste en souffrance** : la note du **24/10 n'a toujours pas de miroir
   git**. Rien fabriqué après coup — dis-moi si tu le veux, je recopierai le
   document projet du 24/10 dans `notes-projet/` en le datant honnêtement.
1. ⛔ **NOUVEAU : le deuxième défaut de lecture de la purge** (§3.3 b).
   `registre_nuit._INCIDENT` n'enregistre pas la ligne de sonde, donc la
   branche `sonde_ko` de `constats()` est du **code mort**. **À corriger avec
   (a), pas à la place de (a)** : séparément, aucun des deux ne suffit.
2. ⛔ **Le défaut de lecture de `bilan_purge`** (§3.1 du 25/10, toujours
   entier). Deux lignes, une entrée `BUGS.md`. **Sans elle, une purge qui
   laisse des lignes en base est muette côté Jira.**
3. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** — **28ᵉ jour** sans
   être joué. ⬇️ **Son urgence redescend d'un cran par rapport au 25/10** : la
   purge a abouti cette nuit et a rattrapé le retard. Mais il reste écrit pour
   ce cas exact, et le cas s'est produit avant-hier. Lecture seule, 9 blocs,
   SQL Editor ; correctifs candidats (ANALYZE / VACUUM / autovacuum par
   table) en commentaire.
4. ⓘ **Un `select as_of, count(*) from model_score_zone group by as_of order
   by as_of limit 5`** dirait si quelque chose reste du 2026-10-17. ⬆️ **Son
   intérêt MONTE** : c'est la seule façon de lever la réserve de la sonde
   (§2). **Aucun SQL joué sans ton accord.**
5. ❓ **NOUVEAU : veux-tu un motif `bw-melange-sans-gain` ?** (§6) Deux nuits
   négatives consécutives, les deux pires de la série, et l'explication par
   la météo écartée par les chiffres. **Rien créé.**
6. ⛔ **R2 : rétention sur `agrume/pi`** — **+48 objets chaque nuit, treize
   nuits d'affilée, sans un seul recul**. ⚠️ Et ne pas se laisser tromper par
   le total : il a monté de 93 Mo hier et baissé de 51 Mo aujourd'hui sans
   que l'accumulation change d'un objet (§7).
7. ⛔ **Inventaire des 3 670 objets de `agrume/pi` que l'index ne réclame
   pas** (sur 3 717). À faire **avant** toute rétention.
8. ⛔ **Mémoire : la ligne en tuple** (≈ −1 030 o/ligne, ≈ −2 034 Mo). **35ᵉ
   jour sans rien de déployé** depuis `af25efb`. Porte de sortie de KAN-4 —
   et le recul de cette nuit ne la remplace pas : le jalon est toujours à
   +351 Mo du seuil.
9. ⛔ **Pente d'`audit_r2.py`** : borner à zéro les pentes négatives des
   préfixes à fenêtre glissante (§7). Une ligne, mais c'est une **écriture**,
   et l'écart entre +0,047 et +0,579 Go/mois s'élargit.
10. ⬆️ **Jalons de temps dans le bloc hors étapes de `run.sh`** — passe de
    « utile sans urgence » à **« utile »** : trois nuits consécutives
    au-dessus de 2 150 s, quatre des six premières places sur 67 (§5.1).
11. ⛔ **Motif `bw-r2-palier`** — non créé, ton accord requis.
12. ⛔ **Les 3 cas de position confirmés** (§8) : trancher, puis
    `position_suspecte` + `position_note` par `.sql`. ⚠️ Et
    **`pioupiou:1378`** : 341 km, bloquée à 9 j **quatre jours de suite**
    parce qu'elle clignote — elle ne se confirmera jamais seule. ⓘ Les onze
    balises à 5 j atteindraient 10 j le **31/10**.
13. ⓘ **Fermeture de KAN-5** : hors de portée, compteur 0 / 3. ❓ Sous-question
    posée en §2.3 : **la sonde doit-elle compter** dans le critère des trois
    nuits propres ?
14. ⓘ **Réouverture de KAN-3** : **mon avis est NON** — pas de deuxième
    hausse, solde de quatre nuits −167 s, marge en hausse. À toi.
15. ⚠️ **`installer-webhook-discord.sh`** — **45ᵉ jour**, variable absente.
16. ⓘ **Le cri de position doit-il recrier** à état constant ? (ouvert depuis
    le 01/10 ; « à front » vérifié **sept** jours de suite, et pour la
    première fois sur un **départ** — §8)
17. ⓘ **`bw-model-oracle.service`** en `failed` — hors mission, non examiné.
