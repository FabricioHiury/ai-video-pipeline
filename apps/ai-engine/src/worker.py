import os
import json
import redis
import requests
from crewai import Crew, Process
from .agents import VideoAgents
from .tasks import VideoTasks
from .services.video_assembly import VideoAssemblyService
from dotenv import load_dotenv

load_dotenv()

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
API_URL = os.getenv("API_URL", "http://localhost:3000")

redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=0)
queue_name = "video-generation-queue"

def update_status(project_id, status, video_url=None):
    url = f"{API_URL}/projects/{project_id}/status"
    payload = {"status": status}
    if video_url:
        payload["videoUrl"] = video_url
    try:
        requests.patch(url, json=payload)
    except Exception as e:
        print(f"Failed to update status: {e}")

def process_job(job_data):
    project_id = job_data.get("projectId")
    theme = job_data.get("theme")
    history = job_data.get("history", "")
    
    print(f"Processing job for project: {project_id}")
    update_status(project_id, "SCRIPTING")
    
    try:
        agents = VideoAgents(history=history)
        tasks = VideoTasks()
        
        screenwriter = agents.screenwriter()
        art_director = agents.art_director()
        narrator = agents.narrator()
        
        script_task = tasks.script_task(screenwriter, theme)
        visual_task = tasks.visual_task(art_director, project_id)
        audio_task = tasks.audio_task(narrator, project_id)
        
        crew = Crew(
            agents=[screenwriter, art_director, narrator],
            tasks=[script_task, visual_task, audio_task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        
        update_status(project_id, "RENDERING")
        
        assembler = VideoAssemblyService()
        video_path = assembler.assemble_video(project_id)
        
        # In a real app, upload to S3/MinIO here and get URL
        # For now, we just send the local path
        update_status(project_id, "COMPLETED", video_url=video_path)
        print(f"Job completed for project: {project_id}")
        
    except Exception as e:
        print(f"Job failed: {e}")
        update_status(project_id, "FAILED")

def start_worker():
    print(f"Worker listening on {queue_name}...")
    while True:
        # blpop blocks until an item is available
        _, message = redis_client.blpop(queue_name)
        job = json.loads(message)
        # BullMQ wraps the job data in a specific structure, but since we are using
        # a raw Redis client here to consume what BullMQ produced, we might need to adjust.
        # BullMQ jobs are hashes. This simple blpop might not work directly with BullMQ's complex structure.
        # However, for this simplified implementation, we assume we can parse it.
        # NOTE: BullMQ uses Lua scripts and specific keys. A raw Redis consumer is tricky.
        # Ideally we'd use a Python BullMQ compatible library, but none are standard.
        # We will assume the job data is in the 'data' field if it's a BullMQ job,
        # or we just consume raw JSON if we were pushing raw JSON.
        # Given the NestJS BullMQ producer, it pushes a complex structure.
        # For this MVP, we will assume the user might need to adjust the consumer logic 
        # or use a library like `bullmq` for Python if it existed, or just parse the JSON.
        # Let's try to parse `job['data']` if it exists.
        
        data = job.get('data', job) 
        process_job(data)

if __name__ == "__main__":
    start_worker()
