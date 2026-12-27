import asyncio
import json
import websockets

from windows_companion.core.media.media_control import (
    play_pause,
    next_track,
    previous_track,
)


async def handle_client(websocket):
    async for message in websocket:
        try:
            data = json.loads(message)
            action = data.get("action")

            if action == "play_pause":
                result = await play_pause()
            elif action == "next":
                result = await next_track()
            elif action == "previous":
                result = await previous_track()
            else:
                result = "Неизвестная команда"

            response = {"status": "ok", "message": result}

        except Exception as error:
            response = {"status": "error", "message": str(error)}

        await websocket.send(json.dumps(response, ensure_ascii=False))


async def main():
    async with websockets.serve(handle_client, "0.0.0.0", 8765):
        print("PC Music Remote запущен на порту 8765")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())