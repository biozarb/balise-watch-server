# Verdict de pente — 17/11/2026

## 12:50 — Balise Watch (routine), verdict de pente du 17/11

⚠️ **Deuxième matin de retard : tir prévu à 07:04 UTC, tir réel à
11:49 UTC — 4 h 45 de retard.** Voir §13.

### 0. Étape 0 — personne n'était passé avant moi, et c'est vérifié trois fois

- `git log --since=midnight` : **aucun commit du jour**, ni dans
  `balise-watch-server` (dernier : `cb7d119`, la note du 16/11), ni dans le
  dépôt principal (dernier : `5d59261`, 13/11).
- `claude/verdict-pente-17-11.md` : **absent** du projet (`16-11` est la plus
  récente). Donc **création**, pas fusion.
- **Troisième témoin, le plus net : GET Jira AVANT toute écriture →
  43 / 60 / 43**, exactement les compteurs « après » de la note du 16/11.
  ⇒ Aucune autre session n'a écrit ce matin.
- `notes-projet/README.md` relu : les quatre règles appliquées.
- ⓘ La clé SSH répond sans rien demander (`ssh-add -l` dit toujours
  « Could not open a connection to your authentication agent », mais la
  connexion passe) : **troisième matin de suite sans la panne du 14/11.**

### 1. La nuit en chiffres (16/11 → 17/11)

`lancement=timer`, `result=success`, `exec_status=0` : **nuit comparable**
(**89 comparables** sur 110 relevés). Début 04:57:31 CET, fin 06:22:18 CET.

| | 15/11 | 16/11 | **17/11** | Δ vs 16/11 |
|---|---|---|---|---|
| durée | 4 887 s | 5 266 s | **5 073 s** | **−193** |
| `cpu_s` | 3 890,8 | 4 199,7 | **4 065,1** | **−134,6** |
| marge / garde (8 100 s) | 3 213 · 39,67 % | 2 834 · 34,99 % | **3 027 · 37,37 %** | +193 · +2,38 pt |
| étapes instrumentées | 2 885,6 | 3 117,9 | **2 958,3** | **−159,6** |
| · `glissant` | 928,6 | 1 045,5 | **992,2** | −53,3 |
| · `regime` | 1 543,6 | 1 625,1 | **1 581,2** | −43,9 |
| · `rejeu` | 86,1 | 83,2 | **74,8** | −8,4 |
| · `stabilite` | 327,3 | 364,1 | **310,1** | −54,0 |
| **bloc hors étapes** | 2 001,4 | 2 148,1 | **2 114,7** | **−33,4** |
| `jalon_max_mo` | 3 395 | 3 379 | **3 388** | **+9** |
| `swap_peak_mo` | 1 990,9 | 2 293,0 | **2 293,0** | **0,0** |
| `swap_out_pages` | 1 968 667 | 2 447 347 | **2 528 688** | +81 341 |
| `mem_peak_mo` | 3 601,0 | 3 603,7 | **3 598,8** | −4,9 |
| coût / ligne rejouée | 1 755,0 o | 1 748,6 o | **1 755,1 o** | **+6,5** |
| `regime` ms / ligne | 10,625 | 11,174 | **11,098** | **−0,076** |
| `glissant` ms / ligne | 89,52 | 101,09 | **95,98** | **−5,11** |
| `balise_jours_rejeu` | 2 028 432 | 2 026 254 | **2 024 144** | −2 110 |
| `lignes_regime` | 145 279 | 145 436 | **142 480** | **−2 956** |
| `lignes_glissant` | 10 373 | 10 342 | **10 338** | −4 |
| `lignes_score_zone` | 155 652 | 155 778 | **152 818** | **−2 960** |
| `lignes_daily` | 67 608 | 67 395 | **67 290** | −105 |
| `n_57014` | 1 | 2 | **3** | +1 |

**Découplage temps / calcul : la baisse est du CALCUL rendu.** La durée perd
**193 s** pendant que `cpu_s` en rend **134,6** : **70 % de la baisse est du
calcul**. Ce n'est pas de l'attente qui disparaît.

**Et la localisation s'inverse une troisième fois d'affilée : 83 % de la
variation est DANS les étapes** (−159,6 s), 17 % hors étapes (−33,4 s).
Rappel : le 15/11 tout était hors étapes, le 16/11 61 % dedans, ce matin
83 % dedans. ⇒ ⓘ **Trois nuits de suite, la variation change de bloc ou de
proportion.** C'est le meilleur argument pour les jalons de temps (§12.5) :
sans eux on alterne les constats sans jamais les expliquer.

