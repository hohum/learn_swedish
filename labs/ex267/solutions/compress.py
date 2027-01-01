"""Day 3. Compress a small model with LLM Compressor, the library in the Red Hat AI Model Optimization Toolkit.

Needs its own environment, see day3.md. Run: python compress.py     Output: models/qwen-w4a16/
"""
from pathlib import Path

from llmcompressor import oneshot
from llmcompressor.modifiers.quantization import QuantizationModifier

SOURCE = "Qwen/Qwen2.5-0.5B-Instruct"
TARGET = Path(__file__).resolve().parent / "models" / "qwen-w4a16"


def compress():
    # >>> Make a QuantizationModifier for targets "Linear" with scheme "W4A16" (4-bit weights, 16-bit activations)
    # >>> that ignores "lm_head". Call oneshot with model=SOURCE, recipe=<your modifier> and output_dir=str(TARGET).
    recipe = QuantizationModifier(targets="Linear", scheme="W4A16", ignore=["lm_head"])
    oneshot(model=SOURCE, recipe=recipe, output_dir=str(TARGET))
    # <<<


if __name__ == "__main__":
    compress()
    size = sum(f.stat().st_size for f in TARGET.glob("*.safetensors")) / 1e6
    print(f"{TARGET}: {size:.0f} MB of weights. The original has about 990 MB.")
