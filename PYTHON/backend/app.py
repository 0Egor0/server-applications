from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import numpy as np
from keras.models import load_model
from keras.applications.resnet50 import preprocess_input
from typing import List
import io

app = FastAPI()

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Загружаем модель
model = load_model('models/model_final.h5')

classes = ['morning', 'day', 'evening', 'night']


def preprocess_image(img: Image.Image):
    img = img.resize((224, 224))
    img_array = np.array(img)
    img_array = preprocess_input(img_array)
    return np.expand_dims(img_array, axis=0)


@app.post("/predict-batch")
async def predict_batch(files: List[UploadFile] = File(...)):
    results = []

    for file in files:
        try:
            # Читаем содержимое файла
            contents = await file.read()
            img = Image.open(io.BytesIO(contents)).convert('RGB')
            tensor = preprocess_image(img)

            prediction = model.predict(tensor)
            pred_class = np.argmax(prediction, axis=1)[0]

            results.append({
                "filename": file.filename,
                "time_of_day": classes[pred_class],
            })

        except Exception as e:
            # Пропускаем файлы с ошибками
            continue

    return JSONResponse({
        "results": results,
    })


@app.get("/")
async def root():
    return {"message": "Time of Day Detection API"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)