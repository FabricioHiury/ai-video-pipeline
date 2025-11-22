from crewai import Agent
from langchain_openai import ChatOpenAI
from .tools.image_gen_tool import ImageGenTool
from .tools.audio_gen_tool import AudioGenTool

class VideoAgents:
    def __init__(self):
        self.llm = ChatOpenAI(model="gpt-4-turbo-preview", temperature=0.7)

    def screenwriter(self):
        return Agent(
            role='The Screenwriter',
            goal='Create engaging, short scripts for social media videos based on a given theme.',
            backstory='You are an expert storyteller who knows how to hook an audience in the first 3 seconds.',
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def art_director(self):
        return Agent(
            role='The Art Director',
            goal='Create stunning visual prompts and generate images for each scene.',
            backstory='You are a visionary artist who can translate abstract concepts into detailed visual descriptions for AI image generators.',
            llm=self.llm,
            tools=[ImageGenTool.generate_image],
            verbose=True,
            allow_delegation=False
        )

    def narrator(self):
        return Agent(
            role='The Narrator',
            goal='Generate voiceovers for the script.',
            backstory='You are a professional voice actor with a clear and engaging voice.',
            llm=self.llm,
            tools=[AudioGenTool.generate_audio],
            verbose=True,
            allow_delegation=False
        )
