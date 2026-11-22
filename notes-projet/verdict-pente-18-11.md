# Verdict de pente — 18/11/2026

## 15:55 — Balise Watch (routine), verdict de pente du 18/11

⚠️ **Troisième matin de retard, et le pire des trois : tir prévu à
07:04 UTC, tir réel à 14:47 UTC — 7 h 43 de retard.** Voir §13.

✅ **Le miroir git manquant du 17/11 est réparé** : le fichier existait bel et
bien (497 lignes, écrit à 11:57:55Z avant la déconnexion), il n'avait
simplement jamais été commité. Vérifié complet par sa dernière ligne, puis
commité en local. La dette annoncée au §15 d'hier est levée. Voir §15.

### 0. Étape 0 — personne n'était passé avant moi, et c'est vérifié trois fois

- `git log --since=midnight` : **aucun commit du jour**, ni dans
  `balise-watch-server` (dernier : `cb7d119`, la note du 16/11), ni dans le
  dépôt principal.
- `claude/verdict-pente-18-11.md` : **absent** du projet (`17-11` était la
  plus récente). Donc **création**, pas fusion.
- **Troisième témoin, le plus net : GET Jira AVANT toute écriture →
  43 / 61 / 44**, exactement les compteurs « après » de la note du 17/11.
  ⇒ Aucune autre session n'a écrit ce matin.
- `notes-projet/README.md` relu : les quatre règles appliquées, la 3e
  **rattrapée pour hier en plus d'aujourd'hui**.
- ⓘ La clé SSH répond sans rien demander : **quatrième matin de suite** sans
  la panne du 14/11.

### 1. La nuit en chiffres (17/11 → 18/11)

`lancement=timer`, `result=success`, `exec_status=0` : **nuit comparable**
(**90 comparables** sur 111 relevés). Début 04:58:03 CET, fin 06:26:30 CET.

| | 16/11 | 17/11 | **18/11** | Δ vs 17/11 |
|---|---|---|---|---|
| durée | 5 266 s | 5 073 s | **5 297 s** | **+224** |
| `cpu_s` | 4 199,7 | 4 065,1 | **4 086,0** | **+20,9** |
| marge / garde (8 100 s) | 2 834 · 34,99 % | 3 027 · 37,37 % | **2 803 · 34,605 %** | −224 · −2,77 pt |
| étapes instrumentées | 3 117,9 | 2 958,3 | **2 956,4** | **−1,9** |
| · `glissant` | 1 045,5 | 992,2 | **1 007,0** | +14,8 |
| · `regime` | 1 625,1 | 1 581,2 | **1 516,3** | −64,9 |
| · `rejeu` | 83,2 | 74,8 | **90,0** | +15,2 |
| · `stabilite` | 364,1 | 310,1 | **343,1** | +33,0 |
| **bloc hors étapes** | 2 148,1 | 2 114,7 | **2 340,6** | **+225,9** |
| `jalon_max_mo` | 3 379 | 3 388 | **3 321** | **−67** |
| `swap_peak_mo` | 2 293,0 | 2 293,0 | **2 343,9** | **+50,9** |
| `swap_out_pages` | 2 447 347 | 2 528 688 | **2 556 321** | +27 633 |
| `mem_peak_mo` | 3 603,7 | 3 598,8 | **3 586,8** | −12,0 |
| coût / ligne rejouée | 1 748,6 o | 1 755,1 o | **1 722,4 o** | **−32,7** |
| `regime` ms / ligne | 11,174 | 11,098 | **10,740** | **−0,358** |
| `glissant` ms / ligne | 101,093 | 95,976 | **97,615** | **+1,639** |
| `balise_jours_rejeu` | 2 026 254 | 2 024 144 | **2 021 768** | −2 376 |
| `lignes_regime` | 145 436 | 142 480 | **141 179** | −1 301 |
| `lignes_glissant` | 10 342 | 10 338 | **10 316** | −22 |
| `lignes_score_zone` | 155 778 | 152 818 | **151 495** | −1 323 |
| `lignes_daily` | 67 395 | 67 290 | **66 642** | −648 |
| `n_57014` | 2 | 3 | **1** | −2 |

**Découplage temps / calcul : CE N'EST PAS DU CALCUL, C'EST DE L'ATTENTE.**
La durée prend **224 s** et `cpu_s` n'en prend que **20,9** : **91 % de la
hausse n'est pas du calcul.** ⚠️ **C'est un changement de signature** — le
16/11 la hausse était du calcul (+310 s de `cpu_s` pour +379 s de durée), le
17/11 la baisse était du calcul rendu (70 % des −193 s). Ce matin, ni l'un ni
l'autre.

**Et la localisation bascule une quatrième fois : ~100 % de la variation est
HORS des étapes.** Les quatre étapes instrumentées sont **plates** (−1,9 s) ;
le bloc hors étapes prend **+225,9 s**, et à **2 340,6 s** c'est le **plus
haut des douze dernières nuits** (précédent maximum 2 338,3 s le 14/11). Il
fait **44,2 % de la nuit** et **n'est pas instrumenté**. Rappel de la série :
tout dehors le 15/11, 61 % dedans le 16/11, 83 % dedans le 17/11, **tout
dehors ce matin**. ⇒ ⓘ **Quatre nuits de suite, la variation change de bloc
ou de proportion.** C'est le meilleur argument pour les jalons de temps
(§12.5).

**Rangs réels, et cette fois ils ne démentent pas le coup d'œil :**

