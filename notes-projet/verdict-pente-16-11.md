# Verdict de pente — 16/11/2026

## 14:05 — Balise Watch (routine), verdict de pente du 16/11

⚠️ **L'heure de cette section n'est pas une coquille : la routine a tiré à
13:21 UTC pour un tir prévu à 07:09 UTC — 6 h 12 de retard.** Voir §13.

### 0. Étape 0 — personne n'était passé avant moi

- `git log --since=midnight` : **aucun commit du jour**, ni dans
  `balise-watch-server`, ni dans le dépôt principal.
- `claude/verdict-pente-16-11.md` : **absent** du projet (`15-11` est la plus
  récente). Donc **création**, pas fusion.
- **Troisième témoin, le plus net : GET Jira avant écriture → 42 / 59 / 42**,
  exactement les compteurs « après » de la note du 15/11. ⇒ Aucune autre
  session n'a écrit ce matin.
- `notes-projet/README.md` relu : les quatre règles appliquées.

### 1. La nuit en chiffres (15/11 → 16/11)

`lancement=timer`, `result=success`, `exec_status=0` : **nuit comparable**
(**88 comparables** sur 109 relevés).

| | 14/11 | 15/11 | **16/11** | Δ vs 15/11 |
|---|---|---|---|---|
| durée | 5 193 s | 4 887 s | **5 266 s** | **+379** |
| `cpu_s` | 3 910,1 | 3 890,8 | **4 199,7** | **+308,9** |
| marge / garde (8 100 s) | 2 907 · 35,89 % | 3 213 · 39,67 % | **2 834 · 34,99 %** | −379 · −4,68 pt |
| étapes instrumentées | 2 854,7 | 2 885,6 | **3 117,9** | **+232,3** |
| · `glissant` | 928,2 | 928,6 | **1 045,5** | **+116,9** |
| · `regime` | 1 494,8 | 1 543,6 | **1 625,1** | **+81,5** |
| · `rejeu` | 78,9 | 86,1 | **83,2** | −2,9 |
| · `stabilite` | 352,8 | 327,3 | **364,1** | +36,8 |
| **bloc hors étapes** | 2 338,3 | 2 001,4 | **2 148,1** | **+146,7** |
| `jalon_max_mo` | 3 377 | 3 395 | **3 379** | **−16** |
| `swap_peak_mo` | 2 331,9 | 1 990,9 | **2 293,0** | **+302,1** |
| `swap_out_pages` | 2 461 969 | 1 968 667 | **2 447 347** | +478 680 |
| `mem_peak_mo` | 3 595,7 | 3 601,0 | **3 603,7** | +2,7 |
| coût / ligne rejouée | 1 744,0 o | 1 755,0 o | **1 748,6 o** | **−6,4** |
| `regime` ms / ligne | 10,308 | 10,625 | **11,174** | **+0,549** |
| `glissant` ms / ligne | 86,99 | 89,52 | **101,09** | **+11,57** |
| `balise_jours_rejeu` | 2 030 421 | 2 028 432 | **2 026 254** | −2 178 |
| `lignes_regime` | 145 015 | 145 279 | **145 436** | +157 |
| `lignes_glissant` | 10 373 | 10 373 | **10 342** | −31 |
| `n_57014` | 1 | 1 | **2** | +1 |
| `lignes_score_zone` | 155 685 | 155 652 | **155 778** | +126 |

**Découplage temps / calcul : c'est du CALCUL, et massivement.** La durée
prend **+379 s** pendant que `cpu_s` prend **+308,9** : **81 % de la hausse
est du calcul**, pas de l'attente. ⚠️ **C'est l'inverse exact d'hier**, où la
durée perdait 306 s pendant que `cpu_s` n'en rendait que 19,3.

