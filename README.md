# image-text-to-text.py

This script performs the following:

1. Loads environment variables from a `.env` file to retrieve the Hugging Face API key.  
2. Reads a local image file and encodes it into a base64 string.  
3. Initializes a `huggingface_hub.InferenceClient` using the Fireworks AI provider and the loaded API key.  
4. Sends the base64-encoded image alongside the prompt `"Describe this image in one sentence."` to the `meta-llama/Llama-4-Scout-17B-16E-Instruct` multimodal model.  
5. Prints the model's generated one-sentence description of the image to the console.

It requires a valid `.env` file with `HF_API_KEY` set and an accessible local image path.