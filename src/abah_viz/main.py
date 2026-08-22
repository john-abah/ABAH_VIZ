# -------------------------------------------------------------
# This script implements the scheduling algorithm for the LLM agents, using the Autogen Framework.
# It initializes the coder and verificator agents, and handles user input to trigger the coding and verification process.
# -------------------------------------------------------------

# Import the agent classes and runtime utilities needed to run the workflow.
from .videoAgent import imageClassifier
from autogen_core import (AgentId, SingleThreadedAgentRuntime)
from .datapoint import MyMessageType
import asyncio
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
async def main():
    try:
        runtime = SingleThreadedAgentRuntime()

        # Register the coder and verificator agents with the runtime.
        await imageClassifier.register(runtime, "imageClassifier", lambda: imageClassifier('imageClassifier'))
        runtime.start() 
        # Prompt the user for the task text and send it to the coder agent.
        input_text = input("\n\nDescribe your scenic scene: ")
        print("\n\n")
        file_name = input("\n\nEnter the name of the the video file(Must be atleast 1 minute long): ")
        print("\n\n")
        user_frame = input("\n\nEnter the amount of frames need(keep below 720 for a 30 seconds highlight): ")
        print("\n\n")
        await runtime.send_message(MyMessageType(userPrompt=input_text, userInput=file_name, userFrame=user_frame ), AgentId("imageClassifier", "imageClassifier"))
    except asyncio.exceptions.CancelledError:
        await runtime.stop_when_idle()
        print(f"\n\nThe process has been terminated. Good bye...Cleaning up resources...\n\n")
    except RuntimeError:
        await runtime.stop_when_idle()
        print(f"\n\nThe process has been terminated. Good bye...Cleaning up resources...\n\n")
    except KeyboardInterrupt:
        # Stop the runtime cleanly if the user interrupts the program.
        await runtime.stop_when_idle()
        print(f"\n\nThe process has been terminated. Good bye..Cleaning up resources...\n\n")
    finally:
        print("Cleaning up files...\n")
        frames_dir = os.path.join(BASE_DIR, "frames")
        new_frames_dir = os.path.join(BASE_DIR, "new_frames")
        json_file = os.path.join(BASE_DIR, "scenicscenes.json")
        input_txt = os.path.join(BASE_DIR, "input.txt")

        os.system(f'rm -rf "{frames_dir}" "{new_frames_dir}" "{json_file}" "{input_txt}"')
        # Ensure the runtime is stopped and resources are cleaned up.

def ABAH_VIZ():
    asyncio.run(main())
