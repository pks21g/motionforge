import gradio as gr

from src.utils.device_manager import get_device_info
from src.utils.memory_manager import get_memory_info


def get_system_status():
    device = get_device_info()
    memory = get_memory_info()

    return (
        f"Compute device: {device['device']}\n"
        f"PyTorch: {device['pytorch_version']}\n"
        f"MPS built: {device['mps_built']}\n"
        f"MPS available: {device['mps_available']}\n"
        f"Total system memory: {memory['total_gb']} GB\n"
        f"Available system memory: {memory['available_gb']} GB\n"
        f"Memory usage: {memory['used_percent']}%"
    )


def validate_inputs(images, audio_files):
    if not images:
        return "Error: Upload at least one image."

    if not audio_files:
        return "Error: Upload at least one audio file."

    return (
        "Input validation successful!\n"
        f"Images received: {len(images)}\n"
        f"Audio files received: {len(audio_files)}"
    )


with gr.Blocks(title="MotionForge") as demo:

    gr.Markdown("# MotionForge")
    gr.Markdown("Local AI Image + Audio to Video Generator")

    with gr.Accordion("System Information", open=True):
        system_status = gr.Textbox(
            label="Hardware Status",
            value=get_system_status,
            lines=7,
            interactive=False
        )

        refresh = gr.Button("Refresh System Status")
        refresh.click(
            fn=get_system_status,
            outputs=system_status
        )

    images = gr.File(
        label="Upload Images",
        file_count="multiple",
        file_types=["image"],
        type="filepath"
    )

    audio = gr.File(
        label="Upload Audio",
        file_count="multiple",
        file_types=[".wav", ".mp3", ".flac", ".m4a"],
        type="filepath"
    )

    generate_button = gr.Button("Validate Inputs")

    status = gr.Textbox(
        label="Processing Status",
        lines=5
    )

    generate_button.click(
        fn=validate_inputs,
        inputs=[images, audio],
        outputs=status
    )


if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        share=False
    )