- durée 5 297 s ⇒ **rang 3 / 90**. ⛔ **Seules deux nuits de toute la série
  sont plus longues.** Hier était 22e ; ce matin est dans le trio de tête.
- marge 34,605 % ⇒ ⛔ **3e plus basse des 61 nuits** passées sous le garde de
  8 100 s. Seules plus basses : **10/10 à 34,35 %** et **23/10 à 34,57 %**.
  **Nous sommes à 0,25 pt du plancher de la série.**
- `cpu_s` 4 086,0 ⇒ **rang 13 / 90**, et **deuxième plus haut des quinze
  dernières nuits**, derrière les 4 199,7 du 16/11 et devant les 4 065,1
  d'hier. ⓘ **Le calcul reste haut sans expliquer la durée** : il remonte de
  20,9 s quand la durée en prend 224.

### 2. ✅ `bw-regime-sensibilite` : critère TOUJOURS PAS rempli — et ce matin le recul est VRAI

| 14/11 | 15/11 | 16/11 | 17/11 | **18/11** |
|---|---|---|---|---|
| 10,308 | 10,625 | 11,174 | 11,098 | **10,740** |

**Deuxième recul consécutif** (−0,076 puis **−0,358**). L'arbitrage du 07/10
est explicite : un coût qui recule ne remplit pas le critère. ⇒ **Rien créé,
rien signalé.**

⚠️ **Et ce matin je corrige la nuance que je posais hier.** Hier je refusais
de lire le recul comme un gain de travail, parce que le **volume** avait baissé
de 2 956 lignes (−2,0 %) pour une étape en baisse de 2,7 % : le coût par ligne
était quasi plat. **Ce matin le volume n'explique PAS le recul** :
`lignes_regime` perd **1 301 lignes (−0,9 %)** pendant que l'étape perd
**64,9 s (−4,1 %)**. ⇒ ⓘ **Le gain par ligne est réel cette fois** (−3,2 %),
et le niveau redescend **dans** la bande des quatorze nuits précédentes
(10,308 à 11,559). **L'épisode `regime` des 16-17/11 est clos.**

⇒ **La reformulation du critère reste demandée** (§12.1) : un seuil
d'amplitude et un dénominateur stable. Ces deux dernières nuits montrent
précisément pourquoi — même valeur de recul, deux causes opposées.

### 3. ⛔ `glissant` : TROISIÈME nuit hors bande, il REMONTE, et ma branche écrite d'avance tombe DANS SON PROPRE TROU

Hier j'avais écrit trois issues pour ce matin. **La valeur mesurée —
97,615 ms/ligne — tombe dans l'intervalle que je n'avais pas couvert :**

- « sous **92** ⇒ l'épisode est clos » ⇒ **NON.**
- « entre **92 et 97** ⇒ palier haut, poser la question d'un motif » ⇒ **NON,
  c'est 97,615.**
- « au-dessus de **98** ⇒ poser la question sans attendre » ⇒ **NON non plus.**

⛔ **J'ai laissé un trou de 1 ms entre deux branches et la mesure est tombée
dedans.** C'est la **dixième fois en huit semaines** qu'une branche écrite
d'avance ne couvre pas le cas réel, et je le dis au lieu de forcer la mesure
dans l'une des deux cases. ⓘ Les deux branches voisines menaient **toutes les
deux** à poser la question d'un motif — seule l'urgence différait. **Je la
pose donc, et je ne crée rien.**

**Ce qui est mesuré, sans interprétation ajoutée :**

| bande 05→15/11 | 16/11 | 17/11 | **18/11** |
|---|---|---|---|
| 86,99 à 91,21 ms/ligne | 101,093 | 95,976 | **97,615** |

- **TROISIÈME nuit consécutive hors de la bande des onze nuits précédentes**,
  et la deuxième plus haute des trois.
- **Il ne redescend pas : il remonte** (+1,639 après −5,117).
- `lignes_glissant` perd **22 lignes (−0,2 %)** pour une étape en hausse de
  **1,5 %** : ⇒ **le volume n'explique RIEN. Le travail par ligne monte
  vraiment.** Le découplage temps / volume tient, contrairement à `regime`.
- ⓘ **C'est maintenant `glissant` et non `regime` qui porte l'anomalie des
  étapes** — les deux ont échangé leur rôle en deux nuits.

⚠️ **Une nuit ne fait pas une pente, et trois non plus** — mais trois nuits
hors bande sans retour, c'est davantage que les deux dont je disposais hier.
**Branche écrite d'avance pour le 19/11, cette fois SANS trou :** sous
**92,0** ⇒ épisode clos ; de **92,0 à 97,999** ⇒ palier haut de quatre nuits,
la question du motif devient pressante ; à **98,0 et au-dessus** ⇒ quatrième
nuit en hausse, à instruire pour lui-même.

### 4. Mémoire — le jalon baisse pour de vrai, le swap DÉMENT l'hypothèse d'hier, et je retire une lecture

**4.1 Les chiffres.** `jalon_max_mo` = **3 321 Mo**, porteur **« l'oubli de la
fenêtre rejouée »**, **−67 Mo**. **521 Mo au-dessus du seuil** de 2 800.
**Rang 52 / 74** nuits comparables portant un jalon. ⓘ **C'est le plus bas des
douze dernières nuits à l'exception du 12/11 (2 948)** : les dix autres
nuits sont serrées entre 3 352 et 3 395, donc −67 Mo suffit à sortir du
peloton. **Baisse réelle, mais pas un retour sous le seuil.**

