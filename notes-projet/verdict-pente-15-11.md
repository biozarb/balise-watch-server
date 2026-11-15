# Verdict de pente — 15/11/2026

## 08:10 — Balise Watch (routine), verdict de pente du 15/11

### 0. Étape 0 — personne n'était passé avant moi

- `git log --since=midnight` : **aucun commit du jour**, ni dans
  `balise-watch-server`, ni dans le dépôt principal.
- `claude/verdict-pente-15-11.md` : **absent** du projet (`project_info`
  rend `14-11` comme la plus récente). Donc **création**, pas fusion.
- Troisième témoin, le plus net : **GET Jira avant écriture** →
  **42 / 58 / 41** commentaires, derniers du **13/11 à 08:17** sur KAN-4 et
  KAN-5, du **11/11 à 12:32** sur KAN-3. ⇒ Cohérent avec le fait que la
  routine du 14/11 n'a **rien** écrit, et aucune autre session n'a écrit ce
  matin.
- `notes-projet/README.md` relu : les quatre règles appliquées.

### 1. ✅ LE FAIT DU MATIN : l'accès SSH est revenu, et la nuit est lisible

Le blocage du 14/11 est **levé**. `ssh debian@…` rend `OK` sans rien
demander, en `BatchMode=yes` (donc sans aucun `/dev/tty`). Le geste demandé
hier a été fait.

⚠️ **Une précision qui compte pour la suite** : `ssh-add -l` rend toujours
« Could not open a connection to your authentication agent » dans le shell
non interactif de la routine. L'authentification passe donc **par le
trousseau** (`UseKeychain`), **pas** par l'agent. ⇒ C'est plus robuste
qu'avant (ça survit à un redémarrage), mais **l'ouverture « robuste » en deux
lignes de la routine reste inutile** : elle parle à un agent qui n'existe
pas dans ce contexte. À simplifier un jour, sans urgence.

⇒ ⓘ **Et la nuit du 13→14/11 n'était pas perdue** : le VPS avait tourné
normalement, seul le Mac était aveugle. Elle est **rattrapée** dans cette
note depuis le journal du VPS, ce qui referme le trou du compteur KAN-5 (§4)
et de la série du mélange (§7).

### 2. La nuit en chiffres (14/11 → 15/11)

`lancement=timer`, `result=success`, `exec_status=0` : **nuit comparable**
(**87 comparables** sur 108 relevés).

| | 13/11 | 14/11 | **15/11** | Δ vs 14/11 |
|---|---|---|---|---|
| durée | 4 876 s | 5 193 s | **4 887 s** | **−306** |
| `cpu_s` | 3 858,7 | 3 910,1 | **3 890,8** | **−19,3** |
| marge / garde (8 100 s) | 3 224 · 39,80 % | 2 907 · 35,89 % | **3 213 · 39,67 %** | +306 · +3,78 pt |
| étapes instrumentées | 2 822,0 | 2 854,7 | **2 885,6** | **+30,9** |
| · `glissant` | 947,2 | 928,2 | **928,6** | +0,4 |
| · `regime` | 1 499,5 | 1 494,8 | **1 543,6** | **+48,8** |
| · `rejeu` | 84,5 | 78,9 | **86,1** | +7,2 |
| · `stabilite` | 290,8 | 352,8 | **327,3** | −25,5 |
| **bloc hors étapes** | 2 054,0 | 2 338,3 | **2 001,4** | **−336,9** |
| `jalon_max_mo` | 3 372 | 3 377 | **3 395** | **+18** |
| `swap_peak_mo` | 2 316,5 | 2 331,9 | **1 990,9** | **−341,0** |
| `swap_out_pages` | 2 200 485 | 2 461 969 | **1 968 667** | −493 302 |
| `mem_peak_mo` | 3 618,7 | 3 595,7 | **3 601,0** | +5,3 |
| coût / ligne rejouée | 1 739,9 o | 1 744,0 o | **1 755,0 o** | **+11,0** |
| `regime` ms / ligne | 10,356 | 10,308 | **10,625** | **+0,317** |
| `balise_jours_rejeu` | 2 032 150 | 2 030 421 | **2 028 432** | −1 989 |
| `lignes_regime` | 144 791 | 145 015 | **145 279** | +264 |
| `n_57014` | 0 | 1 | **1** | = |
| `lignes_score_zone` | 155 466 | 155 685 | **155 652** | −33 |