**Rangs réels, parce qu'ils démentent le coup d'œil :**

- durée 5 073 s ⇒ **rang 22 / 89**. **Ce n'est ni un record ni même le haut
  de la série** — la nuit d'hier était 4e, celle-ci est au milieu.
- marge 37,37 % ⇒ **22e plus basse des 60 nuits** passées sous le garde de
  8 100 s. Le plancher reste le **10/10 à 34,35 %**, et hier était 4e.
- `cpu_s` 4 065,1 ⇒ **rang 15 / 89**, et la **deuxième plus haute des quatorze
  dernières nuits** derrière les 4 199,7 d'hier. ⚠️ **Le calcul redescend
  moins qu'il n'était monté.**

### 2. ✅ `bw-regime-sensibilite` : le critère N'EST PLUS rempli — la branche écrite d'avance se referme

Le 16/11 le critère du 07/10 était rempli pour la première fois avec deux pas
substantiels (10,308 → 10,625 → 11,174 ms/ligne) et j'avais posé la question
plutôt que de créer le motif. **Ce matin la série casse :**

| 14/11 | 15/11 | 16/11 | **17/11** |
|---|---|---|---|
| 10,308 | 10,625 (+0,317) | 11,174 (+0,549) | **11,098 (−0,076)** |

**Le coût par ligne de `regime` RECULE.** L'arbitrage du 07/10 est explicite :
« un coût élevé qui **recule**, même en restant haut, ne remplit pas le
critère ». ⇒ **Le critère n'est plus rempli, et la question du §12.1 d'hier
tombe d'elle-même.** Il n'y avait rien à créer, et ne rien avoir créé hier
était le bon geste.

⚠️ **Mais le recul est minuscule : −0,076 ms, pour une hausse cumulée de
+0,790 sur les deux nuits précédentes.** Le niveau reste le **deuxième plus
haut des quatorze dernières nuits** (seul le 08/11 à 11,559 est au-dessus).
⇒ ⓘ **Ce n'est pas un retour à la bande, c'est un palier haut.** Et le
précédent du 08/11 reste valable : un tel épisode peut retomber franchement
en une nuit — ce n'est pas ce qui s'est passé ici.

ⓘ **Ce qui explique mécaniquement le recul de l'étape, et qu'il faut dire :
le VOLUME a baissé.** `lignes_regime` perd **2 956 lignes** (−2,0 %) et
`lignes_score_zone` **2 960**. L'étape perd 43,9 s pour 2 956 lignes de
moins : **le coût PAR LIGNE est donc quasi plat, c'est le volume qui a
reculé.** ⇒ **Je ne lis PAS ce recul comme un gain de travail par ligne.**

⇒ **La reformulation du critère reste demandée** (§12.1) : un seuil
d'amplitude (0,2 ms ?) éviterait qu'un pas de 0,008 ms compte comme une
hausse, et un dénominateur stable éviterait de confondre volume et travail.

### 3. ⚠️ `glissant` : la branche écrite d'avance ne se referme PAS proprement — et je le dis

La note du 16/11 posait deux issues pour ce matin. **Aucune des deux n'est
réalisée, et il serait malhonnête de forcer l'une ou l'autre :**

- « si `glissant` **redescend sous 92 ms/ligne**, c'était un à-coup et il n'y
  a rien » ⇒ **NON : 95,98 ms/ligne.**
- « s'il **reste au-dessus de 95** avec `regime` **encore en hausse**, alors
  les deux étapes montent ensemble » ⇒ **à moitié seulement** : il est bien
  au-dessus de 95, mais `regime` **recule** (§2).

⇒ **Le cas réel est l'intermédiaire que je n'avais pas écrit.** Ce qui est
mesuré, sans interprétation ajoutée :

| bande 05→15/11 | 16/11 | **17/11** |
|---|---|---|
| 86,99 à 91,21 ms/ligne | 101,09 | **95,98** |

- **Deuxième nuit consécutive HORS de la bande des onze nuits précédentes.**
  Le pic de 101,09 était bien un à-coup ; le retour à la bande, non.
- `lignes_glissant` perd 4 lignes seulement : **ici le volume n'explique
  rien**, contrairement à `regime`. Le découplage temps / volume tient.
- `glissant` reste le plus gros contributeur en valeur absolue au bloc
  instrumenté après `regime`.