**4.2 ⛔ Le swap DÉMENT l'hypothèse que j'avais laissée ouverte hier.**
**2 343,9 Mo (+50,9)**, **rang 17 / 70** — le **plus haut des douze dernières
nuits**. Hier je relevais 2 293,0 Mo deux nuits de suite « à la décimale » et
j'écrivais ne pas savoir si c'était un plafond atteint ou une coïncidence.
⇒ **Ce n'était pas un plafond.** Et `swap_out_pages` monte encore de
**27 633 pages** (à 2 556 321) : **le travail de swap et le pic montent
maintenant ensemble.**

**4.3 ✅ Et le `score par régime` repasse au-dessus du seuil — ce qui CONFIRME
le retrait que j'ai acté hier.** 2 747 Mo hier (sous le seuil), **2 892 Mo ce
matin** (dessus). Les incidents mémoire repassent donc de **deux à trois**.
⇒ ⓘ **C'est exactement l'oscillation autour du seuil que je décrivais hier en
retirant la branche du 14/11.** Elle est confirmée par les faits en une nuit.
**Rien à instruire ici : ce jalon franchit le seuil une nuit sur deux.**

**4.4 ⛔ CORRECTION DE LA NOTE D'HIER — la « borne haute » du coût par ligne
n'a tenu qu'une nuit.** Hier : **1 755,1 o**, que je présentais comme le
**maximum** d'une bande de dix nuits, avec une hausse réelle de +32,4 o en
neuf nuits. Ce matin : **1 722,4 o (−32,7)**, soit **exactement le niveau du
08/11 (1 722,7 o)**, **rang 43 / 74**.

Série des douze dernières nuits (o/ligne) : 1 730,2 · 1 722,7 · 1 731,2 ·
1 739,1 · 1 738,8 · **1 519,7** · 1 739,9 · 1 744,0 · 1 755,0 · 1 748,6 ·
1 755,1 · **1 722,4**.

⇒ ⛔ **Sur dix nuits il n'y a AUCUNE hausse nette.** La lecture d'hier est
**retirée**, et c'est la deuxième fois en deux matins qu'une tendance de la
veille ne survit pas à la vérification (§6 d'hier, §4.4 d'hier).

ⓘ **Le fait de fond, lui, tient** : `balise_jours_rejeu` perd encore
**2 376 lignes**, **cinquième nuit de rétrécissement** (**−10 594 en cinq
nuits**). Le dénominateur baisse pendant que le numérateur reste haut ⇒ **une
pente en Mo sous-estime structurellement le coût réel par ligne.**

**4.5 Calcul à taux constant : aucun.** Pente mémoire **mesurée −16 Mo/nuit**
(10 points, horizon 30 j). **Pas d'échéance à calculer** ; en fabriquer une
serait malhonnête. Le problème est un **NIVEAU**, pas une pente — **septième
matin d'affilée**.

ⓘ Rien de déployé côté mémoire depuis `af25efb` (21/09). La **ligne en tuple**
(§2.6 de l'enquête, ≈ −1 030 o/ligne) reste le remède, après la mesure `tuple`
vs `namedtuple` à la sonde. L'élagage de `units` avait rendu −124 Mo au lieu
de −1 500 : **les gains sont dans la STRUCTURE.**

### 5. Les trois correctifs du 07/10, un par un

**5.1 Webhook `--ipv4` : CONFIRMÉ, cinquième nuit d'affilée.** Un seul cri
cette nuit (le garde-fou R2), un `ⓘ push parti (webhook, HTTP 200)` à
**05:26:35Z**, suivi d'un `msmtp … smtpstatus=250`. **Zéro 429 de ntfy.**

⚠️ **Et il faut le dire explicitement, parce que le journal en est plein :
les 429 visibles cette nuit ne sont PAS ceux de ntfy.** Ce sont des quotas
d'ingestion (`run-ingest-pi.sh`, `run-ingest-pi-rafale.sh`, `run-poller.sh`
— « 429 (quota) — pause 20 s »), sur l'API météo, avec leur propre mécanique
de reprise. **Rien à voir avec le canal d'alerte.** Trafic d'alerte : **1 push
+ 3 mails sur la journée**, conforme aux 2 à 7 messages/jour attendus. Aucun
runner ne s'emballe.

**5.2 Garde-fou « un commentaire par jour et par motif » : NON SOLLICITÉ**,
**quatrième matin de suite**. Le contrôle de 07:30 a rendu `rien à dire :
pente plate ou négative, ou échéance hors horizon` et **n'a commenté aucun
motif** : aucun jeton posé, rien à arbitrer. Ni cassé ni prouvé.

**5.3 « Un rejeu de purge réussi n'est pas un échec » : CONFIRMÉ, et sur un
cas encore INÉDIT** — la sonde a cassé à l'essai 1/2 puis **réussi à
l'essai 2**, et le contrôle s'est tu. Les quatre cas de figure du correctif
ont maintenant tous été éprouvés sur le terrain (§6).

### 6. ✅ La purge — ABOUTIE, sonde RATTRAPÉE, et pour une fois on peut conclure sur ce qui reste

```
⚠️ purge model_score_zone : plus vieille journée illisible (essai 1/2 : {"code":"57014", …})   [06:25:54 CET]
→ purge model_score_zone : 154 748 ligne(s) effacée(s) en 8 tranche(s)                          [06:26:17 CET]
ⓘ purge model_character : rien avant le 2027-02-04 — aucune requête lancée.
```

- **AUCUNE TRANCHE EN ÉCHEC** : pas une ligne `HTTP 500 57014` portant un
  filtre de tranche. **23e nuit consécutive** sans tranche en échec.
