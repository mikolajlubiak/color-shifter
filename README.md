# color-shifter

A Python tool that shifts the dominant color of an image to a target color using GPU-accelerated OpenGL shaders.

## How It Works

1. Detects the most frequently occurring color in the input image
2. Calculates a channel remapping and scaling to match the target color
3. Applies the transformation via a GLSL fragment shader (using raylib)
4. Saves the result as `out.png`

## Dependencies

- [Pillow](https://python-pillow.org/) – image loading and pixel analysis
- [raylib](https://github.com/electronstudio/raylib-python-cffi) – GPU rendering and shader support

## Requirements

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

You will be prompted for the path to an image. The color-shifted output is saved to `out.png`.