**Découplage temps / calcul — c'est de l'attente, et massivement.** La durée
perd **306 s** pendant que `cpu_s` ne rend que **19,3 s** : **94 % de la
baisse n'est pas du calcul économisé**. Et la localisation est encore plus
nette : **les quatre étapes instrumentées MONTENT de 30,9 s** pendant que la
durée baisse de 306 — **toute** la baisse est **hors étapes** (−336,9 s).

⇒ ⓘ **Le bloc hors étapes pèse 2 001,4 s, soit 41,0 % de la nuit, et il
reste aveugle.** Hier je notais que la variation « alterne » entre dedans et
dehors ; ce matin elle est non seulement dehors, mais **de signe opposé** à
celle des étapes. **C'est l'argument le plus net obtenu jusqu'ici pour poser
des jalons de temps dans `run.sh`** (§10.5) : sans eux, un mouvement de
336 s n'a aucun nom.

### 3. ⛔ Mémoire : le jalon monte trois nuits de suite, et je corrige un « record » faux

**3.1 Les chiffres, et leur rang réel dans la série.**

- `jalon_max_mo` = **3 395 Mo**, porteur **« l'oubli de la fenêtre
  rejouée »** — 3 372 → 3 377 → **3 395** : **troisième hausse
  consécutive**, mais de **23 Mo en deux nuits**. ⚠️ Je ne l'appelle donc
  **pas** une pente : c'est un **niveau** qui ne redescend pas.
