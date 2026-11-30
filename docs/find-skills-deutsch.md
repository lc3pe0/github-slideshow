# find-skills für Claude Code — Setup & Prompts (Deutsch)

`find-skills` (von Vercel Labs) sucht dir passende Skills im offenen Verzeichnis, zeigt Quelle und Installationszahl und installiert auf dein Okay.

- Repo: https://github.com/vercel-labs/skills (Ordner `skills/find-skills`)
- Verzeichnis: https://skills.sh

## In diesem Repo bereits installiert

`find-skills` liegt auf Projektebene unter `.claude/skills/find-skills/` (Version festgehalten in `skills-lock.json`).
Jede Claude-Code-Session in diesem Repo hat den Skill automatisch.

## Auf deinem eigenen Rechner (global)

```bash
npx skills add https://github.com/vercel-labs/skills --skill find-skills -g -a claude-code -y
```

Prüfen: `npx skills list` → Claude Code neu starten → „Welche Skills hast du gerade installiert?“
Global installiert liegt der Skill in `~/.claude/skills/`.

Wichtige Befehle: `npx skills find [Begriff]` · `npx skills add <owner/repo>` · `npx skills update`

> **Erst zeigen lassen, dann installieren.** Ein Skill gibt Claude neue Anweisungen. Nur installieren, was du verstehst und aus einer Quelle kommt, der du vertraust.

## Die drei besten Prompts

### 1 · Die passenden Skills für dein Projekt

```
Nutz find-skills. Ich arbeite gerade an: [Projekt oder Ziel in einem Satz].
Schau dir dafür auch die Dateien in diesem Ordner an.
Such mir die 5 Skills, die mir dabei am meisten helfen. Zeig mir für jeden als kurze Liste:
Name, was er macht, Quelle, Anzahl Installationen und den Befehl zum Installieren.
Nimm nur Skills mit über 1.000 Installationen. Installier noch nichts, ich entscheide danach.
```

### 2 · Der Setup-Check: Was fehlt mir?

```
Nutz find-skills. Schau dir an, welche Skills ich gerade installiert habe und wofür ich
Claude meistens nutze: [deine 3 häufigsten Aufgaben].
Sag mir dann:
- welche Skills ich doppelt habe oder nicht brauche
- welche 3 Skills mir für meine Aufgaben noch fehlen
Begründe jeden Vorschlag in einem Satz und nenn Quelle und Installationen. Installier noch nichts.
```

### 3 · Ein kompletter Workflow, fertig eingerichtet

```
Nutz find-skills. Ich will jede Woche [Aufgabe] mit Claude erledigen.
Zerleg das in die einzelnen Schritte und such für jeden Schritt den besten Skill.
Zeig mir das als Tabelle: Schritt, Skill, Quelle, Installationen.
Wenn ich "ok" sage, installier alle global für Claude Code und zeig mir danach,
mit welchem Satz ich den Workflow jede Woche starte.
```

**Pro-Tipp:** Je genauer das Ergebnis beschrieben ist, desto besser die Treffer („3 Reels pro Woche für mein Café“ statt „Hilf mir mit Marketing“).

## Wenn's hakt

- **`npx: command not found`** → Node.js von nodejs.org installieren, Terminal neu öffnen.
- **Claude kennt den Skill nicht** → Claude Code neu starten; `npx skills list` prüfen, sonst mit `-a claude-code` wiederholen.
- **Skill nur in einem Projekt** → ohne `-g` installiert; nochmal mit `-g`.
- **Keine Treffer** → andere Begriffe („deployment“ statt „deploy“) oder Aufgabe genauer beschreiben.
- **Aktuell halten** → ab und zu `npx skills update`.