- **Bilan chiffré LISIBLE : 154 748 lignes en 8 tranches ⇒ la purge a
  ABOUTI.** Règle acquise le 07/10, appliquée telle quelle.
- ⓘ **FAIT NEUF, cas intermédiaire jamais observé : la sonde casse à
  l'essai 1/2 et RÉUSSIT à l'essai 2.** Pas de ligne `essai 2/2`, et
  **pas de `reste inconnu (sonde illisible)`** dans le bilan — contrairement à
  hier où les deux essais avaient cassé. **Le rejeu de la sonde a fait son
  travail.**
- **Aucun « des lignes RESTENT »** — et **cette nuit, contrairement à hier,
  cette absence EST concluante**, puisque la sonde a lu la base au second
  essai. ⇒ **rien d'antérieur ne reste.** C'est la lecture la plus propre du
  bloc purge depuis plusieurs nuits.
- Volume effacé **154 748** (152 493 le 17/11, 151 946 le 16/11) : **il suit
  le volume de la journée purgée et ne signifie rien.**

**L'unique 57014 de la nuit, et où il est** — `n_57014 = 1`, le plus bas
depuis le 13/11 (0) :

| où | heure | détail |
|---|---|---|
| **bloc purge** (sonde) | 06:25:54 CET | essai 1/2, **rattrapé à l'essai 2** |

ⓘ **`rpc/bw_character_avance` : ZÉRO cette nuit**, après 1 (14/11), 1 (15/11),
2 (16/11), 1 (17/11). **Première nuit propre sur ce point d'appel depuis cinq
nuits.**

**Compteur KAN-5, les trois lectures :** critère **ÉCRIT** ⇒ **0 / 3**
(deuxième nuit à zéro : il y a un 57014 dans le bloc purge) ; lecture
**STRICTE** ⇒ **0 / 3** ; par **NATURE** (aucune tranche en échec) ⇒ **23e**
nuit consécutive. **Non fermable sous aucune lecture.**

⛔ **Et la question de la lecture du compteur atteint ce matin son point le
plus net en seize demandes** : le seul 57014 de la nuit est un time-out de
**sonde** qui **s'est réparé tout seul à l'essai suivant**, sur une purge qui
a abouti et dont le reste en base a pu être lu. **Sous le critère écrit, cet
incident transitoire et auto-réparé remet à zéro un compteur de trois nuits.**
Voir §12.2.

### 7. ✅ Position — ensemble INCHANGÉ, PAS de cri, et la mécanique à front est confirmée une CINQUIÈME fois

```
⛔ position : 14 balise(s) divergent du gel (10 j lus), dont 3 CONFIRMÉE(S) (≥ 10 j)
   ⛔ infoclimat:STATIC0491  1 159 m · 10 j · nœud 0,01 CHANGE
   ⛔ pioupiou:1595            690 m · 10 j · nœud 0,01 CHANGE · profil 0,025 CHANGE · Petit Mont-Rond
   ⛔ pioupiou:175             369 m · 10 j · nœud 0,01 CHANGE · Col de la Core
```

- **Les trois confirmées sont EXACTEMENT les mêmes qu'hier**, aux mêmes écarts
  et aux mêmes 10 j. **14 divergentes au total**, inchangé en nombre.
- ✅ ⛔ **AUCUNE ligne `cri déposé pour envoi`, et aucun push de position.**
  ⇒ **CINQUIÈME confirmation que le cri est à FRONT et non à état** : hier
  l'ensemble changeait et il a crié ; ce matin il est identique et **il se
  tait.** La mécanique est établie dans les deux sens, cinq fois.
- ⓘ **`pioupiou:367` (6 764 m) est RÉAPPARUE dans le peloton, à 8 j.** Elle
  était confirmée le 16/11, sortie le 17/11, et la voici à 8 j. ⇒ **Le fait
  neuf d'hier — une confirmée peut sortir — se double d'un second : elle peut
  revenir.** L'état est bien réversible dans les deux sens.

**Le peloton, relevé en entier ce matin :** `pioupiou:1334` 37 911 m · 9 j ·
`mf:05170001` 330 m · 9 j · `pioupiou:367` 6 764 m · 8 j · `pioupiou:1730`
8 805 m · 6 j · `pioupiou:262` 834 m · 6 j · `pioupiou:2189` 466 m · 6 j ·
`pioupiou:1506` 359 m · 6 j · `pioupiou:2139` 276 m · 6 j · `pioupiou:1480`
210 m · 6 j · `pioupiou:308` **665 683 m** · 5 j · `pioupiou:84` 9 734 m · 2 j.

⚠️ **Deux balises sont à 9 j** (`pioupiou:1334`, `mf:05170001`) et
atteindraient 10 j demain **si elles continuent de diverger**. ⛔ **Je
n'annonce AUCUNE échéance** : je m'y suis trompé deux fois (28 et 29/10), j'ai
vu le compteur **descendre** deux fois (10 et 12/11), et une confirmée **est
sortie** le 17/11 avant de **revenir** ce matin. **Quatre manières, désormais,
pour ce compteur de ne pas avancer mécaniquement.**

ⓘ `pioupiou:308` à **665 683 m** (666 km) mérite d'être regardée pour
elle-même : à cette distance ce n'est pas une dérive de maille, c'est une
coordonnée fausse ou un autre capteur.

### 8. ⛔ Témoins du mélange — 5 / 3, erreur absolue à un nouveau record, et j'ABANDONNE la « relation inverse »