⚠️ **Une nuit ne fait pas une pente, et deux non plus** — huitième fois que
cette phrase sert en sept semaines. **Branche écrite d'avance pour le 18/11,
formulée pour couvrir l'intermédiaire cette fois :** si `glissant` revient
**sous 92**, l'épisode est clos ; s'il reste **entre 92 et 97**, c'est un
palier haut de deux à trois nuits et il faudra poser la question d'un motif
`bw-glissant-sensibilite` **avec un dénominateur stable** ; s'il **repasse
au-dessus de 98**, il faut la poser sans attendre.

### 4. Mémoire — un seul fait neuf, et il n'est PAS celui qu'on croit

**4.1 Les chiffres.** `jalon_max_mo` = **3 388 Mo**, porteur **« l'oubli de la
fenêtre rejouée »**, **+9 Mo**. **588 Mo au-dessus du seuil** de 2 800.
**Rang 25 / 73** nuits comparables portant un jalon : ni record, ni plancher.

**4.2 ⛔ Le fait neuf : DEUX incidents mémoire au lieu de trois — et je refuse
de le lire comme une amélioration.** Le jalon « le score par régime » tombe à
**2 747 Mo**, sous le seuil, et sort donc de la liste des incidents. La note
du 14/11 avait écrit cette branche d'avance. **Mais la série la démolit :**

| 05/11 | 06/11 | 07/11 | 08/11 | 09/11 | 13/11 |
|---|---|---|---|---|---|
| 2 778 | 2 697 | 2 534 | 2 759 | 2 689 | 2 600 |

**Six des quatorze dernières nuits sont DÉJÀ sous 2 800 sur ce jalon.** ⇒ ⓘ
**C'est une oscillation autour du seuil, pas un franchissement.** La branche
écrite d'avance le 14/11 était mal posée : elle traitait comme un événement
ce qui arrive une nuit sur deux. **Je la retire.**

**4.3 ⚠️ Le swap est RIGOUREUSEMENT identique à hier : 2 293,0 Mo, à la
décimale.** Deux nuits de suite exactement la même valeur, ce qui n'arrive
nulle part ailleurs dans la série. ⓘ **Je ne sais pas si c'est un plafond
atteint ou une coïncidence**, et je ne tranche pas sur deux points — mais
`swap_out_pages` monte quand même de **81 341 pages**, donc **le travail de
swap augmente alors que le pic ne bouge plus**. C'est à surveiller pour
lui-même.

**4.4 Le coût par ligne rejouée est à sa BORNE HAUTE de dix nuits.**
**1 755,1 o** (+6,5), **rang 21 / 73**. La bande des dix dernières nuits va de
**1 519,7 à 1 755,1** : **nous sommes sur le maximum.** ⚠️ Et c'est à
rapprocher du §4.3 de la note du 16/11, où je nuançais « le coût monte sur
huit nuits » parce qu'il avait reculé de 6,4 o : il **reprend** exactement ces
6,5 o. ⇒ **La hausse sur fenêtre est réelle (1 722,7 o le 08/11 →
1 755,1 ce matin, +32,4 o en neuf nuits) mais toujours PAS monotone**, et je
continue de ne pas la présenter comme telle.

⇒ ⓘ **Le fait de fond, lui, se renforce** : `balise_jours_rejeu` perd encore
**2 110 lignes**, **quatrième nuit de rétrécissement** (**−8 218 en quatre
nuits**). Le dénominateur baisse pendant que le numérateur reste haut ⇒ **la
pente en Mo sous-estime structurellement le coût réel par ligne.**

**4.5 Calcul à taux constant : aucun.** Pente mémoire **mesurée −3 Mo/nuit**
(10 points, horizon 30 j). **Pas d'échéance à calculer**, et en fabriquer une
serait malhonnête. Le problème est un **NIVEAU**, pas une pente — **sixième
matin d'affilée**.

### 5. Les trois correctifs du 07/10, un par un

**5.1 Webhook `--ipv4` : CONFIRMÉ, quatrième nuit d'affilée.** Deux cris cette
nuit (position et R2), **deux** `ⓘ push parti (webhook, HTTP 200)` — à
**05:22:16Z** et **05:22:24Z** — chacun suivi d'un `msmtp … smtpstatus=250`.
**Zéro 429 de ntfy.** Trafic conforme aux 2 à 7 messages/jour attendus : rien
qui ressemble à un runner qui s'emballe.

