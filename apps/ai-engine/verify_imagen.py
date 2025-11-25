import os
import sys
from unittest.mock import MagicMock, patch

# Mock environment variables
os.environ["GOOGLE_API_KEY"] = "dummy_key"
os.environ["GOOGLE_CLOUD_PROJECT"] = "dummy_project"

try:
    from src.agents import VideoAgents
    from src.tools.image_gen_tool import ImageGenTool
    print("Successfully imported VideoAgents and ImageGenTool")
except ImportError as e:
    print(f"Import failed: {e}")
    sys.exit(1)

def test_tool():
    print("Testing ImageGenTool (Imagen 3)...")
    try:
        tool_instance = ImageGenTool()
        print(f"Tool instance created: {tool_instance.name}")
        
        # Mock vertexai and ImageGenerationModel
        with patch("vertexai.init") as mock_init, \
             patch("vertexai.preview.vision_models.ImageGenerationModel.from_pretrained") as mock_from_pretrained, \
             patch("os.makedirs") as mock_makedirs:
            
            mock_model = MagicMock()
            mock_from_pretrained.return_value = mock_model
            
            mock_image = MagicMock()
            mock_model.generate_images.return_value = [mock_image]
            
            result = tool_instance._run(prompt="test prompt", project_id="test_project", scene_index=0)
            
            print(f"Tool execution result: {result}")
            
            # Verify calls
            mock_init.assert_called_once()
            mock_from_pretrained.assert_called_with("imagen-3.0-generate-001")
            mock_model.generate_images.assert_called_once()
            mock_image.save.assert_called_once()
            
            if result == "/tmp/test_project/scene_0.png":
                print("SUCCESS: Tool returned expected path")
            else:
                print(f"FAIL: Unexpected result: {result}")

    except Exception as e:
        print(f"Tool test failed: {e}")

def test_agents():
    print("Testing VideoAgents instantiation...")
    try:
        # Use real instance with dummy key
        agents = VideoAgents(history="Previous episode context")
        art_director = agents.art_director()
        print("Art Director agent created successfully")
        
        # Check if tool is assigned
        if art_director.tools and len(art_director.tools) > 0:
            tool_name = art_director.tools[0].name
            print(f"Art Director has {len(art_director.tools)} tools")
            print(f"Tool name: {tool_name}")
            if tool_name == "Generate Image":
                print("SUCCESS: Correct tool assigned")
            else:
                print(f"FAIL: Incorrect tool name: {tool_name}")
        else:
            print("FAIL: Art Director has no tools")

    except Exception as e:
        print(f"Agents test failed: {e}")

if __name__ == "__main__":
    test_tool()
    test_agents()
