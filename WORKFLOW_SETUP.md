Export a working Comfy workflow in API format to `workflow_api.json`.

Set:
- PROMPT_NODE_ID: positive CLIPTextEncode node ID (input name `text`)
- IMAGE_NODE_ID: LoadImage node ID (input name `image`); needed for image-to-image workflow
- OUTPUT_NODE_ID: SaveImage node ID

If your graph uses different input names, adjust the matching `set_input` calls in server.py. Test the workflow in Comfy before connecting the app.