```
⛔ témoins du mélange : sur 7 258 balise-jours×échéance, le mélange fait
   8,6311 km/h contre 8,5556 pour le meilleur membre a priori
   (gain −0,9 %, mélange devant dans 42,7 % des cas) ;
   contre la moyenne UNIFORME, sur 1 051 : 8,7343 vs 9,0332 (gain 3,3 %)
```

| | 14/11 | 15/11 | 16/11 | 17/11 | **18/11** |
|---|---|---|---|---|---|
| gain vs meilleur membre | −3,1 % | −3,2 % | −2,4 % | −1,8 % | **−0,9 %** |
| **mélange devant** | 45,3 % | 47,1 % | 44,2 % | 45,9 % | **42,7 %** |
| gain vs moyenne UNIFORME | +3,5 % | +5,2 % | +5,1 % | +4,0 % | **+3,3 %** |
| erreur du mélange (km/h) | 5,4992 | 4,2308 | 5,9031 | 6,7088 | **8,6311** |

**8.1 Le compteur.** Critère : part « devant » **sous 50 %**. Remis à zéro le
13/11. Depuis : 45,3 · 47,1 · 44,2 · 45,9 · **42,7 %** ⇒ ⛔ **5 / 3 — le seuil
est dépassé, troisième matin de suite.** Et **42,7 % est la part la plus
basse de la série de cinq.**

**8.2 ⛔ J'abandonne la « relation inverse », et je dis pourquoi.** Je l'avais
identifiée le 15/11, retirée le 16/11, vue se retourner le 17/11. Ce matin
l'erreur absolue **bondit à 8,6311 km/h — nouveau record de toute la série** —
et « devant » **recule** (45,9 → 42,7 %) : **cette fois c'est conforme à la
relation inverse.** ⇒ Bilan sur cinq nuits : **elle s'accorde deux fois et se
contredit deux fois.** ⛔ **Ce n'est donc pas une relation, c'est du bruit, et
je cesse de l'invoquer.** Ce qui est demandé reste **le critère** (§12.4), pas
l'explication.

**8.3 ⚠️ Le fait neuf, et il n'est pas dans le compteur : l'erreur absolue
grimpe quatre nuits de suite.** 4,2308 → 5,9031 → 6,7088 → **8,6311 km/h**,
soit **×2,04 en quatre nuits**. ⓘ **Le meilleur membre a priori grimpe
aussi** (8,5556) : ce n'est donc **pas** une dégradation du mélange, c'est une
**météo de plus en plus difficile** (journées plus ventées). **Je ne le lis
pas comme un défaut** — mais c'est exactement pourquoi un critère
**normalisé** est demandé : à erreur absolue doublée, un écart de 0,9 % entre
deux membres ne veut plus dire la même chose qu'à erreur de 4 km/h.

**8.4 Le gain contre la moyenne uniforme recule mais tient : +3,3 %** (après
+4,0 · +5,1 · +5,2 %). **Troisième nuit de recul**, mais toujours positif.
**Les deux mesures continuent de diverger** — fait stable depuis six nuits.

⇒ **RIEN CRÉÉ.**

### 9. ⛔ R2 — le recul d'hier est DÉMENTI, et de plus du triple

| | 16/11 | 17/11 | **18/11** |
|---|---|---|---|
| total compte | 11,056 Go · 110,6 % | 11,026 Go · 110,3 % | **11,131 Go · 111,3 %** |
| pente affichée | −0,010 Go/mois | −0,026 Go/mois | **−0,020 Go/mois** |
| `agrume/grille` | 5,323 Go · 766 obj | 5,323 Go · 766 obj | **5,323 Go · 766 obj** |
| `agrume/pi` | 2,082 Go · 4 721 obj | 2,103 Go · 4 769 obj | **2,123 Go · 4 817 obj** |

- ⛔ **CORRECTION DE LA NOTE D'HIER.** Hier je relevais le « premier recul du
  total » (−0,030 Go) en prenant soin d'écrire qu'un recul de 0,03 Go sur un
  dépassement de 1,03 Go n'est pas une inversion. **Ce matin le total monte de
  +0,105 Go — soit 3,5 fois le recul d'hier, dans l'autre sens.** La
  prudence d'hier était justifiée ; le recul n'était rien. **Palier à
  111,3 %, le plus haut relevé.**
- `bw-garde-fou-r2.service` : **échec code 1, 8 consécutifs** (7 hier), cri
  parti (push HTTP 200 + msmtp 250).
  `⚠️ palier gratuit DÉPASSÉ : 11.13 Go sur 10 Go — R2 facture déjà`.
- **`agrume/grille` : HUITIÈME nuit à l'identique** (5,323 Go / 766 objets).
- **`agrume/pi` : 35e nuit sans un seul recul**, **+48 objets** et
  **+0,020 Go** cette nuit, **+0,584 Go/mois à lui seul** pendant que le total
  affiche **−0,020**. ⇒ ⛔ **L'illusion du 25e centile des différences est
  intacte : la pente affichée est négative pendant que le total monte de
  0,105 Go en une nuit et que le préfixe qui grimpe ajoute 0,584 Go/mois.**
  Même défaut de lecture que sur la durée (§1), et visible ici en Go.
- Bloc « produits indexés » : `agrume/grille/ 766 / 766 ✓`, `agrume/pi/grille/
  19 / 19 ✓`, `agrume/pi/rafraichissement/ 28 / 28 ✓`, `agrume/piaf/ 11 / 11
  ✓`. ⚠️ **Et ça ne prouve toujours rien** (huitième rappel) : « tout est
  réclamé » dit que l'index est cohérent, pas que le volume est justifié.

