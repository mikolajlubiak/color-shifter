from collections import Counter
import colorsys
import io

from PIL import Image
import raylib

path = input("Image path: ").strip("'")

img = Image.open(path)

# img = img.convert("RGBA")

# if img.width > 1920:
#     img = img.resize((1920, int(1920 / img.width * img.height)), Image.NEAREST)

width = img.width
height = img.height
format = img.format

pixels = img.load()

# data = img.tobytes()
# ray_image = raylib.LoadImageFromMemory(("."+format).encode(), data, len(data))

# ray_image = raylib.LoadImage(path.encode())
# ray_texture = raylib.LoadTextureFromImage(ray_image)

ray_texture = raylib.LoadTexture(path.encode())
ray_render_texture = raylib.LoadRenderTexture(width, height)
ray_shader = raylib.LoadShader(vsFileName="".encode(), fsFileName="shader.fs".enocde())

t_color = [170, 51, 255]
c_color = list(Counter(list(img.getdata())).most_common(1)[0][0])

_h, _s, value = colorsys.rgb_to_hsv(
    t_color[0] / 255, t_color[1] / 255, t_color[2] / 255
)

for i in range(3):
    c_color[i] /= 255

h, s, v = colorsys.rgb_to_hsv(c_color[0], c_color[1], c_color[2])
r, g, b = colorsys.hsv_to_rgb(h, s, value)
c_color = [r * 255, g * 255, b * 255]


def order(values):
    return sorted(range(len(values)), key=lambda i: values[i], reverse=True)


t_idx = order(t_color)
c_idx = order(c_color)

transform = [0, 0, 0]
for i in range(3):
    transform[t_idx[i]] = c_idx[i]

modifier = []
for i in range(3):
    if c_color[transform[i]] == 0:
        modifier.append(1)
    else:
        modifier.append(t_color[i] / c_color[transform[i]])

ray_transform_loc = raylib.GetShaderLocation(ray_shader, "transform")
ray_modifier_loc = raylib.GetShaderLocation(ray_shader, "modifier")

ray_transform = raylib.ffi.new("struct Vector3 *", transform)
ray_modifier = raylib.ffi.new("struct Vector3 *", modifier)

raylib.SetShaderValue(ray_shader, ray_transform_loc, ray_transform, raylib.SHADER_UNIFORM_VEC3)
raylib.SetShaderValue(ray_shader, ray_modifier_loc, ray_modifier, raylib.SHADER_UNIFORM_VEC3)

raylib.BeginTextureMode(ray_render_texture)

raylib.BeginShaderMode(ray_shader)

raylib.DrawTextureRec(ray_texture, [ 0, 0, ray_texture.width,-ray_texture.height], [0.0], raylib.WHITE)

raylib.EndShaderMode()

raylib.EndTextureMode()

ray_mod_image = raylib.LoadImageFromTexture(ray_render_texture.texture)

mod_image = Image.open(io.BytesIO(ray_mod_image.data))

mod_image.save("out.png", "PNG")