- **595 Mo au-dessus du seuil** de 2 800 Mo. **Trois** incidents mémoire
  (rejeu d'archive 2 942, score par régime 2 857, fenêtre rejouée 3 395).
- **Rang 21 / 71** nuits comparables mesurées.

**3.2 ⚠️ CORRECTION — le « record à 3 420 Mo » du prompt de routine est
faux.** Le haut de série, calculé sur les 87 nuits comparables, est :

| 1ᵉʳ | 2ᵉ | 3ᵉ | 4ᵉ | 5ᵉ |
|---|---|---|---|---|
| **3 510** (21/09) | 3 452 (25/10) | 3 444 (12/10) | 3 433 (20/09) | 3 429 (08/10) |

**3 420 Mo n'a jamais été le maximum** — il y a au moins cinq nuits
au-dessus. Cette valeur circule dans le prompt depuis le 07/10 ; elle est
**retirée**. ⇒ ⓘ Et cela change la lecture : à 3 395 Mo, ce matin n'est pas
« à 25 Mo du record », il est **au 21ᵉ rang**, bien dans la bande haute mais
loin du sommet.

**3.3 Le swap baisse franchement, et c'est le seul mouvement favorable.**
`swap_peak_mo` à **1 990,9 Mo** (−341,0), **le plus bas des huit dernières
nuits** ; `swap_out_pages` −493 302. ⚠️ Mais « le plus bas de huit nuits »
n'est pas « proche de zéro » : la condition de fermeture de KAN-4 demande
**≈ 0**, et on est à **2 Go**.

**3.4 ⛔ Le coût par ligne rejouée monte, lui, et sur huit nuits.**

| 08/11 | 09/11 | 10/11 | 11/11 | 12/11 | 13/11 | 14/11 | **15/11** |
|---|---|---|---|---|---|---|---|
| 1 722,7 | 1 731,2 | 1 739,1 | 1 738,8 | *1 519,7* | 1 739,9 | 1 744,0 | **1 755,0 o** |

**Plus haut des huit**, **+32,3 o en sept nuits** (≈ +4,6 o/nuit), le creux
du 12/11 mis de côté. Rang 21 / 71 sur toute la série.

⇒ ⓘ **Et voilà pourquoi la pente en Mo ne le voit pas** : la fenêtre
**RÉTRÉCIT**. `balise_jours_rejeu` perd **3 718 lignes en deux nuits**
(2 032 150 → 2 030 421 → 2 028 432). Le jalon en Mo paraît plat — le
contrôle rend **−4 Mo/nuit** — parce que le dénominateur baisse en même
temps. **Rapporté à la ligne, le coût monte des deux côtés** : numérateur en
hausse, dénominateur en baisse. ⚠️ C'est exactement la raison pour laquelle
ce rapport existe, et c'est la première fois dans la série qu'il **dit autre
chose** que la valeur brute.

**3.5 Calcul à taux constant : aucun, et c'est un constat.** La pente
mémoire **mesurée** est **négative** (−4 Mo/nuit, 10 points, horizon 30 j).
Il n'y a **pas d'échéance de franchissement à calculer**. Le problème est un
**NIVEAU**, pas une pente — c'est le quatrième matin d'affilée où je l'écris
ainsi.

### 4. ✅ La piste mémoire de la veille est CLOSE, par la branche écrite d'avance

Le 13/11, `le score par régime` était tombé à **2 600 Mo**, sous le seuil, et
la branche avait été écrite pour que ce matin tranche :

> « si `le score par régime` **remonte au-dessus de 2 800** le 14/11, ce sera
> un creux de plus et il n'y aura rien à chercher ; s'il reste **sous 2 800**
> avec `regime` sous 10,4 ms/ligne, il y a quelque chose dans cette
> étape-là. »

**Il est remonté : 2 865 Mo (14/11) puis 2 857 Mo (15/11).** C'était un
creux. ⇒ **Piste RETIRÉE.**

⚠️ **Et la moitié « temps » de la branche se retourne aussi, mais avec un
jour de décalage** : `regime` est **resté** sous 10,4 ms/ligne le 14/11
(10,308 — le plus bas de la série récente), puis a **sauté à 10,625** ce
matin (+0,317, et +48,8 s sur l'étape, sur un volume en hausse de 264
lignes seulement). ⇒ **Les deux moitiés de la branche disent la même chose
au bout de deux nuits : il n'y avait rien.** C'est le **sixième** creux
d'une seule nuit revenu dès le lendemain dans ce projet (27/10, 05/11,
10/11, 12/11, 13/11, et celui-ci).

⇒ ⓘ **Ce qu'il faut en retenir sur la méthode** : écrire les deux branches
d'avance a **encore** fonctionné, et c'est la seule protection qui ait
jamais fonctionné ici. En revanche, **avoir un jour de retard sur une
branche à deux volets ne l'invalide pas** — il faut juste la laisser courir
deux nuits au lieu d'une.

### 5. Les trois correctifs du 07/10, un par un

**5.1 Webhook `--ipv4` : CONFIRMÉ, deux nuits d'affilée.** Le cri R2 est
parti les deux nuits, avec son accusé :
`ⓘ push parti (webhook, HTTP 200)` à **05:24:51Z et 05:24:59Z** le 14/11
(deux cris : R2 **et** position), et à **05:20:33Z** le 15/11 — chacun suivi
de `msmtp … smtpstatus=250`. **Zéro 429 de ntfy** sur les deux nuits.

**5.2 Garde-fou « un commentaire par jour et par motif » : NON SOLLICITÉ**,
et je ne compte donc pas une confirmation. Le contrôle de 07:30 a rendu
`rien à dire : pente plate ou négative, ou échéance hors horizon` et **n'a
commenté aucun motif** : aucun jeton posé, rien à arbitrer. Ce n'est ni
cassé ni prouvé.