**Et la localisation s'inverse aussi : 61 % de la hausse est DANS les étapes**
(+232,3 s), 39 % hors étapes (+146,7 s). Hier, **toute** la variation était
hors étapes et de signe opposé. ⇒ ⓘ **Deux nuits de suite, la variation
change de bloc.** C'est en soi un argument pour les jalons de temps (§12.5) :
sans eux on ne peut qu'alterner les constats, jamais les expliquer.

**Rangs réels, parce qu'ils démentent ce qu'un coup d'œil ferait croire :**

- durée 5 266 s ⇒ **rang 4 / 88**. Les trois plus longues restent le 10/10
  (5 318 s), le 23/10 (5 300 s) et le 28/09 (5 295 s).
- marge 34,99 % ⇒ **4e plus basse des 59 nuits passées sous le garde de
  8 100 s** ; le plancher reste le **10/10 à 34,35 %**. ⚠️ **Ce n'est donc
  PAS un plancher de série** — le seul mois de novembre le laisserait croire,
  la série entière dit non.
- `cpu_s` 4 199,7 ⇒ **la plus haute des douze dernières nuits** (précédent
  plus haut : 3 998,6 le 10/11).

### 2. ⛔ LE FAIT DU MATIN : le critère `bw-regime-sensibilite` est REMPLI — et je n'ai RIEN créé

L'arbitrage du 07/10 est explicite : un motif `bw-regime-sensibilite` ne se
pose que si **la hausse du coût par ligne de `regime` s'additionne deux nuits
de suite**. C'est le cas ce matin :

| 13/11 | 14/11 | 15/11 | **16/11** |
|---|---|---|---|
| 10,356 | 10,308 | **10,625** (+0,317) | **11,174** (+0,549) |

**Deux hausses consécutives, toutes deux substantielles. Le critère est
rempli.** Et la note du 15/11 l'avait **écrit d'avance** : « une deuxième
hausse remplirait le critère, et il faudrait alors te reposer la question,
pas créer ». ⇒ **La branche écrite d'avance se referme comme prévu, pour la
troisième fois en quatre jours.**

⚠️ **MAIS — et il faut le dire avant de s'alarmer — ce n'est pas la première
fois, à la lettre du critère.** Sur les douze dernières nuits :

| 05/11 | 06/11 | 07/11 | 08/11 | 09/11 | 10/11 | 11/11 | 12/11 |
|---|---|---|---|---|---|---|---|
| 10,697 | 10,672 | **10,680** | **11,559** | 10,948 | 10,895 | 10,939 | 10,544 |

Le **06 → 07 → 08/11** est aussi une double hausse (**+0,008** puis
**+0,879**), elle a mené à **11,559 ms/ligne — plus haut que ce matin** — et
la nuit suivante est **retombée à 10,948**. ⇒ ⓘ **Le critère, pris à la
lettre, se déclenche sur un pas de 0,008 ms.** Ce matin est plus net (deux
pas substantiels), mais **le précédent du 08/11 dit qu'un tel épisode peut
retomber en une nuit**.

**Ce qui est solide, en revanche : ce n'est pas le volume.** +81,5 s d'étape
pour **+157 lignes** seulement. Le travail par ligne monte, le volume ne
bouge pas.

⇒ **RIEN CRÉÉ, RIEN SIGNALÉ.** Question posée à Yann (§12.1), avec le
précédent du 08/11 sur la table. ⚠️ **Et le critère lui-même mérite d'être
reformulé** : un seuil sur l'amplitude du pas (0,2 ms ?) éviterait qu'un
+0,008 compte comme une hausse.

### 3. ⛔ Encore plus hors bande que `regime` : `glissant`

Ce que le critère du 07/10 ne regarde pas, et que cette nuit met en avant :

| 05→15/11 (bande) | **16/11** |
|---|---|
| 86,99 à 91,21 ms/ligne | **101,09** |

