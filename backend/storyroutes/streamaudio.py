from fastapi import APIRouter, WebSocket, WebSocketDisconnect
import uuid

from backend.config import settings

router = APIRouter()

@router.websocket("/ws/stream-audio")
async def websocket_stream_audio(websocket: WebSocket):
    await websocket.accept()
    # Each websocket session writes to a unique file
    uid = uuid.uuid4().hex
    raw_path = settings.UPLOAD_DIR / f"stream_{uid}.webm"
    settings.UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    try:
        with open(raw_path, 'wb') as f:
            while True:
                msg = await websocket.receive()
                if 'bytes' in msg:
                    f.write(msg['bytes'])
                elif 'text' in msg:
                    text = msg['text']
                    if text == '__end__':
                        await websocket.send_text('received_end')
                        break
    except WebSocketDisconnect:
        # client closed before sending __end__
        pass
    await websocket.close()