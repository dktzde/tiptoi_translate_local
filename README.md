# tiptoi_translate_local

Übersetzt deutsche Tiptoi-Bücher und -Spiele ins Französische, auf dem eigenen Windows-PC.

## Warum?

Viele Tiptoi-Titel gibt es nicht auf Französisch, und die Bücherei hat nur die deutschen. Dieses Skript ersetzt
die Sprache in der Audiodatei (GME), das deutsche Buch spricht dann Französisch.

Es ist die lokale Variante von [tiptoi_translate](https://github.com/dktzde/tiptoi_translate): Die Spracherkennung
(Whisper) läuft auf der Intel-Grafik im Laptop, ohne NVIDIA-Karte und ohne Google Colab.

> Gibt es eine offizielle französische Datei von Ravensburger, nimm lieber die.

## Einrichten

Du brauchst [uv](https://docs.astral.sh/uv/), ffmpeg (`choco install ffmpeg`), [Claude Code](https://claude.com/claude-code)
(einmal `claude` starten und anmelden) und [tttool 1.11](https://github.com/entropia/tip-toi-reveng/releases), entpackt nach `tools/tttool/`.

```powershell
uv venv --python 3.12 .venv
uv pip install webrtcvad-wheels -r requirements.txt --override windows-overrides.txt
```

## Benutzen

```powershell
.venv\Scripts\python pipeline.py 01_input\buch.gme --use-patcher-sl
```

Die fertige Datei liegt in `06_output\` und wird per USB auf den Stift kopiert. Bricht der Lauf ab, denselben Befehl
noch einmal starten: Fertige Schritte werden übersprungen.

Für lange Läufe hält `python tools\wachhalten.py 8` den PC acht Stunden wach (nur am Netzteil, Deckel offen lassen).

| Option | Bedeutung |
|---|---|
| `--use-patcher-sl` | Spiele im Buch bleiben erhalten (empfohlen) |
| `--limit 10` | Probelauf mit den ersten 10 Tonspuren |
| `--device` | `GPU` (Standard) oder `CPU`; `NPU` und `GPU+NPU` gehen, sind hier aber zweimal abgestürzt |
| `--transcriber whisper` | ohne Intel-Grafik, langsamer |
| `--language` | `fr` (Standard), `ch` und Dialekte, siehe [Stimmen](docs/voices.md) |

## Spiele ganz neu packen (experimentell)

Mit `--use-patcher-sl` darf eine Tonspur nicht größer werden als im Original. Ohne diese Grenze geht es mit einem selbst
gebauten tttool. In Git Bash, einmalig, etwa 25 Minuten und 5 GB, ohne Admin-Rechte:

```bash
bash tools/tttool_bauen_windows.sh
```

Danach die fertigen Tonspuren neu verpacken:

```powershell
.venv\Scripts\python -X utf8 repack_tttool.py 01_input\buch.gme 05_tts_output\buch\fr 06_output\buch_fr_tttool.gme
```

## Gut zu wissen

- Lokal läuft nur die Spracherkennung. Die Texte gehen zum Übersetzen an Claude und zum Vertonen an Microsoft (edge-tts).
- Stand: Ein echtes Buch (506 Tonspuren) läuft komplett durch, Whisper samt Sprecher-Erkennung brauchte 15 Minuten. Auf dem Stift noch nicht getestet.
- Privates Bastelprojekt ohne Verbindung zu Ravensburger. GME-Dateien sind nicht enthalten.

Dank an [tip-toi-reveng](https://github.com/entropia/tip-toi-reveng) für `tttool`. Lizenz: [MIT](LICENSE).

---

**English:** Translates German Tiptoi books into French on a Windows PC. Speech recognition runs locally on an Intel GPU;
translation uses Claude Code, the new voices come from edge-tts. Bring your own GME files.
