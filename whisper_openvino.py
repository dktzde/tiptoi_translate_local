"""
Whisper lokal auf Intel-Hardware (OpenVINO): GPU, NPU oder CPU.

faster-whisper beschleunigt nur auf NVIDIA. Die Modelle kommen fertig umgewandelt von
https://huggingface.co/OpenVINO und landen beim ersten Lauf in models/.
"""

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import soundfile as sf
import soxr
from faster_whisper.vad import VadOptions, get_speech_timestamps

SAMPLE_RATE   = 16000
DEFAULT_MODEL = "large-v3-turbo"
DEVICES       = ["GPU", "NPU", "CPU", "GPU+NPU"]   # GPU+NPU: beide gleichzeitig, fast doppelt so schnell
MODELS_DIR    = Path(__file__).parent / "models"


def load_16k(audio_file: Path) -> np.ndarray:
    """Audio als Mono mit 16 kHz. Nicht über faster-whisper: dessen Dekoder läuft mit aktuellem PyAV nicht."""
    audio, rate = sf.read(str(audio_file), dtype="float32", always_2d=True)
    return soxr.resample(audio.mean(axis=1), rate, SAMPLE_RATE)


class OpenVinoWhisper:
    def __init__(self, model: str = DEFAULT_MODEL, device: str = "GPU"):
        import openvino_genai
        from huggingface_hub import snapshot_download

        name = f"whisper-{model}-int8-ov"
        path = snapshot_download(f"OpenVINO/{name}", local_dir=MODELS_DIR / name)
        # Cache: das Übersetzen des Modells für die GPU fällt nur beim ersten Lauf an
        self._pipes = []
        for name in device.split("+"):
            options = {"CACHE_DIR": str(MODELS_DIR / "cache")}
            if name == "NPU":
                options["STATIC_PIPELINE"] = True
            self._pipes.append(openvino_genai.WhisperPipeline(path, name, **options))

    def transcribe(self, audio_file: Path, pipe=None) -> tuple[str, dict | None]:
        """Gibt (Text, Zeitstempel) zurück. Ohne Sprache ("", None): Whisper erfindet sonst Text zu Geräuschen."""
        audio  = load_16k(audio_file)
        speech = get_speech_timestamps(audio, VadOptions(min_silence_duration_ms=300))
        if not speech:
            return "", None
        start, end = speech[0]["start"], speech[-1]["end"]
        result = (pipe or self._pipes[0]).generate(audio[start:end], language="<|de|>", task="transcribe", return_timestamps=True)
        timing = {
            "start":    round(start / SAMPLE_RATE, 3),
            "end":      round(end / SAMPLE_RATE, 3),
            "duration": round(len(audio) / SAMPLE_RATE, 3),
        }
        return str(result).strip(), timing

    def transcribe_to(self, audio_file: Path, transcript_file: Path, pipe=None) -> str:
        """Schreibt Transkript und Zeitstempel (für den Geräusch-Mix)."""
        text, timing = self.transcribe(audio_file, pipe)
        if text and timing:
            ts_file = transcript_file.with_name(f"{transcript_file.stem}_ts.json")
            ts_file.write_text(json.dumps(timing), encoding="utf-8")
        transcript_file.write_text(text, encoding="utf-8")
        return text

    def transcribe_all(self, todo: list[tuple[Path, Path]]) -> None:
        """Transkribiert (Audio, Transkript)-Paare; jedes Gerät holt sich die nächste freie Spur."""
        total, queue = len(todo), iter(enumerate(todo, 1))

        def work(pipe) -> None:
            for i, (audio_file, transcript_file) in queue:   # next() auf enumerate ist durch den GIL atomar
                self.transcribe_to(audio_file, transcript_file, pipe)
                if i % 100 == 0 or i == total:
                    print(f"  Whisper: {i}/{total}", flush=True)

        with ThreadPoolExecutor(len(self._pipes)) as pool:
            for job in [pool.submit(work, pipe) for pipe in self._pipes]:
                job.result()
