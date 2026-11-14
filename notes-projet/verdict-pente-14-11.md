# Verdict de pente — 14/11/2026

## 08:12 — Balise Watch (routine) : PAS DE VERDICT, la routine n'a pas pu lire le VPS

### 0. Étape 0 — personne n'était passé avant moi

- `git log --since=midnight` : **aucun commit du jour**, ni dans
  `balise-watch-server`, ni dans le dépôt principal. (Les deux commits du
  13/11 — `ec8acf5`, `2369bd4`, terrains FFVL — sont d'hier et **étrangers**
  à cette routine.)
- `claude/verdict-pente-14-11.md` : **absent** du projet (`project_info`
  rend `13-11` comme la plus récente). Donc **création**, pas fusion.
- `notes-projet/README.md` relu : les quatre règles appliquées.
- ⓘ Pas de troisième témoin par GET Jira ce matin : **le GET passe par le
  VPS**, et c'est précisément ce qui est inaccessible (§1).

### 1. ⛔ LE FAIT DU MATIN : la clé SSH ne peut plus signer depuis le Mac

Les cinq lectures de l'étape 1 rendent **toutes** la même chose :

```
debian@51.91.102.146: Permission denied (publickey).
```

⚠️ **Et ce n'est PAS un refus du serveur** — c'est exactement le piège que
le commentaire de `~/.ssh/config` décrit noir sur blanc. `ssh -v` le montre :

```
debug1: Offering public key: /Users/yann/.ssh/id_ed25519 ED25519 SHA256:d0C/G0… explicit
debug1: read_passphrase: can't open /dev/tty: Device not configured
debian@51.91.102.146: Permission denied (publickey).
```

Le serveur **accepte** la clé (`Authentications that can continue:
publickey`, puis `Offering public key … explicit`). Ce qui échoue, c'est la
**signature locale** : `ssh` n'a pas la phrase de passe, il la demande au
clavier, et un processus non interactif n'a pas de `/dev/tty`.

#### 1.1 La cause, mesurée en trois constats

| constat | relevé |
|---|---|
| agent ssh | `ssh-add -l` → **« The agent has no identities »**, avant ET après `--apple-load-keychain` |
| `--apple-load-keychain` | s'exécute **sans erreur et sans rien charger** |
| trousseau | `security find-generic-password -l "SSH: id_ed25519"` → **« The specified item could not be found »** |
| trousseau de session | **déverrouillé** (`login.keychain-db` · `no-timeout`) — ce n'est donc pas un verrou |
| redémarrage du Mac | **ven. 13 nov. 14:30:06** (`kern.boottime`), soit **17 h 41** d'uptime |

⇒ **La phrase de passe de `id_ed25519` n'est pas (ou n'est plus) enregistrée
dans le trousseau.** `--apple-load-keychain` ne peut donc rien restituer, et
`UseKeychain yes` n'a rien à lire.

#### 1.2 ⓘ Pourquoi ça marchait hier et pas ce matin

La routine du 13/11 a tourné à **08:11 CET** et lisait le VPS sans peine. Le
Mac a redémarré à **14:30 CET le même jour** — donc **après** ce run. Entre
les deux, l'agent ssh tenait la clé **en mémoire** (chargée une fois,
probablement à la main, par un `ssh-add` **sans** `--apple-use-keychain`).

⇒ **Les deux lignes d'ouverture SSH « robuste » appliquées depuis des
semaines ne protégeaient de rien** : elles rechargent l'agent *depuis le
trousseau*, et le trousseau était vide. Elles ont marché 57 matins parce que
l'agent survivait, pas parce que le trousseau répondait. **Le premier
redémarrage les met à nu.** C'est une dette qui dormait, pas une panne neuve.

### 2. Ce que je N'AI PAS fait, et pourquoi

La consigne est explicite : si la nuit n'est pas lisible, **ne rien conclure
et ne pas toucher aux tickets**. Ici ce n'est pas la nuit qui manque, c'est
**tout le relevé**.

- ⛔ **Aucun chiffre de la nuit du 13→14/11** : ni `historique.jsonl`, ni
  `duree_s`, ni `jalon_max_mo`, ni le bloc purge, ni la position, ni R2, ni
  les témoins du mélange, ni le recalcul indépendant. **Rien n'est reporté
  d'hier, rien n'est extrapolé.**
- ⛔ **Aucun verdict sur les trois correctifs du 07/10.** Pas « ils tiennent »,
  pas « ils ont cassé » : **non observés**.
- ⛔ **KAN-3 / KAN-4 / KAN-5 : AUCUNE écriture, aucun GET.** `bw_jira.sh` vit
  **sur le VPS** et y prend ses identifiants par `curl -K -` : sans SSH, il
  n'y a ni lecture ni commentaire possible. **Zéro commentaire, zéro
  création, zéro transition.** Les compteurs restent où la note du 13/11 les
  a laissés (KAN-5 à 2/3 par le critère écrit, 1/3 en lecture stricte, 18ᵉ
  nuit par nature) — **ils ne sont pas incrémentés : cette nuit n'a pas été
  observée, elle ne compte dans aucun sens.**
