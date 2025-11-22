import os
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips

class VideoAssemblyService:
    def assemble_video(self, project_id: str):
        base_dir = f"/tmp/{project_id}"
        files = sorted(os.listdir(base_dir))
        
        scenes = []
        # Naive matching: assumes scene_X.png and scene_X.mp3 exist
        # In a real app, we'd parse the filenames more robustly
        
        # Find max scene index
        max_index = -1
        for f in files:
            if f.startswith("scene_") and (f.endswith(".png") or f.endswith(".mp3")):
                try:
                    idx = int(f.split("_")[1].split(".")[0])
                    if idx > max_index:
                        max_index = idx
                except:
                    pass
                    
        clips = []
        for i in range(max_index + 1):
            img_path = f"{base_dir}/scene_{i}.png"
            audio_path = f"{base_dir}/scene_{i}.mp3"
            
            if os.path.exists(img_path) and os.path.exists(audio_path):
                audio_clip = AudioFileClip(audio_path)
                img_clip = ImageClip(img_path).set_duration(audio_clip.duration)
                img_clip = img_clip.set_audio(audio_clip)
                clips.append(img_clip)
                
        if not clips:
            raise Exception("No clips found to assemble")
            
        final_video = concatenate_videoclips(clips)
        output_path = f"{base_dir}/final_video.mp4"
        final_video.write_videofile(output_path, fps=24)
        
        return output_path
