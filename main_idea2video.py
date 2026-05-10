import asyncio
from pipelines.idea2video_pipeline import Idea2VideoPipeline


# SET YOUR OWN IDEA, USER REQUIREMENT, AND STYLE HERE
idea = \
    """
A playful orange tabby cat spots a small grey mouse scurrying across the kitchen floor
and gives chase. The mouse darts between table legs, under chairs, and behind the
refrigerator while the cat skids on the tiles, knocks over a roll of paper towels,
and finally corners the mouse — only for the mouse to slip into a tiny hole in the
wall, leaving the cat staring in disbelief.
"""
user_requirement = \
    """
For a family audience, do not exceed 3 scenes. Each scene should be no more than 5 shots.
Keep the tone lighthearted and comedic.
"""
style = "Cartoon"


async def main():
    pipeline = Idea2VideoPipeline.init_from_config(
        config_path="configs/idea2video.yaml")
    await pipeline(idea=idea, user_requirement=user_requirement, style=style)

if __name__ == "__main__":
    asyncio.run(main())
