from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health():
    return {"status": "ok"}

@app.get("/recommend")
async def recommend(user_id: int, k: int = 5):
    # Placeholder recommendations
    return {"user_id": user_id, "recommendations": [f"Product {i}" for i in range(1, k+1)]}

@app.websocket("/ws/{user_id}")
async def ws_endpoint(websocket: WebSocket, user_id: int):
    await websocket.accept()
    await websocket.send_json({"msg": f"Live recommendations for user {user_id}"})
    # Keeps connection open
    while True:
        try:
            data = await websocket.receive_text()
            await websocket.send_json({"echo": data})
        except:
            break
