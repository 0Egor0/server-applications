import os
from pathlib import Path
from PIL import Image
import numpy as np


class DataLoader:
    def __init__(self, data_dir='data', image_size=(224, 224)):
        self.data_dir = Path(data_dir)
        self.image_size = image_size
        self.classes = ['morning', 'day', 'evening', 'night']

    def load_data(self):
        images = []
        labels = []

        print(f"Поиск данных в директории: {self.data_dir}")
        print(f"Существует ли директория: {self.data_dir.exists()}")

        for idx, cls in enumerate(self.classes):
            cls_dir = self.data_dir / cls
            print(f"Проверка директории: {cls_dir}")
            print(f"Существует: {cls_dir.exists()}")

            if not cls_dir.exists():
                print(f"Директория {cls_dir} не найдена, пропускаем")
                continue

            image_files = list(cls_dir.iterdir())
            print(f"Найдено файлов в {cls}: {len(image_files)}")

            for img_file in image_files:
                if img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.bmp']:
                    try:
                        img = Image.open(img_file).convert('RGB')
                        img = img.resize(self.image_size)
                        images.append(img)
                        labels.append(idx)
                        print(f"Успешно загружено: {img_file.name}")
                    except Exception as e:
                        print(f"Ошибка загрузки {img_file}: {e}")
                else:
                    print(f"Пропущен файл (не изображение): {img_file}")

        print(f"Всего загружено изображений: {len(images)}")
        print(f"Меток: {len(labels)}")
        return images, labels