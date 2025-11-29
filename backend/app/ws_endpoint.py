from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from .ws_manager import manager
import json

router = APIRouter()

@router.websocket('/{room_id}')
async def websocket_endpoint(websocket: WebSocket, room_id: str):
    await manager.connect(room_id, websocket)
    try:
        code = await manager.get_or_load_code(room_id)
        await websocket.send_text(json.dumps({'type':'code_state', 'code': code}))
        while True:
            data = await websocket.receive_text()
            try:
                msg = json.loads(data)
            except Exception:
                continue
            if msg.get('type') == 'init':
                code = await manager.get_or_load_code(room_id)
                await websocket.send_text(json.dumps({'type':'code_state', 'code': code}))
                continue
            if msg.get('type') == 'code_update':
                code = msg.get('code','')
                manager.code_state[room_id] = code
                try:
                    await manager.save_code_to_db(room_id, code)
                except Exception:
                    pass
                await manager.broadcast_to_room(room_id, {'type':'code_update','code':code}, sender=websocket)
    except WebSocketDisconnect:
        manager.disconnect(room_id, websocket)
