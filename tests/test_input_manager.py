import numpy as np
import soundfile as sf

from PIL import Image

from src.input_manager.image_loader import (
    load_image,
    get_image_info
)

from src.input_manager.audio_loader import (
    validate_audio,
    convert_to_wav
)

from src.utils.device_manager import (
    get_available_device,
    get_device_info
)

from src.utils.memory_manager import (
    get_memory_info,
    check_memory
)


def test_image_loader(tmp_path):
    image_path = tmp_path / "test.png"

    Image.new("RGB", (640, 480)).save(image_path)

    image = load_image(image_path)

    assert image.size == (640, 480)
    assert image.mode == "RGB"


def test_image_info(tmp_path):
    image_path = tmp_path / "test.png"

    Image.new("RGB", (640, 480)).save(image_path)

    info = get_image_info(image_path)

    assert info["width"] == 640
    assert info["height"] == 480


def test_audio_loader(tmp_path):
    audio_path = tmp_path / "test.wav"

    audio = np.zeros(44100, dtype=np.float32)

    sf.write(audio_path, audio, 44100)

    info = validate_audio(audio_path)

    assert info["sample_rate"] == 44100
    assert info["duration"] == 1.0


def test_audio_conversion(tmp_path):
    source = tmp_path / "test.wav"
    destination_dir = tmp_path / "converted"

    audio = np.zeros(44100, dtype=np.float32)
    sf.write(source, audio, 44100)

    result = convert_to_wav(source, destination_dir)

    assert result.exists()
    assert result.suffix == ".wav"


def test_device_manager():
    device = get_available_device()
    info = get_device_info()

    assert device in ("mps", "cuda", "cpu")
    assert "pytorch_version" in info


def test_memory_manager():
    info = get_memory_info()

    assert info["total_gb"] > 0
    assert 0 <= info["used_percent"] <= 100

    assert isinstance(check_memory(), bool)