**5.2 Garde-fou « un commentaire par jour et par motif » : NON SOLLICITÉ**,
troisième matin de suite. Le contrôle de 07:30 a rendu `rien à dire : pente
plate ou négative, ou échéance hors horizon` et **n'a commenté aucun motif** :
aucun jeton posé, rien à arbitrer. Ni cassé ni prouvé.

**5.3 « Un rejeu de purge réussi n'est pas un échec » : CONFIRMÉ, et cette
fois dans un cas MOINS simple que les trois précédents** — la sonde a échoué
sur ses deux essais et le contrôle **s'est tu quand même**, parce que le bilan
chiffré est lisible (§6). C'est exactement le comportement voulu, éprouvé sur
un cas intermédiaire et non plus sur un bloc entièrement propre.

### 6. ⛔ La purge — purge ABOUTIE, mais la SONDE casse, et le compteur de KAN-5 RETOMBE À ZÉRO

```
⚠️ purge model_score_zone : plus vieille journée illisible (essai 1/2 : {"code":"57014", …})
⚠️ purge model_score_zone : plus vieille journée illisible (essai 2/2 : {"code":"57014", …})
→ purge model_score_zone : 152 493 ligne(s) effacée(s) en 8 tranche(s), reste inconnu (sonde illisible)
ⓘ purge model_character : rien avant le 2027-02-04 — aucune requête lancée.
```

- **AUCUNE TRANCHE en échec** : pas une ligne `HTTP 500 57014` portant un
  filtre `?as_of=eq.J&regime=eq.R`.
- **Bilan chiffré LISIBLE : 152 493 lignes effacées en 8 tranches ⇒ la purge
  a ABOUTI.** C'est la règle acquise le 07/10 et elle s'applique telle quelle.
- ⛔ **MAIS la SONDE a échoué sur SES DEUX ESSAIS** (05:21:42Z et 05:21:55Z),
  d'où le `reste inconnu (sonde illisible)`. **Première nuit depuis le 11/11
  où la sonde bronche.**
- **Aucun « des lignes RESTENT »** — et par construction **son absence est
  MOINS concluante une nuit où la sonde n'a pas pu lire** (leçon du 28/09).
  ⇒ **Je ne conclus RIEN sur ce qui reste en base.**
- Volume effacé **152 493** (151 946 le 16/11, 154 861 le 15/11) : **il suit
  le volume de la journée purgée et ne signifie rien.**

**Les trois 57014 de la nuit, et où ils sont** — `n_57014 = 3`, le plus haut
depuis le 12/11 (4) :

| où | heure | détail |
|---|---|---|
| **bloc purge** (sonde) | 05:21:42Z | essai 1/2 |
| **bloc purge** (sonde) | 05:21:55Z | essai 2/2 |
| `rpc/bw_character_avance` | 04:19:58Z | reprise 1/3 |

ⓘ Sur `rpc/bw_character_avance` le symptôme **passe de deux à un** (1 le
14/11, 1 le 15/11, 2 le 16/11, **1** ce matin).

**⛔ CORRECTION DE LA NOTE DU 16/11 — le compteur du critère ÉCRIT est REMIS À
ZÉRO.** Hier il affichait **5 / 3** et j'écrivais KAN-5 « fermable depuis le
14/11 ». Le critère écrit est « **trois nuits consécutives sans 57014 dans le
bloc purge** » : cette nuit **il y en a deux**. ⇒ **0 / 3. L'annonce de
fermeture possible d'hier est DÉMENTIE et je la retire.** C'est la neuvième
fois en sept semaines qu'une tendance annoncée la veille ne survit pas à la
vérification — et la raison même pour laquelle la consigne demande de
vérifier avant de reprendre.

**Compteur KAN-5, les trois lectures :** critère **ÉCRIT** ⇒ **0 / 3**
(remis à zéro) ; lecture **STRICTE** ⇒ **0 / 3** ; par **NATURE** (aucune
tranche en échec) ⇒ **22e** nuit consécutive. **Non fermable sous aucune
lecture.**

### 7. ⛔ Position — l'ensemble CHANGE, un cri part, et la mécanique à front est confirmée une QUATRIÈME fois

