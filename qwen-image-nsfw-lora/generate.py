import sys, shutil
from gradio_client import Client

prompt = sys.argv[1]
out = sys.argv[2]
size = sys.argv[3] if len(sys.argv) > 3 else "Portrait 768x1344"

client = Client("sexybaron69/nsfw-lora-qwen-image-2-1-demo", httpx_kwargs={"timeout": 300})
result = client.predict(
    prompt=prompt,
    adult_ok=True,
    strength=1.0,
    steps=30,
    size=size,
    seed=-1,
    api_name="/generate",
)
print("RESULT:", result)
path = result[0] if isinstance(result, (list, tuple)) else result
shutil.copy(path, out)
print("SAVED:", out)
