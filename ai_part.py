from google import genai
from dotenv import load_dotenv
from diffusers import StableDiffusionPipeline
import torch
import time

load_dotenv()
api_key = os.getenv("API_KEY")

client = genai.Client(api_key=api_key)

# Generate script
prompt = f"""
Write a 20-30 second YouTube Shorts style story.

Rules:
- Based on real mysterious events, crimes, or accidents
- Use a storytelling tone (like a narrator)
- NO dialogues (no "he said", no "narrator:")
- Write in continuous narration
- Short, punchy sentences
- Make it suspenseful and creepy
- Use real names if relevant

Example style:
"In 1999, a man vanished from a locked room in Tokyo. No signs of struggle. No exit. Just gone."

Make it feel like a dark documentary.

Timestamp: {time.time()}
"""

response = client.models.generate_content(
    model="gemini-flash-latest",
    contents=prompt
)

script = response.text
script = script[:600]  # limits to ~30 sec

print("\n🧠 Script:\n", script)

# Save script
with open("script.txt", "w", encoding="utf-8") as f:
    f.write(script)

# ------------------------
# IMAGE GENERATION
# ------------------------
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5"
)

pipe = pipe.to("cuda")

# memory optimizations for RTX 3050
pipe.enable_attention_slicing()
pipe.enable_model_cpu_offload()

lines = [line.strip() for line in script.split("\n") if line.strip()]

print("\n🎨 Generating images...\n")

for i, line in enumerate(lines[:3]):
    clean_line = line.split(") ")[-1]  # remove timestamp

    prompt = f"""
    {scene},

    realistic photograph,
    cinematic lighting,
    natural colors,
    moody atmosphere,
    fog, depth of field,
    shot on DSLR,
    ultra realistic,
    no text, no watermark,
    no glowing effects,
    no sci-fi,
    no abstract,
    no distorted face
    """

    image = pipe(
    prompt,
    negative_prompt="cartoon, anime, unrealistic, blurry, distorted, extra limbs, glowing face, text, watermark",
    num_inference_steps=30,
    guidance_scale=7.5
    ).images[0]

    filename = f"img{i+1}.png"
    image.save(filename)

    print(f"Saved {filename}")

print("\n✅ AI PART DONE")