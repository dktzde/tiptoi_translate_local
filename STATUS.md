# Stand

26.12.2026. „Geprüft“ heißt: `tools/gme_pruefen.py` meldet GESAMT PASS. **Auf dem Stift ist noch keine dieser Dateien getestet.**

## Übersetzte Titel (Deutsch → Französisch)

GME-Dateien gibt es hier nicht, sie gehören Ravensburger.

| ID | Titel | Stand |
|---|---|---|
| 50 | Die Welt der Fahrzeuge | geprüft |
| 51 | Puzzle Im Einsatz | geprüft |
| 67 | Komm mit auf die Baustelle | geprüft |
| 116 | Wale und Delfine | geprüft |
| 159 | Unterwegs mit der Polizei | geprüft |
| 197 | Tiere im Garten | geprüft |
| 199 | Rätselspaß auf dem Bauernhof | geprüft |
| 201 | Heute gehen wir einkaufen | geprüft |
| 207 | Zahlen-Hexe | geprüft |
| 215 | Puzzle Bauernhof | geprüft |
| 233 | Puzzle Feuerwehrmann Sam | geprüft |
| 235 | Puzzle Zoo | geprüft |
| 236 | Puzzle Die Eiskönigin | geprüft |
| 241 | Wir entdecken Pferde und Ponys | geprüft |
| 251 | Quiz Dinosaurier | geprüft |
| 253 | Quiz Naturgewalten | geprüft |
| 254 | Quiz Altes Ägypten | geprüft |
| 255 | Puzzle Peppa Pig | geprüft |
| 262 | Puzzle Müllabfuhr | geprüft |
| 270 | Tiere der Welt | geprüft |
| 284 | Quiz Unter Wasser | geprüft |
| 285 | Quiz Tier-Rekorde | geprüft |
| 286 | Puzzle Dinosaurier | geprüft |
| 288 | Die Erde: Ozeane, Wetter und Vulkane | geprüft |
| 293 | Wir erkunden den Weltraum | geprüft |
| 294 | Quiz Weltraum | geprüft |
| 298 | Team SMART: Geheimnis im Drachenwald | geprüft |
| 301 | Puzzle Bauernhoftiere | geprüft |
| 303 | Team SMART: Diebstahl im Tier-Express | geprüft |

Alle mit `--use-patcher-sl` in gleicher Länge gepackt, nicht mit `repack_tttool.py`.
Gibt es zwei Ausgaben mit verschiedener ID, ist es die neuere.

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