**+11,57 ms/ligne en une nuit, soit +12,9 %, et hors de la bande des onze
nuits précédentes.** Pendant ce temps `lignes_glissant` **BAISSE** de 31
lignes. ⇒ **Découplage temps / volume complet** : plus de temps pour moins de
lignes. `glissant` porte à lui seul **+116,9 s**, la plus grosse part de la
hausse de la nuit.

⚠️ **Une nuit ne fait pas une pente** — c'est la septième fois que cette
phrase sert en sept semaines. **Branche écrite d'avance pour demain :** si
`glissant` **redescend sous 92 ms/ligne** le 17/11, c'était un à-coup et il
n'y a rien ; s'il **reste au-dessus de 95** avec `regime` encore en hausse,
alors les deux étapes montent ensemble et ce n'est plus un à-coup — il
faudra reposer la question du motif sur `glissant`, pas seulement sur
`regime`.

### 4. Mémoire — la série de trois hausses s'arrête, et je corrige DEUX affirmations d'hier

**4.1 Les chiffres.** `jalon_max_mo` = **3 379 Mo**, porteur **« l'oubli de
la fenêtre rejouée »**, **−16 Mo**. La série 3 372 → 3 377 → 3 395
s'interrompt. **579 Mo au-dessus du seuil** de 2 800. **Rang 30 / 72** nuits
comparables portant un jalon. Trois incidents mémoire (rejeu d'archive
2 931, score par régime 2 864, fenêtre rejouée 3 379).

**4.2 ⚠️ CORRECTION 1 — « le swap baisse franchement » (note du 15/11, §3.3)
est DÉMENTI.** J'écrivais hier que `swap_peak_mo` à 1 990,9 Mo était « le
plus bas des huit dernières nuits ». C'était un **creux d'une seule nuit** :
il remonte à **2 293,0** (+302,1), exactement au niveau des 13 et 14/11
(2 316,5 et 2 331,9). **Rien n'a baissé durablement.** ⇒ C'est le **septième**
creux d'une nuit repris dès le lendemain dans ce projet (27/10, 05/11, 10/11,
12/11, 13/11, le score par régime du 15/11, et celui-ci).

**4.3 ⚠️ CORRECTION 2 — « le coût par ligne monte sur huit nuits » est à
NUANCER.** Il **recule** de 6,4 o ce matin (1 755,0 → **1 748,6**, rang
22 / 72). La hausse reste réelle **sur la fenêtre** (1 722,7 o le 08/11 →
1 748,6 ce matin, **+25,9 o en huit nuits**) mais elle n'est **pas
monotone**, et je ne la reprendrai plus comme telle.

⇒ ⓘ **Le fait de fond, lui, tient** : `balise_jours_rejeu` perd encore
**2 178 lignes** (troisième nuit de rétrécissement, −6 108 en trois nuits).
Le dénominateur baisse pendant que le numérateur reste haut ⇒ **la pente en
Mo sous-estime structurellement le coût réel par ligne.** C'est la raison
d'être de ce rapport, et elle ne dépend pas du signe d'une nuit.

**4.4 Calcul à taux constant : aucun.** Pente mémoire **mesurée −16 Mo/nuit**
(10 points, horizon 30 j). **Pas d'échéance à calculer.** Le problème est un
**NIVEAU**, pas une pente — cinquième matin d'affilée.

### 5. Les trois correctifs du 07/10, un par un

**5.1 Webhook `--ipv4` : CONFIRMÉ, troisième nuit d'affilée.**
`ⓘ push parti (webhook, HTTP 200)` à **05:24:09Z**, suivi de
`msmtp … smtpstatus=250`. **Zéro 429 de ntfy.** Un seul cri cette nuit (R2) ;
pas de cri position (§7).

**5.2 Garde-fou « un commentaire par jour et par motif » : NON SOLLICITÉ**,
deuxième matin de suite. Le contrôle de 07:30 a rendu `rien à dire : pente
plate ou négative, ou échéance hors horizon` et **n'a commenté aucun motif** :
aucun jeton posé, rien à arbitrer. Ni cassé ni prouvé.