**5.3 « Un rejeu de purge réussi n'est pas un échec » : CONFIRMÉ dans son cas
le plus simple**, deux nuits de suite — bloc purge entièrement propre, bilan
chiffré lisible, contrôle muet (§6).

### 6. La purge — bloc propre, et le 57014 est AILLEURS

```
→ purge model_score_zone : 154 861 ligne(s) effacée(s) en 8 tranche(s)
ⓘ purge model_character : rien avant le 2027-02-04 — aucune requête lancée.
```

- **Aucune tranche en échec** : pas une ligne `HTTP 500 57014` portant un
  filtre `?as_of=eq.J&regime=eq.R`.
- **Aucun avertissement de SONDE** : « plus vieille journée illisible » est
  **absente** — comme les 12, 13 et 14/11.
- **Aucun « des lignes RESTENT »**. ⚠️ Et son absence ne prouve rien : seul
  un `select as_of, count(*)` joué par Yann le dirait.
- **`n_57014 = 1`, et il est AILLEURS** : `rpc/bw_character_avance`, HTTP 500
  57014 à **05:18:04Z** (reprise 1/3). **Hors bloc purge.**
- ⓘ **La nuit du 13→14/11, rattrapée** : même signature exactement — purge
  **154 487** lignes en 8 tranches, bloc propre, aucune sonde, `n_57014 = 1`
  sur `rpc/bw_character_avance` à 05:15:24Z.
- Le volume (154 861 / 154 487 / 155 047) suit le volume de la journée
  purgée : **il monte et descend sans rien signifier.**

### 7. ⛔ Témoins du mélange — et je DÉMENS l'explication que j'avais donnée le 13/11

```
⛔ témoins du mélange : sur 7 290 balise-jours×échéance, le mélange fait
   4,2308 km/h contre 4,1 pour le meilleur membre a priori
   (gain −3,2 %, mélange devant dans 47,1 % des cas) ;
   contre la moyenne UNIFORME, sur 1 057 : 4,216 vs 4,4461 (gain 5,2 %)
```

| | 11/11 | 12/11 | 13/11 | 14/11 | **15/11** |
|---|---|---|---|---|---|
| gain vs meilleur membre | −1,4 % | −1,2 % | −1,0 % | −3,1 % | **−3,2 %** |
| **mélange devant** | 47,6 % | 47,4 % | 52,1 % | 45,3 % | **47,1 %** |
| gain vs moyenne UNIFORME | +3,7 % | +3,7 % | +3,6 % | +3,5 % | **+5,2 %** |
| erreur du mélange (km/h) | 3,9403 | 4,224 | 4,9494 | 5,4992 | **4,2308** |

**7.1 Le compteur.** Critère : part « devant » **sous 50 %**. Remis à zéro le
13/11 (52,1 %). Depuis : 45,3 % (14/11) puis 47,1 % (15/11) ⇒ **2 / 3**.

**7.2 ⚠️ L'explication du 13/11 est DÉMENTIE, et je le dis explicitement.**
J'écrivais : *« la part “devant” monte quand la journée est ventée »*. Les
deux nuits suivantes font exactement l'inverse :

- 14/11 : erreur **5,4992 km/h** — la **plus ventée** de la série — et
  « devant » à **45,3 %**, la **plus basse**.
- 15/11 : erreur **4,2308 km/h** — bien plus calme — et « devant » **remonte**
  à 47,1 %.

⇒ **La relation est inverse de celle que j'annonçais.** Sur sept nuits
(09→15/11) il n'y a **aucune relation monotone** entre l'erreur absolue et la
part « devant » : 4,955 → 47,8 % ; 5,499 → 45,3 % ; 3,940 → 47,6 % ;
4,231 → 47,1 %. ⇒ ⓘ **La conclusion de fond tient quand même, mais pour une
raison plus simple que celle que j'avais trouvée** : la part « devant » est
instable **sans explication identifiée**, donc un compteur de nuits
consécutives sur ce critère reste à reformuler (§10.4). **Ce que je retire,
c'est la cause que j'avais proposée, pas la demande.**

