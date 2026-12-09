import os, tempfile
from pathlib import Path
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from comfy_sdk import Comfy

load_dotenv()
app = FastAPI(title="AI Photo Studio API")
BASE = Path(__file__).parent

@app.get("/health")
def health():
    return {"ok": True}

@app.post("/generate")
async def generate(prompt: str = Form(...), image: UploadFile | None = File(None)):
    key = os.getenv("COMFY_API_KEY", "").strip()
    workflow_file = BASE / "workflow_api.json"
    if not key or key == "YOUR_COMFY_API_KEY":
        raise HTTPException(503, "Backend admin must configure COMFY_API_KEY.")
    if not workflow_file.exists():
        raise HTTPException(503, "Add a tested API-format workflow as workflow_api.json.")
    prompt = prompt.strip()
    if not 4 <= len(prompt) <= 1800:
        raise HTTPException(400, "Prompt must contain 4–1800 characters.")
    blocked = ["undress", "make nude", "remove clothes", "sexual deepfake", "underage"]
    if any(x in prompt.lower() for x in blocked):
        raise HTTPException(400, "This request is not supported. Use fictional adult, non-explicit prompts.")
    tmp = Path(tempfile.mkdtemp(prefix="aiphoto_"))
    try:
        os.environ["COMFY_BASE_URL"] = os.getenv("COMFY_BASE_URL", "https://cloud.comfy.org")
        client = Comfy(api_key=key)
        wf = client.workflows.from_file(str(workflow_file))
        wf.set_input(os.getenv("PROMPT_NODE_ID", "6"), "text", prompt)
        if image:
            raw = await image.read()
            if len(raw) > int(os.getenv("MAX_UPLOAD_MB", "10")) * 1024 * 1024:
                raise HTTPException(413, "Image is too large.")
            if image.content_type not in ("image/jpeg", "image/png", "image/webp"):
                raise HTTPException(415, "Upload JPG, PNG or WEBP.")
            src = tmp / (Path(image.filename or "input.png").name)
            src.write_bytes(raw)
            asset = client.assets.from_file(str(src))
            wf.set_input(os.getenv("IMAGE_NODE_ID", "10"), "image", asset)
        job = client.run(wf)
        outputs = job.get_outputs(os.getenv("OUTPUT_NODE_ID", "9"))
        if not outputs:
            raise HTTPException(502, "No image output. Check OUTPUT_NODE_ID.")
        out = tmp / "generated.png"
        outputs[0].to_file(str(out))
        return FileResponse(str(out), media_type="image/png", filename="ai_photo.png")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(502, f"Comfy provider error: {str(e)[:300]}")
