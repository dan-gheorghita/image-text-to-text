import os
import base64
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def encode_image_to_base64(image_path):
    with open(image_path, 'rb') as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

client = InferenceClient(
    provider="fireworks-ai",
    api_key=os.getenv('HF_API_KEY')
)

# Replace this with your local image path
image_path = r"C:\Users\Dan\Downloads\Python codes\ImageManipulation\zophie.png"
base64_image = encode_image_to_base64(image_path)

completion = client.chat.completions.create(
    model="meta-llama/Llama-4-Scout-17B-16E-Instruct",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Describe this image in one sentence."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}"
                    }
                }
            ]
        }
    ],
)

print(completion.choices[0].message)