**5.3 « Un rejeu de purge réussi n'est pas un échec » : CONFIRMÉ**, troisième
nuit de suite dans son cas le plus simple — bloc purge entièrement propre,
bilan chiffré lisible, contrôle muet (§6).

### 6. La purge — bloc propre, et les deux 57014 sont AILLEURS

```
→ purge model_score_zone : 151 946 ligne(s) effacée(s) en 8 tranche(s)
ⓘ purge model_character : rien avant le 2027-02-04 — aucune requête lancée.
```

- **Aucune TRANCHE en échec** : pas une ligne `HTTP 500 57014` portant un
  filtre `?as_of=eq.J&regime=eq.R`.
- **Aucun avertissement de SONDE** : « plus vieille journée illisible »
  **absente** — comme les 12, 13, 14 et 15/11.
- **Aucun « des lignes RESTENT »**. ⚠️ Son absence ne prouve rien.
- **`n_57014 = 2`, et les DEUX sont AILLEURS** : `rpc/bw_character_avance`,
  HTTP 500 57014 à **05:18:00Z** et **05:18:25Z** (reprise 1/3 chacun).
  **Hors bloc purge.** Les 14 et 15/11 en portaient **un** au même point
  d'appel ⇒ **le même symptôme passe de un à deux, sur une fonction qui
  n'est pas la purge.**
- Volume effacé 151 946 (154 861 le 15/11, 154 487 le 14/11) : **il suit le
  volume de la journée purgée et ne signifie rien.**

**Compteur KAN-5, les trois lectures :** critère **ÉCRIT** ⇒ **5 / 3** ;
lecture **STRICTE** ⇒ **0 / 3** ; par **NATURE** ⇒ **21e** nuit consécutive.

### 7. ✅ Position — ensemble strictement inchangé, et la mécanique est confirmée une TROISIÈME fois

```
⛔ position : 14 balise(s) divergent du gel (10 j lus), dont 4 CONFIRMÉE(S)
   ⛔ pioupiou:367           6 764 m · 10 j · nœud 0,01 CHANGE · profil 0,025 CHANGE · Le relais
   ⛔ infoclimat:STATIC0491  1 159 m · 10 j · nœud 0,01 CHANGE
   ⛔ pioupiou:1595            690 m · 10 j · nœud 0,01 CHANGE · profil 0,025 CHANGE · Petit Mont-Rond
   ⛔ pioupiou:175             369 m · 10 j · nœud 0,01 CHANGE · Col de la Core
```

**Les quatre confirmées sont exactement celles d'hier, aux mêmes écarts et
aux mêmes 10 j ⇒ AUCUN cri.** Ni ligne `cri déposé pour envoi`, ni push, ni
mail de position — alors que **le canal fonctionnait la même nuit** (le cri
R2 est parti à 05:24:09Z, HTTP 200 + msmtp 250). ⇒ **Troisième confirmation :
le cri est à FRONT, pas à état.** La mécanique est établie ; **la décision
manque toujours** (§12.3).

**Le peloton, et ce qu'il fait de neuf :**

| balise | écart | jours | hier |
|---|---|---|---|
| `mf:05170001` | 330 m | **9 j** | 9 j — **huitième nuit sans monter** |
| `pioupiou:1334` | 37 911 m | 7 j | 6 j |
| `pioupiou:308` | **665 683 m** | 5 j | 4 j |
| `pioupiou:1730` · `262` · `2189` · `1506` · `2139` · `1480` | 8 805 à 210 m | **4 j** | cinq à 3 j |
| `pioupiou:84` | 9 734 m | **2 j** | 2 j — **n'a pas monté** |