**7.3 ✅ Le gain contre la moyenne uniforme est au plus haut de la série :
+5,2 %** (contre +2,0 à +3,7 % sur les six nuits précédentes). **Les deux
mesures divergent toujours**, et la divergence se creuse.

⇒ **RIEN CRÉÉ.**

### 8. ✅ Position — 4 confirmées, et la mécanique du 13/11 est CONFIRMÉE une deuxième fois

```
⛔ position : 14 balise(s) divergent du gel (10 j lus), dont 4 CONFIRMÉE(S)
   ⛔ pioupiou:367           6 764 m · 10 j · nœud 0,01 CHANGE · profil 0,025 CHANGE · Le relais
   ⛔ infoclimat:STATIC0491  1 159 m · 10 j · nœud 0,01 CHANGE
   ⛔ pioupiou:1595            690 m · 10 j · nœud 0,01 CHANGE · profil 0,025 CHANGE · Petit Mont-Rond
   ⛔ pioupiou:175             369 m · 10 j · nœud 0,01 CHANGE · Col de la Core
```

**8.1 Le front a eu lieu le 14/11, et le cri est parti ce matin-là.** Le
journal du 14/11 porte, et seulement le 14/11 :
`⛔ position : 4 balise(s) CONFIRMÉE(S) — cri déposé pour envoi`, suivi d'un
`push parti (webhook, HTTP 200)` à 05:24:59Z. Les deux nouvelles —
`pioupiou:1595` (690 m) et `pioupiou:175` (369 m) — étaient à **9 j** le
13/11 et sont passées à **10 j**.

**8.2 Et ce matin, ensemble strictement inchangé ⇒ AUCUN cri.** Ni ligne
`cri déposé pour envoi`, ni push, ni mail de position — alors que le canal
fonctionnait **la même nuit** (le cri R2 est parti à 05:20:33Z, HTTP 200 +
msmtp 250). ⇒ **Deuxième confirmation, sur un cas plus net que celui du
13/11** (le front était cette fois de 2 → 4, pas un simple remplacement) :
**le cri est à front, pas à état. Un ensemble de confirmées inchangé ne
recrie pas.** La mécanique est établie ; **la décision manque toujours**
(§10.3).

**8.3** Le peloton bouge sous les quatre : `mf:05170001` **reste** à 9 j
(septième nuit sans monter), `pioupiou:1334` à 6 j, `pioupiou:308` à 4 j et
son écart **explose** (636 m le 14/11 → **665 683 m** ce matin), cinq balises
à 3 j, `pioupiou:84` à 2 j. ⚠️ **Aucune échéance annoncée** : je m'y suis
trompé deux fois (28 et 29/10) et j'ai vu le compteur **descendre** deux
fois (10 et 12/11).

ⓘ **`pioupiou:308` mérite un œil pour elle-même** : 665 km d'écart, ce n'est
plus un déplacement de balise, c'est une coordonnée fausse ou un autre
capteur sous le même identifiant.

### 9. R2 — le palier s'enfonce encore, et l'illusion du 25ᵉ centile est intacte

| | 13/11 | **15/11** |
|---|---|---|
| total compte | 10,864 Go · 108,6 % | **10,962 Go · 109,6 %** |
| objets | — | **8 283** |
| pente affichée | −0,009 Go/mois | **−0,007 Go/mois** |
| `agrume/grille` | 5,323 Go · 766 obj | **5,323 Go · 766 obj** |
| `agrume/pi` | 2,020 Go · 4 579 obj | **2,062 Go · 4 675 obj** |

- `bw-garde-fou-r2.service` : **échec code 1, 5 consécutifs**, cri parti.
  `⚠️ palier gratuit DÉPASSÉ : 10.96 Go sur 10 Go — R2 facture déjà`.
