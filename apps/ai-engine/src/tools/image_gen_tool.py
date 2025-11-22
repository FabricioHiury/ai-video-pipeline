import os
import requests
from langchain.tools import tool
from openai import OpenAI

class ImageGenTool:
    @tool("Generate Image")
    def generate_image(prompt: str, project_id: str, scene_index: int):
        """Generates an image using DALL-E 3 and saves it to disk.
        Args:
            prompt: The description of the image.
            project_id: The ID of the project.
            scene_index: The index of the scene.
        """
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )

        image_url = response.data[0].url
        image_data = requests.get(image_url).content
        
        output_dir = f"/tmp/{project_id}"
        os.makedirs(output_dir, exist_ok=True)
        
        file_path = f"{output_dir}/scene_{scene_index}.png"
        with open(file_path, "wb") as f:
            f.write(image_data)
            
        return file_path
