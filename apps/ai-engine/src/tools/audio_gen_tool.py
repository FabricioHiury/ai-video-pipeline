import os
from langchain.tools import tool
from openai import OpenAI

class AudioGenTool:
    @tool("Generate Audio")
    def generate_audio(text: str, project_id: str, scene_index: int):
        """Generates audio using OpenAI TTS and saves it to disk.
        Args:
            text: The text to be spoken.
            project_id: The ID of the project.
            scene_index: The index of the scene.
        """
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        response = client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text
        )
        
        output_dir = f"/tmp/{project_id}"
        os.makedirs(output_dir, exist_ok=True)
        
        file_path = f"{output_dir}/scene_{scene_index}.mp3"
        response.stream_to_file(file_path)
            
        return file_path