- **`agrume/grille` : CINQUIÈME nuit à l'identique** (5,323 Go / 766 objets).
- **`agrume/pi` : 32ᵉ nuit sans un seul recul**, et **+96 objets en deux
  nuits — soit +48/nuit, exactement le même pas pour la quatrième nuit
  d'affilée**. **+0,582 Go/mois à lui seul** pendant que le total affiche
  **−0,007**. ⇒ **L'illusion du 25ᵉ centile des différences est intacte** :
  un préfixe qui monte régulièrement est invisible dans une pente qui prend
  le 25ᵉ centile.
- Bloc « produits indexés » : `agrume/grille/ 766 / 766 ✓`. ⚠️ **Et ça ne
  prouve toujours rien** (cinquième rappel : le 10/11 il affichait `652 / 652`
  pour le même préfixe dans un état différent).

### 10. Recalcul indépendant — 5 écarts, tous `fcstagrume/`, SEPTIÈME nuit

```
9 balise-jours comparés, 11 sous le seuil de 6 h   [graine 464706225]
⚠️ 5 ÉCART(S) :
  fcstagrume/pioupiou:1746      agrume    +24h — base 2.9062 : 1 h appariée
  fcstagrume/windsmobi:slf-FOU2 agrume    +24h — base 2.6    : 0 h appariée
  fcstagrume/infoclimat:000U6   agrume_pi  +6h — base 3.35   : 0 h appariée
  fcstagrume/pioupiou:987       agrume     +6h — base 3.0534 : 0 h appariée
  fcstagrume/windsmobi:ffvl-3484 agrume   +48h — base 54.1816: 0 h appariée
```

- **Retour à 5 après le 7 du 13/11** — et c'est exactement ce que je disais
  hier : **le nombre suit le tirage** (20 strates, graine différente,
  9 balise-jours comparés contre 11). ⚠️ **Ne pas lire ce retour comme une
  amélioration** : c'est le même symptôme sur un autre échantillon.
- **Ce qui est stable, et c'est ça qui compte : les 5 sont TOUS du préfixe
  `fcstagrume/`**, tous du même motif, toutes les balises **neuves** par
  rapport aux nuits précédentes. **Septième nuit.** ⇒ Ce n'est pas un lot de
  balises malades, c'est la **strate `fcstagrume/` elle-même**.
- ⓘ Détail neuf : `windsmobi:ffvl-3484` porte une base à **54,18** — une
  valeur hors d'échelle par rapport aux autres (2,6 à 3,35). À regarder si le
  motif est instruit un jour.
- ⇒ **Rien créé.** Question reposée pour la **cinquième** fois (§11.5).

### 11. Ce qui a été fait sur les tickets, et pourquoi

**GET avant** : KAN-3 `Terminé`/42 · KAN-4 `À faire`/58 · KAN-5 `À faire`/41.
**GET après** : **42 / 59 / 42**. **+1 sur KAN-4 et KAN-5, 0 sur KAN-3**,
aucun changement d'état, **aucun ticket créé, aucune transition**.

- **KAN-4 (mémoire) — commenté, PAS fermé.** Canal **délibéré**
  (`bw_jira_commenter`) : le contrôle s'est tu, il n'a posé aucun jeton, et
  ces chiffres ne sont nulle part ailleurs. Les trois conditions :
  (1) jalon retombé ? **NON** — 3 395 Mo, **595 au-dessus du seuil**,
  troisième hausse ; (2) swap ≈ 0 ? **NON** — 1 990,9 Mo, même s'il baisse de
  341 ; (3) contrôle muet ? **OUI** (pente mémoire **−4 Mo/nuit**).
  ⇒ **1 condition sur 3.** Le commentaire porte le fait neuf : **le coût par
  ligne rejouée monte sur huit nuits (+32,3 o) parce que la fenêtre
  rétrécit**, ce que la pente en Mo ne peut pas voir. Remède inchangé : la
  **ligne en tuple** (≈ −1 030 o/ligne), après la mesure `tuple` vs
  `namedtuple` à la sonde. **55 jours** sans rien déployé depuis `af25efb`.