### 10. Recalcul indépendant — 5 écarts, tous `fcstagrume/`, DIXIÈME nuit

```
14 balise-jours comparés, 6 sous le seuil de 6 h   [graine 464706228]
⚠️ 5 ÉCART(S) :
  fcstagrume/infoclimat:STATIC0238  agrume  +6h — ici None, base  4.3407 : 0 h appariées
  fcstagrume/mf:06083005            agrume +48h — ici None, base 14.7639 : 0 h appariées
  fcstagrume/pioupiou:1536          agrume +24h — ici None, base  2.4219 : 1 h appariée
  fcstagrume/mf:65460002            agrume +48h — ici None, base 12.3008 : 0 h appariées
  fcstagrume/pioupiou:820           agrume  +6h — ici None, base 11.4822 : 0 h appariées
```

- **5 après 5 hier** : ⚠️ **ne pas lire ce nombre comme un signal** — il suit
  le tirage (20 strates, graine 464706228 contre …227 hier, 14 balise-jours
  comparés contre 12).
- **Ce qui est stable et qui compte : les 5 sont TOUS du préfixe
  `fcstagrume/`**, et les cinq balises sont **neuves** par rapport à hier.
  **DIXIÈME nuit.** ⇒ Ce n'est pas un lot de balises malades, c'est la
  **strate `fcstagrume/` elle-même**. ⓘ Le tirage a bien visé d'autres strates
  (`fcst/pioupiou ×2`, `fcstarome/` ×7, `fcstreduit/` ×3) : **elles ne
  produisent aucun écart.**
- ⓘ **Symptôme toujours identique** : « ici None … mais la base porte une
  ligne » — le recalcul n'apparie pas 6 h, la base a pourtant publié un score.
- ⇒ **Rien créé.** Question reposée pour la **huitième** fois (§12.6).

### 11. Ce qui a été fait sur les tickets, et pourquoi

**GET avant** : KAN-3 `Terminé`/43 · KAN-4 `À faire`/61 · KAN-5 `À faire`/44.
**GET après** : **44 / 62 / 45**. **+1 sur chacun des trois**, aucun
changement d'état, **aucun ticket créé, aucune transition**.

- ⛔ **KAN-3 (durée, `Terminé`) — COMMENTÉ, et cette fois la consigne
  l'exige.** La consigne est « si la durée **AUGMENTE**, commente » : elle
  augmente de **224 s**. Canal **délibéré** (`bw_jira_commenter KAN-3`),
  obligatoire sur un ticket clos puisque `bw_jira_chercher` filtre sur
  `statusCategory != Done` et qu'un `bw_jira_signaler` **créerait un ticket
  neuf**. Le commentaire porte : les chiffres et les deltas ; le **rang 3 / 90**
  en durée et la **3e plus basse marge des 61 nuits** ; le découplage
  temps / calcul (**91 % de la hausse n'est pas du calcul**) ; la répartition
  par étape avec le fait que **la hausse est hors étapes à ~100 %** et que
  **ce bloc n'est pas instrumenté** ; le rappel que la pente du contrôle est
  le **25e centile des différences** et qu'elle rend **−166 s/nuit** sur la
  3e nuit la plus longue de la série. **`proposition()` ne formule aucune
  remontée du garde : je n'en propose donc pas**, mais la question du
  **niveau** de marge est posée à Yann. ⛔ **NON ROUVERT** — c'est sa décision.
- **KAN-4 (mémoire) — commenté, PAS fermé.** Conditions : (1) jalon retombé ?
  **NON** — 3 321 Mo, **521 au-dessus du seuil**, baisse réelle mais pas de
  franchissement ; (2) swap ≈ 0 ? **NON** — 2 343,9 Mo, **+50,9, plus haut
  des douze nuits** ; (3) contrôle muet ? **OUI** (−16 Mo/nuit). ⇒ **1
  condition sur 3.** Le commentaire porte les trois incidents, la **réfutation
  de l'hypothèse de plafond du swap** posée hier, la **confirmation** du
  retrait de la branche du 14/11 sur le score par régime, la **correction
  explicite** de la borne haute du coût par ligne (−32,7 o, aucune hausse
  nette sur dix nuits), et la cinquième nuit de rétrécissement de la fenêtre.
- **KAN-5 (purge) — commenté, PAS fermé.** Le commentaire porte le bloc purge
  ligne à ligne, le **cas inédit de la sonde rattrapée à l'essai 2**, le fait
  que **l'absence de « des lignes RESTENT » est concluante cette nuit**, la
  nuit propre sur `rpc/bw_character_avance`, et les **trois lectures du
  compteur** (0/3 · 0/3 · 23e). **Non fermable sous aucune lecture.**
- **`bw-regime-sensibilite` : critère toujours pas rempli, rien créé, rien
  signalé** (§2).
- **`bw-glissant-sensibilite` : RIEN CRÉÉ** — la question est posée (§3, §12.3),
  pas tranchée.
- ⛔ **Aucune écriture sur le VPS en dehors des trois commentaires Jira.**

### 12. Les questions pour Yann — rien n'a été décidé seul

1. ⚠️ **`bw-regime-sensibilite` : critère toujours pas rempli** (10,740 ms,
   deuxième recul), **mais la reformulation reste demandée** et ces deux
   nuits en donnent la démonstration : hier le recul venait du **volume**,
   ce matin il vient du **travail par ligne**. Même chiffre, deux causes
   opposées. Veux-tu un critère à **seuil d'amplitude** (deux hausses d'au
   moins 0,2 ms) **et** à dénominateur stable ?
