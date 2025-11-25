import os
import vertexai
from vertexai.preview.vision_models import ImageGenerationModel
from crewai.tools import BaseTool
from pydantic import BaseModel, Field

class ImageGenInput(BaseModel):
    prompt: str = Field(..., description="The description of the image.")
    project_id: str = Field(..., description="The ID of the project (used for folder name).")
    scene_index: int = Field(..., description="The index of the scene.")

class ImageGenTool(BaseTool):
    name: str = "Generate Image"
    description: str = "Generates an image using Google Imagen 3 and saves it to disk."
    args_schema: type[BaseModel] = ImageGenInput

    def _run(self, prompt: str, project_id: str, scene_index: int):
        """Generates an image using Google Imagen 3 and saves it to disk."""
        
        # Initialize Vertex AI
        # Ensure GOOGLE_APPLICATION_CREDENTIALS or default auth is set up
        project = os.getenv("GOOGLE_CLOUD_PROJECT")
        location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
        
        try:
            vertexai.init(project=project, location=location)
            
            model = ImageGenerationModel.from_pretrained("imagen-3.0-generate-001")
            
            print(f"Generating image with Imagen 3 for: {prompt}")
            
            images = model.generate_images(
                prompt=prompt,
                number_of_images=1,
                language="en",
                aspect_ratio="1:1",
                safety_filter_level="block_some",
                person_generation="allow_adult",
            )
            
            output_dir = f"/tmp/{project_id}"
            os.makedirs(output_dir, exist_ok=True)
            
            file_path = f"{output_dir}/scene_{scene_index}.png"
            
            if images:
                images[0].save(location=file_path, include_generation_parameters=False)
                return file_path
            else:
                return "Failed to generate image."
                
        except Exception as e:
            print(f"Error generating image with Imagen 3: {e}")
            # Fallback or re-raise
            return f"Error: {str(e)}"