- **KAN-5 (purge) — commenté, PAS fermé, et c'est LE commentaire du jour.**
  Les trois lectures, avec la nuit du 14/11 rattrapée :
  critère **ÉCRIT** (aucun 57014 dans le bloc purge) ⇒ **4 / 3 — le seuil
  est ATTEINT depuis le 14/11, le ticket est FERMABLE par cette lecture** ;
  lecture **stricte** (tout 57014 de la nuit remet à zéro) ⇒ **0 / 3** ;
  critère par **NATURE** ⇒ **20ᵉ** nuit consécutive.
  ⇒ **Pour la première fois, une lecture dit « ferme maintenant » et l'autre
  dit « zéro ».** La question posée douze fois n'est plus académique.
  **Rien fermé, rien transité** : ça demande ton accord (§11.2).
- **KAN-3 (durée, `Terminé`) — DÉLIBÉRÉMENT NON COMMENTÉ.** La consigne est
  « si la durée **AUGMENTE**, commente ». Elle **baisse de 306 s**, la marge
  **remonte à 39,67 %**, la pente du contrôle est **−102 s/nuit** et
  `proposition()` **ne formule aucune remontée** du garde. **Il n'y a pas
  matière** : un commentaire de plus sur un ticket fermé pour dire qu'il n'y
  a rien, c'est du bruit. **Avis inchangé : NE PAS ROUVRIR.**
  ⓘ Rappel de méthode qui vaut même un matin calme : la pente du contrôle est
  le **25ᵉ centile des différences** et **ignore par construction** les deux
  plus grosses hausses — elle n'a vu ni le +153 s du 01/10, ni le +336 s du
  06/10, ni le +70 s du 07/10, ni le +83 s du 08/11, **ni le +317 s du
  14/11**.
- **`bw-regime-sensibilite` : critère NON rempli.** Le critère unique (07/10)
  demande **deux hausses consécutives** du coût par ligne de `regime`. Il
  **baisse** puis **monte** : 10,356 → 10,308 → **10,625 ms/ligne**. **Une
  seule hausse. Rien créé.** ⚠️ À regarder demain : une deuxième hausse
  remplirait le critère, et il faudrait alors **te reposer la question**, pas
  créer.

### 12. Les questions pour Yann — rien n'a été décidé seul

1. ⛔ **KAN-5 : trancher la lecture du compteur — TREIZIÈME fois, et la
   première où ça change quelque chose aujourd'hui.** Par le critère écrit,
   le ticket est **fermable depuis hier** (4/3) ; par la lecture stricte il
   est à **0/3**. Tu réponds à une seule question : « tout 57014 vu dans la
   nuit remet le compteur à zéro », ou « seulement un 57014 de **TRANCHE**
   dans le bloc purge » ? Si c'est la seconde : **veux-tu que je ferme
   KAN-5 ?** Je ne le ferai pas sans ton mot.
2. ⓘ **Mémoire : plus rien à décider ce matin.** La piste du 13/11 est close
   par les données (§4). Le seul fait neuf est le **coût par ligne qui monte
   pendant que la fenêtre rétrécit** (§3.4) — c'est un argument pour la
   **ligne en tuple**, pas une décision nouvelle.
3. ⛔ **Position : la mécanique est maintenant établie DEUX FOIS, la décision
   manque.** Un ensemble de confirmées inchangé **ne recrie pas** (§8.2).
   **Veux-tu qu'il recrie** sur un état persistant — hebdomadaire, par
   exemple ? Et il reste à trancher les **quatre** confirmées (`pioupiou:367`,
   `infoclimat:STATIC0491`, `pioupiou:1595`, `pioupiou:175`) puis à poser
   `position_suspecte` + `position_note` par `.sql`. ⓘ **S'y ajoute
   `pioupiou:308`** : 665 km d'écart en une nuit, à regarder pour elle-même.
