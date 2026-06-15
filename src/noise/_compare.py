import numpy as np
from PIL import Image
from noise import PerlinNoise


def make_fbm_grid(noise: PerlinNoise, width: int, height: int,
                  octaves: int, scale: float, gain: float, lacunarity: float,
                  use_new: bool) -> np.ndarray:
    xs = np.linspace(0, width, width, endpoint=False)
    ys = np.linspace(0, height, height, endpoint=False)
    xg, yg = np.meshgrid(xs, ys)
    data = np.zeros((height, width), dtype=np.float32)
    amp = 1.0
    freq = scale
    maxv = 0.0
    for _ in range(octaves):
        if use_new:
            octave = noise._evaluate_grid(xg * freq, yg * freq)
        else:
            octave = noise._evaluate_grid_old(xg * freq, yg * freq)
        data += octave * amp
        maxv += amp
        amp *= gain
        freq *= lacunarity
    return data / maxv


W, H = 256, 256
SEED = 42
SCALE = 0.02       # низкая частота — квадраты виднее
OCTAVES = 1        # без октав, чтобы дефект был максимально заметен
GAIN = 0.5
LACUNARITY = 2.0

pn = PerlinNoise(SEED)

old_raw = make_fbm_grid(pn, W, H, OCTAVES, SCALE, GAIN, LACUNARITY, use_new=False)
new_raw = make_fbm_grid(pn, W, H, OCTAVES, SCALE, GAIN, LACUNARITY, use_new=True)

old_img = Image.fromarray((old_raw * 255).clip(0, 255).astype(np.uint8), mode="L")
new_img = Image.fromarray((new_raw * 255).clip(0, 255).astype(np.uint8), mode="L")

old_img.save("value_noise_1oct.png")
new_img.save("gradient_noise_1oct.png")

# бонус: 4 октавы для сравнения
old4 = make_fbm_grid(pn, W, H, 4, SCALE, GAIN, LACUNARITY, use_new=False)
new4 = make_fbm_grid(pn, W, H, 4, SCALE, GAIN, LACUNARITY, use_new=True)
Image.fromarray((old4 * 255).clip(0, 255).astype(np.uint8), mode="L").save("value_noise_4oct.png")
Image.fromarray((new4 * 255).clip(0, 255).astype(np.uint8), mode="L").save("gradient_noise_4oct.png")

print("Saved:")
print("  value_noise_1oct.png    — value noise, 1 octave (квадраты!)")
print("  gradient_noise_1oct.png — gradient noise, 1 octave (гладко)")
print("  value_noise_4oct.png    — value noise, 4 octaves")
print("  gradient_noise_4oct.png — gradient noise, 4 octaves")