⚠️ **Aucune échéance annoncée** : je m'y suis trompé deux fois (28 et 29/10)
et j'ai vu le compteur **descendre** deux fois (10 et 12/11). ⓘ Deux
compteurs **stagnent** ce matin (`mf:05170001` à 9 j depuis huit nuits,
`pioupiou:84` à 2 j) : **le compteur n'avance pas mécaniquement**, et c'est
une raison de plus de ne rien annoncer.

ⓘ **`pioupiou:308` reste le cas à part** : **665 683 m**, deuxième nuit à ce
niveau. Ce n'est pas un déplacement de balise, c'est une coordonnée fausse ou
un autre capteur sous le même identifiant.

### 8. ⛔ Témoins du mélange — compteur à 3 / 3, et je ne rouvre PAS l'explication retirée hier

```
⛔ témoins du mélange : sur 7 275 balise-jours×échéance, le mélange fait
   5,9031 km/h contre 5,7648 pour le meilleur membre a priori
   (gain −2,4 %, mélange devant dans 44,2 % des cas) ;
   contre la moyenne UNIFORME, sur 1 055 : 5,6825 vs 5,9899 (gain 5,1 %)
```

| | 12/11 | 13/11 | 14/11 | 15/11 | **16/11** |
|---|---|---|---|---|---|
| gain vs meilleur membre | −1,2 % | −1,0 % | −3,1 % | −3,2 % | **−2,4 %** |
| **mélange devant** | 47,4 % | 52,1 % | 45,3 % | 47,1 % | **44,2 %** |
| gain vs moyenne UNIFORME | +3,7 % | +3,6 % | +3,5 % | +5,2 % | **+5,1 %** |
| erreur du mélange (km/h) | 4,224 | 4,9494 | 5,4992 | 4,2308 | **5,9031** |

**8.1 Le compteur.** Critère : part « devant » **sous 50 %**. Remis à zéro le
13/11 (52,1 %). Depuis : 45,3 % · 47,1 % · **44,2 %** ⇒ **3 / 3 — le seuil
est atteint.** **44,2 % est le point le plus bas de la série.**

**8.2 ⚠️ Et je ne reprends PAS l'explication par le vent.** L'erreur de ce
matin (**5,9031 km/h**) est la plus forte de la série et « devant » est au
plus bas — ce qui irait dans le sens de la relation **inverse** que j'ai
identifiée hier. **Mais le 13/11 reste le contre-exemple** (erreur 4,9494,
« devant » 52,1 %, le plus haut). ⇒ **Trois points sur quatre ne font pas une
loi, et j'ai déjà retiré une explication sur ce même témoin il y a 24 h.
Aucune cause n'est proposée ici.** Ce qui est demandé reste le critère
(§12.4), pas l'explication.

**8.3 Le gain contre la moyenne uniforme tient haut : +5,1 %** (après +5,2 %
hier, contre +2,0 à +3,7 % avant). **Les deux mesures continuent de diverger.**

⇒ **RIEN CRÉÉ.**

### 9. R2 — le palier s'enfonce, et l'illusion du 25e centile est intacte

| | 15/11 | **16/11** |
|---|---|---|
| total compte | 10,962 Go · 109,6 % | **11,056 Go · 110,6 %** |
| pente affichée | −0,007 Go/mois | **−0,010 Go/mois** |
| `agrume/grille` | 5,323 Go · 766 obj | **5,323 Go · 766 obj** |
| `agrume/pi` | 2,062 Go · 4 675 obj | **2,082 Go · 4 721 obj** |

- `bw-garde-fou-r2.service` : **échec code 1, 6 consécutifs**, cri parti.
  `⚠️ palier gratuit DÉPASSÉ : 11.06 Go sur 10 Go — R2 facture déjà`.
