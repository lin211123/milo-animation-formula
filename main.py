import os

ENTRY = """MILO FORMULA
LOCK (verbatim): "Milo, small round orange tabby, cream muzzle/chest, 3 forehead stripes, green eyes, teal collar, brass bell, same proportions, 2D storybook style, teal-amber palette, rain-glossed street, warm lantern glow."
NEGATIVE: redesign, extra limbs, text, watermark, dry ground.
WORKFLOW: 1) Image model: 4 reference sheets (front/side/expression/pose), seed 4217, character-ref 0.85. 2) Image-to-video: 5s, 24fps, 16:9, motion 4/10, locked/slow push-in; pin first frame to prior last frame. 3) Upscale 2x, teal shadows/amber highlights, grain 12%.
SCENES: S1 rainy street, shakes off rain, bell rings. S2 follows puddle reflections into alley. S3 finds unlit Rain Lantern, nudges it. S4 lantern glows, rain becomes gold sparks. S5 carries it home, street warms.
SOUND: same 4-note felt-piano motif, rain bed -18dB throughout, one bell chime/scene, 220Hz lantern hum S3-S5, no dialogue.
CHECK: regenerate (same seed) any drift in stripes, collar, palette, rain, motif."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