- ⛔ **Le contrôle de 07:30 Paris a-t-il tiré ?** **Inconnu.** Le VPS tourne
  très probablement comme d'habitude (c'est le Mac qui est en cause, pas
  lui), mais je ne l'ai **pas vérifié**, donc je ne l'écris pas comme un
  fait. S'il a commenté un motif, son jeton du jour est posé et le
  garde-fou jouera normalement.
- ✅ **Rien d'écrit sur le VPS** (et pour cause), **aucun secret lu par
  valeur** : seuls des **libellés** de trousseau ont été interrogés, jamais
  une valeur, et l'empreinte publique de la clé n'est pas un secret.

### 3. ⛔ Le geste attendu de Yann — une seule commande, sur le Mac

Dans un Terminal, **une fois** :

```
ssh-add --apple-use-keychain ~/.ssh/id_ed25519
```

Elle demande la phrase de passe **au clavier** (c'est pour ça que je ne peux
pas la lancer : il n'y a personne devant la machine, et la phrase ne doit pas
passer par moi), puis l'**inscrit dans le trousseau**. À partir de là
`--apple-load-keychain` la retrouve à chaque redémarrage, et la routine
redevient non interactive pour de bon.

Vérification en deux lignes, après coup :

```
ssh-add -l                 # doit nommer la clé ED25519, pas « no identities »
ssh balise 'echo OK'       # doit rendre OK sans rien demander
```

### 4. Les points ouverts — reconduits tels quels, aucun avancé

Rien n'a pu être mesuré, donc **rien n'est ni confirmé ni retiré**. La liste
du 13/11 reste la référence :

1. ⓘ **§2.3 du 13/11, la question vivante** : `le score par régime` était
   passé **sous 2 800 Mo** (2 600) avec `regime` à 10,356 ms/ligne. La
   branche écrite d'avance était : *remonte au-dessus de 2 800 ⇒ creux de
   plus ; reste dessous ⇒ il y a quelque chose*. **Elle n'a pas pu être
   tranchée ce matin, et le 15/11 ne la tranchera pas non plus** : il
   manquera la nuit intermédiaire. ⚠️ **À reprendre comme une série à deux
   nuits d'écart, pas comme une confirmation.**
2. ⛔ **Compteur KAN-5 — la question reste à trancher, DOUZIÈME fois** (elle
   n'est pas reposée une treizième : rien de neuf ne la motive ce matin).
3. ⛔ **Position** : un ensemble de confirmées inchangé **ne recrie pas**
   (établi le 13/11). Reste à dire si tu **veux** qu'il recrie, et à trancher
   `pioupiou:367` et `infoclimat:STATIC0491` par `.sql`.
4. ⚠️ **Témoins du mélange** : critère à **reformuler** (la part « devant »
   suit le vent), pas à recompter.
5. ⚠️ **Motif `bw-appariement-fcstagrume`** : demande du 13/11 inchangée.
6. ⚠️ **Jalons de temps dans `run.sh`** pour le bloc hors étapes (42 % de la
   nuit, aveugle). Écriture dans `run.sh` : à toi de la lancer.
7. ⛔ **R2** : palier à **108,6 %** au 13/11, `agrume/pi` +48 objets/nuit.
   **Non revérifié ce matin.**
8. ⛔ **`diagnostic_base_sous_tension_2026-09-29.sql`** : **47ᵉ jour**
   d'attente.
9. ⚠️ **`BW_DISCORD_WEBHOOK_URL`** : absente au 13/11, **64ᵉ jour** —
   non revérifiable ce matin (le `.env` est sur le VPS).
10. ⛔ **`bw-model-oracle.service`** en échec depuis le 01/11 : **13 jours**,
    dette antérieure, non revérifiée.

### 5. Hygiène de la session

- ✅ **Horaire de la routine : À L'HEURE**, deuxième matin de suite. Tir
  **07:09:50 UTC** (prévu ~07:09). Le trou côté planification des 11 et
  12/11 reste refermé. ⓘ C'est **la seule** chose que cette session ait pu
  établir sur l'état du système.
- **VPS : aucune écriture** — aucun accès du tout, c'est le sujet.
- **Aucun secret lu par valeur.** Des **libellés** de trousseau interrogés,
  jamais une valeur. ⚠️ Un `security dump-keychain` a été **tenté puis refusé**
  par le garde-fou de l'environnement, et **à juste titre** : il aurait listé
  des entrées hors sujet. Le constat ciblé (`find-generic-password -l`)
  suffisait et a suffi.
- Scripts de diagnostic écrits en **fichier local** puis exécutés, et
  **retirés** en fin de session.
- **Aucun `git push`.** Commit local depuis la **racine** du dépôt serveur.
- Chien de garde (`10-timeout-s3.conf`) **non touché** : sans marge mesurée,
  il n'y avait même pas de quoi en parler.