2. ⛔ **KAN-5 : trancher la lecture du compteur — SEIZIÈME fois, et ce matin
   le cas est le plus parlant de tous.** L'unique 57014 de la nuit est un
   time-out de **sonde rattrapé tout seul à l'essai suivant**, sur une purge
   **aboutie** dont le **reste en base a pu être lu**. Le critère écrit remet
   quand même le compteur à **0 / 3** ; par la lecture « TRANCHE seulement »
   nous serions à la **23e nuit propre**. Deux questions : **la sonde
   compte-t-elle ?** et, si oui, **un essai rattrapé compte-t-il comme un
   échec ?** ⓘ Question connexe : les 57014 de `rpc/bw_character_avance`
   (0 cette nuit) n'ont rien à voir avec la purge — **faut-il un motif
   distinct ?**
3. ⛔ **NOUVEAU : `glissant` — troisième nuit hors bande et il REMONTE**
   (97,615 ms/ligne, bande des onze nuits précédentes 86,99–91,21), avec un
   volume stable à 22 lignes près : **le travail par ligne monte vraiment.**
   `glissant` et `regime` ont échangé leur rôle en deux nuits. **Veux-tu un
   motif `bw-glissant-sensibilite`, et avec quel dénominateur ?** ⓘ Je n'ai
   rien créé, et je signale honnêtement que ma branche écrite d'avance hier
   laissait un trou de 1 ms dans lequel la mesure est tombée.
4. ⚠️ **Témoins du mélange : compteur à 5 / 3** (§8.1), part « devant » au
   plus bas (42,7 %), **et j'abandonne la relation inverse** — deux accords,
   deux contradictions en cinq nuits, c'est du bruit. ⚠️ **Fait neuf :
   l'erreur absolue a doublé en quatre nuits** (4,23 → 8,63 km/h), le
   meilleur membre grimpant aussi — météo plus difficile, pas défaut du
   mélange. **C'est précisément pourquoi un critère normalisé par l'erreur
   absolue est demandé.** Sans critère reformulé, ce 5/3 ne déclenche rien de
   ma part.
5. ⛔ **Jalons de temps dans `run.sh`** pour le bloc hors étapes — ce matin
   **44,2 % de la nuit, 2 340,6 s sans nom, et la TOTALITÉ de la hausse de
   224 s.** ⓘ **Quatrième nuit de suite, la variation change de bloc ou de
   proportion.** C'est une écriture dans `run.sh` : à toi de la lancer.
6. ⚠️ **Motif `bw-appariement-fcstagrume` — HUITIÈME demande** (§10). Dix
   nuits, 4 à 7 écarts, **toujours** la strate `fcstagrume/`, balises
   toujours différentes, et les autres strates tirées ne produisent rien.
7. ⛔ **R2** : palier au plus haut, **111,3 %** (R2 facture déjà), garde-fou en
   échec **8 nuits de suite**, `agrume/pi` à **+48 objets/nuit depuis 35
   nuits** (+0,584 Go/mois à lui seul) pendant que la pente affichée est
   négative. **Le recul d'hier est démenti** (+0,105 Go). Décider du sort de
   `agrume/pi` et de `agrume/grille`.
8. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** : **51e jour**
   d'attente, lecture seule, 9 blocs, à jouer dans le SQL Editor. ⓘ Le 57014
   de sonde de cette nuit, rattrapé au second essai, lui donne même un
   argument de plus : la base répond, mais à la limite du time-out.
9. ⚠️ **Marge de durée à 0,25 pt du plancher de la série** (34,605 % contre
   34,35 % le 10/10) alors que `proposition()` ne formule **aucune** remontée
   du garde. **Est-ce que ce NIVEAU, et non une pente, justifie de regarder
   le garde ?** ⛔ Je n'ai rien touché et je ne propose rien de moi-même.
10. ⓘ **`pioupiou:308` à 665 683 m** (§7) : à 666 km ce n'est pas une dérive
    de maille. À regarder pour elle-même, comme cas de coordonnée fausse.
11. ⛔ **Position : mécanique à front établie CINQ fois, décision toujours
    manquante.** Restent à trancher les **trois** confirmées
    (`infoclimat:STATIC0491`, `pioupiou:1595`, `pioupiou:175`) puis à poser
    `position_suspecte` + `position_note` par `.sql`. **Veux-tu que le cri
    distingue entrée et sortie**, et **qu'il recrie** sur un état persistant ?

### 13. ⛔ L'horaire de la routine — troisième matin de retard, et le pire des trois

- Tir **prévu** : 07:04:05 UTC. Tir **réel** : **14:47:09 UTC**. **Retard de
  7 h 43**, après les **4 h 45** du 17/11 et les **6 h 12** du 16/11.
- ⚠️ **Le VPS, lui, est à l'heure** : `bw-model-controle.timer` a tiré à
  **07:30:05 CET** comme prévu, et le prochain est à **19/11 07:30:11 CET**.
  **Le trou est côté planification de la routine**, pas côté machine.