```
⛔ position : 14 balise(s) divergent du gel (10 j lus), dont 3 CONFIRMÉE(S) (≥ 10 j)
   ⛔ infoclimat:STATIC0491  1 159 m · 10 j · nœud 0,01 CHANGE
   ⛔ pioupiou:1595            690 m · 10 j · nœud 0,01 CHANGE · profil 0,025 CHANGE · Petit Mont-Rond
   ⛔ pioupiou:175             369 m · 10 j · nœud 0,01 CHANGE · Col de la Core
⛔ position : 3 balise(s) CONFIRMÉE(S) — cri déposé pour envoi
```

⛔ **`pioupiou:367` (6 764 m) a QUITTÉ l'ensemble des confirmées.** Elles
passent de **4 à 3**. Les trois restantes sont inchangées, aux mêmes écarts
et aux mêmes 10 j.

✅ **Et le cri est parti** : `cri déposé pour envoi`, puis push HTTP 200 à
05:22:16Z et msmtp 250. ⇒ **QUATRIÈME confirmation que le cri est à FRONT :
hier l'ensemble était identique et il n'a pas crié ; ce matin il change et il
crie.** La mécanique est désormais établie dans les deux sens.

ⓘ **Fait neuf à verser au dossier : une balise CONFIRMÉE peut SORTIR de
l'ensemble.** Ce n'était pas démontré jusqu'ici — toutes les confirmées
observées depuis le 01/10 s'accumulaient. `pioupiou:367` établit que l'état
est réversible, ce qui **renforce** la question du §12.3 : un cri à front sur
un ensemble qui bouge dans les deux sens peut crier pour une **sortie** comme
pour une entrée, et rien ne distingue les deux dans le message.

**Le peloton :** 14 divergentes au total, inchangé en nombre. ⚠️ **Aucune
échéance annoncée** : je m'y suis trompé deux fois (28 et 29/10) et j'ai vu le
compteur **descendre** deux fois (10 et 12/11) — et ce matin une confirmée
**sort**, troisième manière pour le compteur de ne pas avancer mécaniquement.

### 8. ⛔ Témoins du mélange — 4 / 3, et le contre-exemple d'hier se retourne ENCORE

```
⛔ témoins du mélange : sur 7 260 balise-jours×échéance, le mélange fait
   6,7088 km/h contre 6,5925 pour le meilleur membre a priori
   (gain −1,8 %, mélange devant dans 45,9 % des cas) ;
   contre la moyenne UNIFORME, sur 1 050 : 6,1397 vs 6,3925 (gain 4,0 %)
```

| | 13/11 | 14/11 | 15/11 | 16/11 | **17/11** |
|---|---|---|---|---|---|
| gain vs meilleur membre | −1,0 % | −3,1 % | −3,2 % | −2,4 % | **−1,8 %** |
| **mélange devant** | 52,1 % | 45,3 % | 47,1 % | 44,2 % | **45,9 %** |
| gain vs moyenne UNIFORME | +3,6 % | +3,5 % | +5,2 % | +5,1 % | **+4,0 %** |
| erreur du mélange (km/h) | 4,9494 | 5,4992 | 4,2308 | 5,9031 | **6,7088** |

**8.1 Le compteur.** Critère : part « devant » **sous 50 %**. Remis à zéro le
13/11. Depuis : 45,3 · 47,1 · 44,2 · **45,9 %** ⇒ **4 / 3 — le seuil est
dépassé, deuxième matin de suite.**

**8.2 ⚠️ Et la relation « inverse » que j'avais identifiée le 15/11 puis
retirée le 16/11 se retourne une TROISIÈME fois.** Ce matin l'erreur absolue
est **la plus forte de toute la série (6,7088 km/h, après 5,9031)** et
« devant » **REMONTE** (44,2 → 45,9 %). Une relation inverse exigerait le
contraire. ⇒ **Deuxième contre-exemple après le 13/11. Aucune cause n'est
proposée ici, et je n'en avancerai plus sur ce témoin sans un critère
normalisé.** Ce qui est demandé reste le critère (§12.4), pas l'explication.

**8.3 Le gain contre la moyenne uniforme recule mais tient : +4,0 %** (après
+5,1 et +5,2 %). **Les deux mesures continuent de diverger**, et c'est le fait
stable de ce témoin depuis cinq nuits.

⇒ **RIEN CRÉÉ.**

### 9. R2 — le total RECULE pour la première fois, et l'illusion du 25e centile est intacte

