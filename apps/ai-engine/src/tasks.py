from crewai import Task

class VideoTasks:
    def script_task(self, agent, theme):
        return Task(
            description=f"""
            Create a short video script about: {theme}.
            Consider the following context/history: {agent.history if hasattr(agent, 'history') else 'No context provided.'}
            The script should be broken down into 3-5 scenes.
            Return a JSON object with a list of scenes.
            Each scene must have:
            - "text": The narration text.
            - "visual_description": A detailed description for the image generator.
            """,
            agent=agent,
            expected_output="A JSON object containing a list of scenes with text and visual_description."
        )

    def visual_task(self, agent, project_id):
        return Task(
            description=f"""
            Take the script provided by the Screenwriter.
            For EACH scene in the script:
            1. Create a detailed visual description based on the "visual_description".
            2. Use the 'Generate Image' tool to generate the image.
            Pass the 'project_id' ({project_id}) and the scene index (0, 1, 2...) to the tool.
            """,
            agent=agent,
            expected_output="A confirmation that all images have been generated and saved."
        )

    def audio_task(self, agent, project_id):
        return Task(
            description=f"""
            Take the script provided by the Screenwriter.
            For EACH scene in the script:
            1. Use the 'Generate Audio' tool to generate the voiceover for the "text".
            Pass the 'project_id' ({project_id}) and the scene index (0, 1, 2...) to the tool.
            """,
            agent=agent,
            expected_output="A confirmation that all audio files have been generated and saved."
        )
