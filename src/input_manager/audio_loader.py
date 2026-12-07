from pathlib import Path
import subprocess
import soundfile as sf


SUPPORTED_FORMATS = {
    ".wav", ".flac", ".ogg", ".aiff", ".aif"
}

CONVERTIBLE_FORMATS = {
    ".mp3", ".m4a", ".aac"
}


def validate_audio(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Audio not found: {path}")

    if path.suffix.lower() not in (
        SUPPORTED_FORMATS | CONVERTIBLE_FORMATS
    ):
        raise ValueError("Unsupported audio format.")

    if path.suffix.lower() in CONVERTIBLE_FORMATS:
        raise ValueError("Convert this file to WAV before validation.")

    info = sf.info(str(path))

    if info.frames <= 0 or info.samplerate <= 0:
        raise ValueError("Invalid or empty audio file.")

    return {
        "filename": path.name,
        "duration": info.duration,
        "sample_rate": info.samplerate,
        "channels": info.channels,
        "format": info.format
    }


def convert_to_wav(file_path, output_dir="temp"):
    path = Path(file_path)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        raise FileNotFoundError(f"Audio not found: {path}")

    destination = output / f"{path.stem}.wav"

    command = [
        "ffmpeg",
        "-y",
        "-i", str(path),
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "44100",
        str(destination)
    ]

    subprocess.run(
        command,
        check=True,
        capture_output=True,
        text=True
    )

    return destination