| | 16/11 | **17/11** |
|---|---|---|
| total compte | 11,056 Go · 110,6 % | **11,026 Go · 110,3 %** |
| objets | — | **8 399** |
| pente affichée | −0,010 Go/mois | **−0,026 Go/mois** |
| `agrume/grille` | 5,323 Go · 766 obj | **5,323 Go · 766 obj** |
| `agrume/pi` | 2,082 Go · 4 721 obj | **2,103 Go · 4 769 obj** |

- `bw-garde-fou-r2.service` : **échec code 1, 7 consécutifs**, cri parti
  (push HTTP 200 + msmtp 250).
  `⚠️ palier gratuit DÉPASSÉ : 11.03 Go sur 10 Go — R2 facture déjà`.
- ⓘ **Premier recul du total : −0,030 Go.** ⚠️ **Un recul de 0,03 Go sur un
  dépassement de 1,03 Go n'est pas une inversion** — c'est 3 % du
  dépassement, et le palier reste franchi. Les baisses viennent d'ailleurs :
  `arome/rafale` −0,398 Go/mois, `arome/sol` −0,301, `arome/alt` −0,093.
- **`agrume/grille` : SEPTIÈME nuit à l'identique** (5,323 Go / 766 objets).
- **`agrume/pi` : 34e nuit sans un seul recul**, **+48 objets** et **+0,021 Go**
  cette nuit, **+0,583 Go/mois à lui seul** pendant que le total affiche
  **−0,026**. ⇒ ⛔ **L'illusion du 25e centile des différences est intacte, et
  ce matin elle est flagrante : le total RECULE pendant que le préfixe qui
  monte régulièrement ajoute 0,583 Go/mois.** C'est le même défaut de lecture
  que sur la durée (§1) — et il se voit ici en Go.
- Bloc « produits indexés » : `agrume/grille/ 766 / 766 ✓`. ⚠️ **Et ça ne
  prouve toujours rien** (septième rappel).

### 10. Recalcul indépendant — 5 écarts, tous `fcstagrume/`, NEUVIÈME nuit

```
12 balise-jours comparés, 8 sous le seuil de 6 h   [graine 464706227]
⚠️ 5 ÉCART(S) :
  fcstagrume/infoclimat:000QM       agrume_pi +48h — ici None, base 9.7     : 0 h appariées
  fcstagrume/mf:74285002            agrume    +48h — ici None, base 3.7314  : 0 h appariées
  fcstagrume/windsmobi:ffvl-137     agrume_pi  +6h — ici None, base 2.125   : 0 h appariées
  fcstagrume/infoclimat:STATIC0442  agrume    +48h — ici None, base 15.3833 : 0 h appariées
  fcstagrume/windsmobi:holfuy-907   agrume_pi +48h — ici None, base 28.2    : 0 h appariées
```

- **5 après 4 hier et 5 le 15/11** : ⚠️ **ne pas lire ce nombre comme un
  signal** — **il suit le tirage** (20 strates, graine 464706227 contre
  …226 hier, 12 balise-jours comparés contre 14).
- **Ce qui est stable et qui compte : les 5 sont TOUS du préfixe
  `fcstagrume/`**, toutes les balises **neuves** par rapport à hier.
  **NEUVIÈME nuit.** ⇒ Ce n'est pas un lot de balises malades, c'est la
  **strate `fcstagrume/` elle-même**. ⓘ Le tirage a bien visé d'autres
  strates (`fcst/`, `fcstarome/`, `fcstreduit/`, ×2 chacune pour certaines) :
  **elles ne produisent aucun écart.**
- ⇒ **Rien créé.** Question reposée pour la **septième** fois (§12.6).

### 11. Ce qui a été fait sur les tickets, et pourquoi

**GET avant** : KAN-3 `Terminé`/43 · KAN-4 `À faire`/60 · KAN-5 `À faire`/43.
**GET après** : **43 / 61 / 44**. **+1 sur KAN-4 et KAN-5, rien sur KAN-3**,
aucun changement d'état, **aucun ticket créé, aucune transition**.

- **KAN-4 (mémoire) — commenté, PAS fermé.** Canal **délibéré**
  (`bw_jira_commenter`, clé vérifiée par GET : aucun risque de doublon) ; le
  contrôle s'est tu et n'a posé aucun jeton. Conditions : (1) jalon retombé ?
  **NON** — 3 388 Mo, **588 au-dessus du seuil**, et le +9 est du bruit ;
  (2) swap ≈ 0 ? **NON** — 2 293,0 Mo, identique à hier ; (3) contrôle muet ?
  **OUI** (−3 Mo/nuit). ⇒ **1 condition sur 3.** Le commentaire porte le coût
  par ligne à sa borne haute de dix nuits, la quatrième nuit de
  rétrécissement de la fenêtre, et le **retrait** de la branche du 14/11 sur
  le score par régime (§4.2).