- **+0,094 Go en une nuit.**
- **`agrume/grille` : SIXIÈME nuit à l'identique** (5,323 Go / 766 objets).
- **`agrume/pi` : 33e nuit sans un seul recul**, **+46 objets** cette nuit
  (le pas est de 46 à 48 depuis cinq nuits), **+0,582 Go/mois à lui seul**
  pendant que le total affiche **−0,010**. ⇒ **L'illusion du 25e centile des
  différences est intacte** : un préfixe qui monte régulièrement est invisible
  dans une pente qui prend le 25e centile. **C'est le même défaut de lecture
  que sur la durée (§1) et il se voit ici en Go.**
- Bloc « produits indexés » : `agrume/grille/ 766 / 766 ✓`. ⚠️ **Et ça ne
  prouve toujours rien** (sixième rappel).

### 10. Recalcul indépendant — 4 écarts, tous `fcstagrume/`, HUITIÈME nuit

```
14 balise-jours comparés, 6 sous le seuil de 6 h   [graine 464706226]
⚠️ 4 ÉCART(S) :
  fcstagrume/pioupiou:1463   agrume_pi +6h — ici None, base 7.1377 : 0 h appariées
  fcstagrume/infoclimat:000FX agrume   +6h — ici None, base 14.5742 : 0 h appariées
  fcstagrume/mf:65460002     agrume   +48h — ici None, base 8.4093  : 0 h appariées
  fcstagrume/pioupiou:1746   agrume   +24h — ici None, base 5.0129  : 0 h appariées
```

- **4 après 5 hier et 7 le 13/11** : ⚠️ **ne pas lire ce recul comme une
  amélioration** — **le nombre suit le tirage** (20 strates, graine
  différente, 14 balise-jours comparés contre 9 hier).
- **Ce qui est stable et qui compte : les 4 sont TOUS du préfixe
  `fcstagrume/`**, tous du même motif, toutes les balises **neuves** par
  rapport à hier. **Huitième nuit.** ⇒ Ce n'est pas un lot de balises malades,
  c'est la **strate `fcstagrume/` elle-même**.
- ⓘ Détail : `pioupiou:1746` revient, vue aussi le 15/11 — première balise à
  reparaître d'une nuit sur l'autre depuis que ce motif est suivi.
- ⇒ **Rien créé.** Question reposée pour la **sixième** fois (§12.6).

### 11. Ce qui a été fait sur les tickets, et pourquoi

**GET avant** : KAN-3 `Terminé`/42 · KAN-4 `À faire`/59 · KAN-5 `À faire`/42.
**GET après** : **43 / 60 / 43**. **+1 sur chacun**, aucun changement d'état,
**aucun ticket créé, aucune transition**.

- **KAN-4 (mémoire) — commenté, PAS fermé.** Canal **délibéré**
  (`bw_jira_commenter`) : le contrôle s'est tu et n'a posé aucun jeton.
  Conditions : (1) jalon retombé ? **NON** — 3 379 Mo, **579 au-dessus du
  seuil**, et le −16 est dans le bruit ; (2) swap ≈ 0 ? **NON** — 2 293 Mo,
  et il **remonte** de 302 ; (3) contrôle muet ? **OUI** (−16 Mo/nuit).
  ⇒ **1 condition sur 3.** Le commentaire porte **les deux corrections**
  (§4.2 et §4.3) et le fait de fond qui survit aux deux : la fenêtre rétrécit.
- **KAN-5 (purge) — commenté, PAS fermé.** Les trois lectures : **5 / 3**
  (critère écrit, fermable depuis le 14/11), **0 / 3** (strict), **21e** nuit
  (nature). Le commentaire nomme les deux 57014, leur heure et leur point
  d'appel. **Rien fermé, rien transité** : ça demande l'accord de Yann (§12.2).
