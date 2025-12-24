import numpy as np
from keras.applications.resnet50 import preprocess_input


def preprocess_images(images):
    if len(images) == 0:
        raise ValueError("Нет изображений для обработки")

    # Конвертируем PIL изображения в numpy массивы
    images_array = np.array([np.array(img) for img in images])
    print(f"Размер массива изображений: {images_array.shape}")
    print(f"Диапазон значений до предобработки: [{images_array.min()}, {images_array.max()}]")

    # Предобработка для ResNet
    processed_images = preprocess_input(images_array)
    print(f"Диапазон значений после предобработки: [{processed_images.min()}, {processed_images.max()}]")

    return processed_images