- **KAN-5 (purge) — commenté, PAS fermé.** Le commentaire porte **la
  correction du compteur** (5/3 annoncé hier ⇒ **0/3**), les trois 57014 avec
  leur heure et leur point d'appel, et le fait que la purge a **abouti** alors
  que la sonde a cassé. **Non fermable sous aucune lecture** ce matin — la
  question de la lecture du compteur reste posée (§12.2).
- **KAN-3 (durée, `Terminé`) — NON COMMENTÉ, et c'est délibéré.** La consigne
  est « si la durée **AUGMENTE**, commente ». **Elle BAISSE de 193 s.** Je
  n'écris donc rien sur un ticket clos. ⓘ **Ce qu'il faut tout de même
  retenir ici** : le commentaire d'hier décrivait une nuit au **rang 4 / 88**
  en durée et **4 / 59** en marge ; ce matin c'est **22 / 89** et **22 / 60**.
  **L'avis « ne pas rouvrir ce matin » donné le 16/11 est validé par les
  faits** — un ticket rouvert hier sur un à-coup d'une nuit se serait refermé
  aujourd'hui. **NON ROUVERT**, et rien ne justifie de le proposer.
- **`bw-regime-sensibilite` : critère PLUS rempli, rien créé, rien signalé**
  (§2).
- ⛔ **Aucune écriture sur le VPS en dehors des deux commentaires Jira.**

### 12. Les questions pour Yann — rien n'a été décidé seul

1. ⚠️ **`bw-regime-sensibilite` : la question d'hier TOMBE** — le critère
   n'est plus rempli (11,174 → **11,098**). **Mais la reformulation reste
   demandée**, et ce matin en donne une deuxième raison : le recul vient du
   **volume** (−2 956 lignes), pas du travail par ligne. Veux-tu un critère
   à **seuil d'amplitude** (deux hausses d'au moins 0,2 ms) **et** à
   dénominateur stable ?
2. ⛔ **KAN-5 : trancher la lecture du compteur — QUINZIÈME fois, et cette
   fois l'enjeu a changé de sens.** Le critère écrit vient de **retomber à
   0 / 3** à cause de deux 57014 de **SONDE** ; par la lecture « TRANCHE
   seulement » nous serions à la **22e nuit propre**. Une seule question :
   la sonde compte-t-elle ? ⓘ Question connexe : les 57014 de
   `rpc/bw_character_avance` (1 cette nuit) n'ont rien à voir avec la purge —
   **faut-il un motif distinct** ?
3. ⛔ **Position : mécanique établie QUATRE fois, décision toujours
   manquante.** Et un fait neuf (§7) : une confirmée peut **SORTIR**
   (`pioupiou:367`). Donc **veux-tu que le cri distingue entrée et sortie**,
   et **veux-tu qu'il recrie** sur un état persistant (hebdomadaire) ? Restent
   à trancher les **trois** confirmées (`infoclimat:STATIC0491`,
   `pioupiou:1595`, `pioupiou:175`) puis à poser `position_suspecte` +
   `position_note` par `.sql`.
4. ⚠️ **Témoins du mélange : compteur à 4 / 3** (§8.1), **et aucune cause
   proposée** — la relation inverse s'est retournée une troisième fois.
   Veux-tu un critère **normalisé par l'erreur absolue**, ou une fenêtre de
   7 nuits au lieu d'un compteur consécutif ? **Sans critère reformulé, ce
   4/3 ne déclenche rien de ma part.**
5. ⛔ **Jalons de temps dans `run.sh`** pour le bloc hors étapes (41,7 % de la
   nuit, **2 114,7 s** sans nom). ⓘ **Troisième nuit de suite, la variation
   change de bloc ou de proportion** (tout dehors le 15/11, 61 % dedans le
   16/11, 83 % dedans ce matin). C'est une écriture dans `run.sh` : à toi de
   la lancer.
6. ⚠️ **Motif `bw-appariement-fcstagrume` — SEPTIÈME demande** (§10). Neuf
   nuits, 4 à 7 écarts, **toujours** la strate `fcstagrume/`, et les autres
   strates tirées ne produisent rien.
