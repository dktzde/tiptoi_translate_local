# Stand

25.12.2026. „Geprüft“ heißt: `tools/gme_pruefen.py` meldet GESAMT PASS. **Auf dem Stift ist noch keine dieser Dateien getestet.**

## Übersetzte Titel (Deutsch → Französisch)

GME-Dateien gibt es hier nicht, sie gehören Ravensburger.

| ID | Titel | Stand |
|---|---|---|
| 51 | Puzzle Im Einsatz | geprüft |
| 67 | Komm mit auf die Baustelle | geprüft |
| 116 | Wale und Delfine | geprüft |
| 197 | Tiere im Garten | geprüft |
| 251 | Quiz Dinosaurier | geprüft |
| 270 | Tiere der Welt | geprüft |
| 284 | Quiz Unter Wasser | geprüft |
| 285 | Quiz Tier-Rekorde | geprüft |
| 293 | Wir erkunden den Weltraum | geprüft |
| 294 | Quiz Weltraum | geprüft |
| 253 | Quiz Naturgewalten | übersetzt, Prüfung offen |
| 254 | Quiz Altes Ägypten | in Arbeit |
| 288 | Die Erde: Ozeane, Wetter und Vulkane | in Arbeit |
| 50 | Die Welt der Fahrzeuge | geplant |
| 159 | Unterwegs mit der Polizei | geplant |
| 241 | Wir entdecken Pferde und Ponys | geplant |

## Technik

| Teil | Stand |
|---|---|
| Whisper auf der Intel-GPU | läuft, etwa 35 Tonspuren pro Minute (Core Ultra 7 165U) |
| Whisper auf der NPU | stürzt ab (`ZE_RESULT_ERROR_DEVICE_LOST`), auch mit Treiber 32.0.100.5600 und OpenVINO 2026.5.1 |
| Übersetzung mit `claude -p` | läuft, Modell `sonnet`, Effort `medium` |
| Packen in gleicher Länge (`--use-patcher-sl`) | läuft, Standardweg |
| `tttool` unter Windows selbst bauen | läuft |
| Neu packen mit `repack_tttool.py` | experimentell, Gegenprobe am PC ohne Unterschiede |

## Offen

- Dateien auf dem echten Stift testen, zuerst das Puzzle
- Restliche Titel fertig übersetzen und prüfen
