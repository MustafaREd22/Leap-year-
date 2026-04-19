from google import genai
from google.genai import types
import time

# Initialize the client (Cloud Code handles auth if you're signed in to GCP)
client = genai.Client()

def generate_logo_video(logo_path, prompt):
    print("Uploading logo...")
    # Use your logo as an 'Ingredient'
    operation = client.models.generate_videos(
        model="veo-3.1-fast",
        prompt=prompt,
        config=types.GenerateVideosConfig(
            reference_images=[logo_path], # Your logo file
            aspect_ratio="16:9",         # Or "9:16" for vertical/Shorts
            video_format="mp4",
            resolution="1080p"            # Options: 720p, 1080p, 4k
        )
    )

    print(f"Rendering: {operation.name}...")

    # Poll for completion
    while not operation.done:
        time.sleep(5)

    result = operation.result()
    result.video.save("brand_reveal.mp4")
    print("Video saved as brand_reveal.mp4")

# Example Prompt for a high-end luxury feel
my_prompt = """
A cinematic product reveal. The logo is embossed on a sleek, matte black
surface. Soft amber light sweeps across the metallic edges of the logo
as cinematic smoke drifts in the background. High-fidelity textures,
4k, professional lighting.
"""

generate_logo_video("path/to/your_logo.png", my_prompt)