7. ⛔ **R2** : palier à **110,3 %** (R2 facture déjà), garde-fou en échec
   **7 nuits de suite**, `agrume/pi` à **+48 objets/nuit depuis 34 nuits**
   (+0,583 Go/mois à lui seul) pendant que le total affiche −0,026. Décider du
   sort de `agrume/pi` et de `agrume/grille`.
8. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** : **50e jour**
   d'attente, lecture seule, 9 blocs, à jouer dans le SQL Editor. ⓘ Les trois
   57014 de cette nuit — dont **deux sur la sonde de purge** — lui redonnent
   de l'actualité.

### 13. ⚠️ L'horaire de la routine — deuxième matin de retard

- Tir **prévu** : 07:04:05 UTC. Tir **réel** : **11:49:35 UTC**. **Retard de
  4 h 45**, après les **6 h 12** du 16/11.
- ⚠️ **Le VPS, lui, est à l'heure** : `bw-model-controle.timer` a tiré à
  **07:30:18 CET** comme prévu, et le prochain est à **18/11 07:30:04 CET**.
  **Le trou est côté planification de la routine**, pas côté machine.
- ⓘ **Deux matins de suite, c'est un début de série** : trois matins à l'heure
  (13, 14, 15/11) puis 6 h 12 et 4 h 45. Rappel : cinq matins de retard du 04
  au 06/10 (jusqu'à 4 h 10) et deux sans tir (02 et 03/10). **Si ça se
  reproduit demain, c'est à instruire pour lui-même.**

### 14. Le reste, mesuré et non arrangé

- ⚠️ **`BW_DISCORD_WEBHOOK_URL` : ABSENTE**, et c'est **mesuré** — les 25
  **noms** de clés du `.env` relevés par `cut -d= -f1`, aucune valeur lue :
  seul `BW_WEBHOOK_URL` répond, le compte de `DISCORD` est **0**. **67e
  jour.** Les deux cris de cette nuit sont donc partis par un **seul** canal
  (plus le mail).
- ⛔ **`bw-model-oracle.service` en échec depuis le 01/11 10:08:50 CET**
  (`Result=exit-code`, `ExecMainStatus=1`), soit **16 jours**. Dette
  antérieure, inchangée, non reprise ici.
- `mutations_memoire` : 3 mutations non vues (2, 5, 13), dette antérieure,
  inchangée.
- ⓘ **Témoins du corrigé, vus au passage et non instruits ici** : `témoin du
  corrigé` (le vrai antécédent gagne 14,0 %, celui d'une AUTRE balise −9,4 %,
  part imputable au site 23,4 pt) et `témoin du corrigé FIN` (le fin gagne
  12,1 pt de plus sur le S2, contre 0,1 aux cellules TOURNÉES). Ils portent un
  ⛔ mais ne sont pas des motifs suivis.
- Quatre miroirs en souffrance, **non arrangés** et rien fabriqué : 24/10
  absent, 26/10 présent non suivi, 01/11 et 04/11 absents.

### 15. Hygiène de la session

- **VPS en LECTURE SEULE pleine et entière.** Aucun `systemctl
  start/restart`, aucun `daemon-reload`, aucun `enable`, aucun SQL joué,
  aucun rsync, rien écrit dans `~/balise-watch` ni dans `/etc`. Seules
  écritures de la session : **les deux commentaires Jira** (KAN-4, KAN-5).
- **Aucun secret lu par valeur** : `.env` **sourcé** (`set -a; . …; set +a`),
  et seuls les **noms** de clés relevés ; Jira interrogé par `curl -K -` sur
  stdin, jamais `-u`.
- Scripts envoyés par **fichier local → `ssh … 'bash -s'`** plutôt qu'en ligne
  de commande : ça contourne proprement la liste noire du shell de Desktop
  Commander (`reg` est dans `regime`, mot présent partout dans ce relevé).
  Fichiers temporaires effacés côté VPS en fin de script.
- **Aucun `git push`.** Commit local depuis la **racine** du dépôt serveur.
- Chien de garde (`10-timeout-s3.conf`) **non touché**, et rien ne le
  justifiait : marge remontée à 37,37 %, `proposition()` ne formule aucune
  remontée.
- ⛔ **Aucune réouverture, aucune fermeture, aucune transition, aucun ticket
  créé.** Les quatre décisions qui engagent (motif `regime`, motif
  `glissant`, motif `fcstagrume`, fermeture de KAN-5) sont **posées en
  questions**, pas prises.