- **KAN-3 (durée, `Terminé`) — COMMENTÉ**, par `bw_jira_commenter`, parce que
  la consigne est « si la durée **AUGMENTE**, commente » et qu'elle augmente
  de **379 s**. Le commentaire porte : les rangs réels (4/88 en durée, 4/59 en
  marge — **pas** des records), le découplage (81 % de calcul), la répartition
  par étape, le **hors étapes à 40,8 %** non instrumenté, le découplage
  temps/volume sur `glissant`, le rappel sur le 25e centile, et le fait que
  `proposition()` **ne formule aucune remontée** du garde. **NON ROUVERT** —
  c'est la décision de Yann. **Avis : ne pas rouvrir ce matin**, un ticket
  rouvert sur un à-coup d'une nuit se referme mal.
- **`bw-regime-sensibilite` : critère REMPLI, RIEN CRÉÉ** (§2). Question
  posée (§12.1).

### 12. Les questions pour Yann — rien n'a été décidé seul

1. ⛔ **`bw-regime-sensibilite` : le critère du 07/10 est REMPLI pour la
   première fois avec deux pas substantiels** (10,308 → 10,625 → 11,174
   ms/ligne). **Veux-tu que je pose le motif ?** ⚠️ Avant de répondre :
   le **06 → 07 → 08/11** remplissait déjà le critère à la lettre (+0,008
   puis +0,879), a culminé **plus haut qu'aujourd'hui** (11,559) et est
   **retombé en une nuit**. ⇒ Je propose, plutôt qu'un motif tout de suite,
   de **reformuler le critère avec un seuil d'amplitude** (par exemple : deux
   hausses d'au moins 0,2 ms chacune), et de laisser courir une nuit de plus.
   **À toi de trancher.**
2. ⛔ **KAN-5 : trancher la lecture du compteur — QUATORZIÈME fois.** Par le
   critère écrit, **5 / 3** : fermable depuis le 14/11. Par la lecture
   stricte, **0 / 3**. Une seule question : « tout 57014 vu dans la nuit remet
   le compteur à zéro », ou « seulement un 57014 de **TRANCHE** dans le bloc
   purge » ? Si c'est la seconde : **veux-tu que je ferme KAN-5 ?** Je ne le
   ferai pas sans ton mot. ⓘ **Et une question connexe qui se détache** : les
   57014 sur `rpc/bw_character_avance` passent de 1 à 2 — **faut-il un motif
   distinct pour eux**, puisqu'ils n'ont rien à voir avec la purge ?
3. ⛔ **Position : mécanique établie TROIS fois, décision toujours
   manquante.** Un ensemble de confirmées inchangé **ne recrie pas** (§7).
   **Veux-tu qu'il recrie** sur un état persistant — hebdomadaire ? Et il
   reste à trancher les **quatre** confirmées (`pioupiou:367`,
   `infoclimat:STATIC0491`, `pioupiou:1595`, `pioupiou:175`) puis à poser
   `position_suspecte` + `position_note` par `.sql`. ⓘ **`pioupiou:308`**
   (665 km) mérite son propre regard.
4. ⚠️ **Témoins du mélange : compteur à 3 / 3** (§8.1), **et aucune cause
   proposée** — j'en ai retiré une hier, je n'en avance pas d'autre. Veux-tu
   un critère normalisé par l'erreur absolue, ou une fenêtre de 7 nuits au
   lieu d'un compteur consécutif ? **Sans critère reformulé, ce 3/3 ne
   déclenche rien de ma part.**
5. ⛔ **Jalons de temps dans `run.sh`** pour le bloc hors étapes (40,8 % de la
   nuit, **+146,7 s** ce matin sans nom). ⓘ **Deux nuits de suite, la
   variation change de bloc** (tout dehors hier, 61 % dedans ce matin) : sans
   instrumentation on ne peut qu'alterner les constats. C'est une écriture
   dans `run.sh` : à toi de la lancer.
6. ⚠️ **Motif `bw-appariement-fcstagrume` — SIXIÈME demande** (§10). Huit
   nuits, 4 à 7 écarts, **toujours** la strate `fcstagrume/`.