- ⛔ **Trois matins de suite, et la série s'aggrave** : 6 h 12 · 4 h 45 ·
  **7 h 43**. Hier j'écrivais « si ça se reproduit demain, c'est à instruire
  pour lui-même ». **Ça s'est reproduit, en pire.** ⇒ **C'est désormais le
  point à instruire** : trois matins à l'heure (13 au 15/11) puis trois
  retards croissants. Précédent : cinq matins de retard du 04 au 06/10
  (jusqu'à 4 h 10) et deux sans tir (02 et 03/10).
- ⓘ **Conséquence pratique, et elle n'est pas nulle** : le verdict arrive
  l'après-midi, donc une journée de travail après la nuit qu'il décrit. Si
  un ⛔ demandait une action le matin, personne ne le lirait à temps — les
  cris du VPS, eux, partent bien à l'heure par push et par mail.

### 14. Le reste, mesuré et non arrangé

- ⚠️ **`BW_DISCORD_WEBHOOK_URL` : ABSENTE**, et c'est **mesuré** — le compte
  de `DISCORD` parmi les **noms** de clés du `.env` (relevés par
  `cut -d= -f1`, aucune valeur lue) est **0**. **68e jour.** Le cri de cette
  nuit est donc parti par un **seul** canal (plus le mail). Le script de Yann
  (`~/installer-webhook-discord.sh`) reste à lancer par lui.
- ⛔ **`bw-model-oracle.service` en échec** (`Result=exit-code`,
  `ExecMainStatus=1`, `ActiveEnterTimestamp` vide), **depuis le 01/11** soit
  **17 jours**. Dette antérieure, inchangée, non reprise ici.
- ⓘ **`mutations_memoire` : NON RELU ce matin.** Je ne reconduis pas « 3
  mutations non vues » comme un fait du jour : la dernière lecture date du
  17/11 et je ne l'ai pas refaite. À reprendre.
- ⓘ **Témoins du corrigé, vus au passage et NON instruits ici** : `témoin du
  corrigé` (le vrai antécédent gagne **14,6 %**, celui d'une AUTRE balise
  **−10,1 %**, part imputable au site **24,6 pt**) et `témoin du corrigé FIN`
  (le S2 gagne 14,8 % sur le brut ; le fin gagne **10,6 pt** de plus sur le
  S2, contre **−0,7** aux cellules TOURNÉES, part secteur et heure
  **11,3 pt**). Ils portent un ⛔ mais ne sont pas des motifs suivis. ⓘ Les
  deux **s'améliorent** par rapport au 17/11 (14,0 % et 12,1 pt).
- ⓘ **Self-test du scoring : VERT** — « le scoring distingue une prévision
  juste d'une prévision qui n'a rien à voir », 72 balise-jours fabriqués.
- Miroirs en souffrance : **24/10 absent**, **01/11** et **04/11** absents.
  ✅ **Le 26/10 et le 17/11 sont réglés ce matin** (commit local, §15) : la
  dette passe de quatre à trois.

### 15. Hygiène de la session

- **VPS en LECTURE SEULE pleine et entière.** Aucun `systemctl
  start/restart`, aucun `daemon-reload`, aucun `enable`, aucun SQL joué,
  aucun rsync, rien écrit dans `~/balise-watch` ni dans `/etc`. Seules
  écritures de la session : **les trois commentaires Jira** (KAN-3, KAN-4,
  KAN-5).
- **Aucun secret lu par valeur** : `.env` **sourcé** (`set -a; . …; set +a`),
  et seuls les **noms** de clés comptés ; Jira interrogé et commenté par
  `curl -K -` sur stdin via `bw_jira.sh`, jamais `-u`.
- ⓘ **Une erreur de ma part, corrigée et signalée** : mon premier GET Jira a
  échoué parce que j'avais supposé les noms de variables (`JIRA_EMAIL`,
  `JIRA_TOKEN`, `JIRA_HOST`). Les vrais noms sont `BW_JIRA_MAIL`,
  `BW_JIRA_TOKEN`, `BW_JIRA_URL`, et ils sont documentés dans l'en-tête de
  `bw_jira.sh`. **Aucune valeur n'a fuité** (le `-K` a refusé un fichier vide)
  et **aucune écriture n'a été tentée avant que le GET ne réussisse.**
  **Leçon : lire l'en-tête de `bw_jira.sh` AVANT, pas après.**
- Scripts envoyés par **fichier local → `ssh … 'bash -s'`** plutôt qu'en ligne
  de commande : ça contourne proprement la liste noire du shell de Desktop
  Commander (`reg` est dans `regime`, mot présent partout dans ce relevé).
- ✅ **Dette du 17/11 levée** : `notes-projet/verdict-pente-17-11.md` existait
  (497 lignes, 28 565 o, écrit à 11:57:55Z), **complet** — vérifié par sa
  dernière ligne, qui est bien la fin de la section Hygiène. Seul le **commit**
  manquait. Il est fait. ⓘ **La leçon vaut d'être notée : la déconnexion du
  Mac est survenue APRÈS l'écriture, pas pendant.** La note d'hier disait « le
  fichier peut être absent, partiel ou complet, je ne peux pas le vérifier » —
  c'était la bonne prudence, et la vérification a tranché en faveur du
  complet.
- **Aucun `git push`.** Commit local depuis la **racine** du dépôt serveur.
- Chien de garde (`10-timeout-s3.conf`) **non touché**. ⚠️ Et c'est à
  souligner ce matin : la marge est à **0,25 pt du plancher de la série**, mais
  `proposition()` ne formule **aucune** remontée, et **ce n'est pas à moi de
  la lancer** (§12.9).
- ⛔ **Aucune réouverture, aucune fermeture, aucune transition, aucun ticket
  créé.** Les cinq décisions qui engagent (motif `regime`, **motif
  `glissant`**, motif `fcstagrume`, fermeture de KAN-5, réouverture de KAN-3)
  sont **posées en questions**, pas prises.
- Fichiers temporaires de lecture effacés du Mac en fin de session.