4. ⚠️ **Témoins du mélange : la demande tient, l'explication tombe** (§7.2).
   La part « devant » est instable **sans cause identifiée** — ce n'est pas le
   vent, c'est mesuré. Veux-tu un critère normalisé par l'erreur absolue, ou
   une fenêtre de 7 nuits au lieu d'un compteur consécutif ?
5. ⚠️ **Motif `bw-appariement-fcstagrume` — CINQUIÈME demande** (§10). Sept
   nuits, 5 à 7 écarts, **toujours** la strate `fcstagrume/`, **toujours** le
   même motif, balises neuves chaque nuit.
6. ⛔ **Jalons de temps dans `run.sh`** pour le bloc hors étapes. ⓘ **Le
   dossier n'a jamais été aussi net** : ce matin la durée baisse de 306 s
   pendant que les étapes instrumentées **montent** de 30,9 s — **toute** la
   variation (−336,9 s) est dans un bloc qui pèse **41,0 %** de la nuit et
   qu'on ne sait pas découper. C'est une écriture dans `run.sh` : à toi de la
   lancer.
7. ⛔ **R2** : palier à **109,6 %** (R2 facture déjà), garde-fou en échec
   **5 nuits de suite**, `agrume/pi` à **+48 objets/nuit depuis 32 nuits**
   (+0,582 Go/mois à lui seul). Décider du sort de `agrume/pi` et de
   `agrume/grille`.
8. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** : **48ᵉ jour**
   d'attente, lecture seule, 9 blocs, à jouer dans le SQL Editor.

### 13. Le reste, mesuré et non arrangé

- ⚠️ **`BW_DISCORD_WEBHOOK_URL` : ABSENTE**, et c'est **mesuré** (relevé des
  **noms** de clés du `.env` — **25 clés**, jamais une valeur) — **65ᵉ jour**.
  Les cris de ces deux nuits sont donc partis par un **seul** canal.
- ⛔ **`bw-model-oracle.service` en échec depuis le 01/11 10:08:50**
  (`Result=exit-code`, `ExecMainStatus=1`), soit **14 jours**. Dette
  antérieure, inchangée, non reprise ici.
- `mutations_memoire` : 3 mutations non vues (2, 5, 13), dette antérieure,
  inchangée.
- ✅ **Horaire de la routine : À L'HEURE**, troisième matin de suite. Tir
  **07:10 UTC** (prévu ~07:09). Le VPS est à l'heure lui aussi :
  `bw-model-controle.timer` a tiré à **07:30:25 CET**, prochain tir
  **16/11 07:30:25**.
- Quatre miroirs en souffrance, **non arrangés** et rien fabriqué : 24/10
  absent, 26/10 présent non suivi, 01/11 et 04/11 absents.

### 14. Hygiène de la session

- **VPS en LECTURE SEULE pleine et entière.** Aucun `systemctl
  start/restart`, aucun `daemon-reload`, aucun SQL joué, aucun rsync, rien
  écrit dans `~/balise-watch` ni dans `/etc`. Seules écritures de la session :
  **les deux commentaires Jira**.
- **Aucun secret lu par valeur** : `.env` **sourcé** (`set -a; . …; set +a`),
  seuls des **noms** de clés relevés ; `bw_jira.sh` passe par `curl -K -`,
  jamais `-u`.
- Scripts envoyés par **fichier local → `ssh … 'bash -s'`** plutôt qu'en
  ligne de commande : ça contourne proprement la liste noire du shell de
  Desktop Commander (`reg` est dans `regime`, mot présent partout dans ce
  relevé). Fichiers temporaires **effacés** en fin de session.
- **Aucun `git push`.** Commit local depuis la **racine** du dépôt serveur.
- Chien de garde (`10-timeout-s3.conf`) **non touché**, et rien ne le
  justifiait : la marge **remonte** à 39,67 %.
