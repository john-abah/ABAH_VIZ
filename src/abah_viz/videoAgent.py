#This agent serves to collect a ride sequence and generate a short
# reel of the most interesting parts.
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.ollama import OllamaChatCompletionClient
from autogen_core import (
    RoutedAgent, message_handler, MessageContext, AgentId)
from .datapoint import MyMessageType
from autogen_agentchat.messages import MultiModalMessage
from autogen_core import Image as AGImage
from .agentFunctions import extract_json, add_json, collectFrames, fileCreation, get_frame_count
from autogen_core.model_context import BufferedChatCompletionContext
from PIL import Image
from io import BytesIO
import os
import json
from .videoStitching import stitchvideo
from pathlib import Path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Agent that classifies sampled video frames and creates a highlight reel.
class imageClassifier(RoutedAgent):
    def __init__(self, name: str) -> None:
        # Initialize the base agent and configure the LLM client used for verification.
        super().__init__(name)
        # Describe the capabilities and output format expected from the vision model.
        model_info = {"type": "ollama_chat", 
                      "model": "blaifa/InternVL3_5:4B", 
                      "json_output": True,
                      "vision": True,
                      "function_calling": False}
        # Keep an identifier for this classifier instance.
        self.imageClassifierId = AgentId("imageClassifier", self.id.key)
        # Configure the local Ollama vision model with deterministic generation.
        model_client = OllamaChatCompletionClient(model="blaifa/InternVL3_5:4B", model_info=model_info, options={"num_ctx": 4096, "stream":False, "temperature":0})
        # Delegate image classification while retaining only a short conversation context.
        self._delegate = AssistantAgent(name, model_client=model_client,model_context = BufferedChatCompletionContext(buffer_size=1),
                                        system_message="""### SYSTEM ROLE
You are an objective, user-driven image classification model. Analyze the provided image to classify it as **"scenic"** or **"not scenic"** based strictly on the visual preferences and constraints provided by the user in their prompt. 

## MISSION
Output exclusively a JSON object adhering strictly to this schema:

```json
{
  "is_scenic": "True"/"False",
  "reason": "A single concise sentence justifying the classification based on how the image matches or fails the user's specific scenic criteria."
}
```

## CLASSIFICATION RULES
1. **Prioritize User Criteria**: Always evaluate the image against the specific attributes the user lists (e.g., specific landforms, specific objects to exclude, presence of people, etc.).
2. **Fallback Definition**: If the user provides a vague prompt, fall back to standard scenic definitions (e.g., expansive natural landscapes, urban skylines, open outdoor views) versus non-scenic definitions (e.g., standard indoors, close-ups, everyday objects, portraits).
3. **Strict Output**: Do not include any conversational text, markdown formatting outside of the JSON block, or explanations. Output only the valid JSON.

""")
    
    @message_handler
    async def on_my_message(self, message: MyMessageType, ctx: MessageContext) -> None:
        # Prepare the workspace and extract frames from the submitted video.
        await fileCreation()
        await collectFrames(message.userInput)
        # Process frames until the configured 30-second sample range is complete.
        max_frame=0 
        count=0
        second_30 = int(message.userFrame)
        frames_dir = Path(BASE_DIR) / "frames"
        total_frames = sum(1 for file in frames_dir.glob("BMWScenic*.jpg") if file.is_file())
        while max_frame<=second_30 and count<total_frames:
            # Load the next extracted frame and convert it to a PIL image.
            image_path = os.path.join(BASE_DIR, "frames", f"BMWScenic{count}.jpg")
            with open(image_path, "rb") as f:
                frame = f.read()
            pil_image = Image.open(BytesIO(frame))
            # Send the prompt and frame to the multimodal classifier.
            checkImage = [MultiModalMessage(content=[message.userPrompt,AGImage(pil_image)], source="User")]
            response = await self._delegate.on_messages(
            checkImage, ctx.cancellation_token
            )
            # Extract the model's textual response and parse its JSON payload.
            response = response.chat_message.content
            extracted_json = await extract_json(response)
            if extracted_json is not None:
                # Add the source frame number before storing the classification.
                load_json = json.loads(extracted_json)
                fileNumber = {"file Number": count}
                load_json.update(fileNumber)
                await add_json("scenicscenes.json",load_json)
                print(json.dumps(load_json))
            # Refresh the number of available frames and advance to the next frame.
            max_frame = await get_frame_count()
            print(f"\n\nScenic Images Count: {max_frame}\n\n")
            count+=1
        # Assemble the selected scenes into the final video reel.
        await stitchvideo()
        ctx.cancellation_token.cancel()