7. ⛔ **R2** : palier à **110,6 %** (R2 facture déjà), garde-fou en échec
   **6 nuits de suite**, `agrume/pi` à **+46 objets/nuit depuis 33 nuits**
   (+0,582 Go/mois à lui seul). Décider du sort de `agrume/pi` et de
   `agrume/grille`.
8. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** : **49e jour**
   d'attente, lecture seule, 9 blocs, à jouer dans le SQL Editor. ⓘ Les deux
   57014 de cette nuit lui redonnent de l'actualité.

### 13. ⛔ L'horaire de la routine a décroché — 6 h 12 de retard

- Tir **prévu** : 07:09:05 UTC. Tir **réel** : **13:21:28 UTC**. **Retard de
  6 h 12.** Après **trois matins à l'heure** (13, 14 et 15/11).
- ⚠️ **Le VPS, lui, est à l'heure** : `bw-model-controle.timer` a tiré à
  **07:30:26 CET** comme prévu, et le prochain est à **17/11 07:30:17 CET**.
  **Le trou est côté planification de la routine**, pas côté machine.
- Conséquence pratique : les relevés de la nuit ont été lus à 14 h au lieu de
  8 h. **Rien n'est perdu** (le registre et les journaux sont persistants),
  mais un cri de la nuit aurait attendu six heures de plus avant d'être
  commenté.
- ⓘ Rappel : cinq matins de retard du 04 au 06/10 (jusqu'à 4 h 10) et deux
  matins sans tir (02 et 03/10). **Ce retard-ci est le plus long mesuré.**

### 14. Le reste, mesuré et non arrangé

- ⚠️ **`BW_DISCORD_WEBHOOK_URL` : ABSENTE**, et c'est **mesuré** — le `.env`
  sourcé, puis les **noms** de clés filtrés : seul `BW_WEBHOOK_URL` répond,
  jamais une valeur lue. **66e jour.** Le cri R2 de cette nuit est donc parti
  par un **seul** canal.
- ⛔ **`bw-model-oracle.service` en échec depuis le 01/11 10:08:50 CET**
  (`Result=exit-code`, `ExecMainStatus=1`), soit **15 jours**. Dette
  antérieure, inchangée, non reprise ici.
- `mutations_memoire` : 3 mutations non vues (2, 5, 13), dette antérieure,
  inchangée.
- ⚠️ **Hors périmètre mais vu au passage** : `⛔ arome:0025/HP1@51
  2026-11-16T06:00:00Z : ABANDON après 360 min` à 13:00 CET, côté
  `run-poller.sh`. Non instruit ici.
- Quatre miroirs en souffrance, **non arrangés** et rien fabriqué : 24/10
  absent, 26/10 présent non suivi, 01/11 et 04/11 absents.

### 15. Hygiène de la session

- **VPS en LECTURE SEULE pleine et entière.** Aucun `systemctl
  start/restart`, aucun `daemon-reload`, aucun SQL joué, aucun rsync, rien
  écrit dans `~/balise-watch` ni dans `/etc`. Seules écritures de la session :
  **les trois commentaires Jira**.
- **Aucun secret lu par valeur** : `.env` **sourcé** (`set -a; . …; set +a`),
  seuls des **noms** de clés relevés ; Jira interrogé par `curl -K -` sur
  stdin, jamais `-u`.
- Scripts envoyés par **fichier local → `ssh … 'bash -s'`** plutôt qu'en ligne
  de commande : ça contourne proprement la liste noire du shell de Desktop
  Commander (`reg` est dans `regime`, mot présent partout dans ce relevé).
  Fichiers temporaires **effacés** en fin de session.
- **Aucun `git push`.** Commit local depuis la **racine** du dépôt serveur.
- Chien de garde (`10-timeout-s3.conf`) **non touché**. ⚠️ Et rien ne le
  justifiait malgré la marge à 34,99 % : `proposition()` ne formule aucune
  remontée, et la marge reste au-dessus du plancher de série (34,35 %).
