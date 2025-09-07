# realtime_cli.py
import asyncio, json, websockets, sounddevice as sd, numpy as np

API_TOKEN = "REPLACE_WITH_TEMP_TOKEN"  # or pass via query param
SAMPLE_RATE = 16000
FRAME_MS = 100
SAMPLES_PER_FRAME = int(SAMPLE_RATE * FRAME_MS / 1000)

async def main():
    url = f"wss://streaming.assemblyai.com/v3/ws?sample_rate={SAMPLE_RATE}&token={API_TOKEN}"
    async with websockets.connect(url) as ws:
        print("session open")

        # Reader: transcripts
        async def recv():
            async for msg in ws:
                try:
                    data = json.loads(msg)
                    if data.get("type") == "turn":
                        txt = data.get("formatted_text") or data.get("text")
                        is_final = data.get("is_final", False)
                        print(("FINAL: " if is_final else "PARTIAL: ") + (txt or ""))
                except Exception:
                    pass

        # Mic stream → Int16 bytes → send
        def callback(indata, frames, time, status):
            pcm16 = (indata[:, 0] * 32767).astype(np.int16).tobytes()
            asyncio.run_coroutine_threadsafe(ws.send(pcm16), loop)

        loop = asyncio.get_event_loop()
        recv_task = asyncio.create_task(recv())

        with sd.InputStream(channels=1, samplerate=SAMPLE_RATE, dtype="float32",
                            blocksize=SAMPLES_PER_FRAME, callback=callback):
            await recv_task  # Ctrl+C to stop

asyncio.run(main())
