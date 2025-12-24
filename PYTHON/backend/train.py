import numpy as np
from keras.applications import ResNet50
from keras.models import Model
from keras.layers import Dense, GlobalAveragePooling2D
from keras.optimizers import Adam
from keras.utils import to_categorical
from sklearn.model_selection import train_test_split

from data_loader import DataLoader as DL
from preprocess import preprocess_images

# Загружаем данные
loader = DL()
images, labels = loader.load_data()
X = preprocess_images(images)
y = to_categorical(labels, num_classes=4)  # One-hot encoding

# Разделяем на тренировочную и валидационную выборки
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)

# Создаем модель на основе ResNet50
base_model = ResNet50(weights='imagenet', include_top=False, input_shape=(224, 224, 3))

# Замораживаем веса базовой модели
base_model.trainable = False

# Добавляем свои слои
x = base_model.output
x = GlobalAveragePooling2D()(x)
x = Dense(128, activation='relu')(x)
predictions = Dense(4, activation='softmax')(x)  # 4 класса

model = Model(inputs=base_model.input, outputs=predictions)

# Компилируем модель
model.compile(optimizer=Adam(learning_rate=0.001),
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Обучение
history = model.fit(X_train, y_train,
                    batch_size=16,
                    epochs=5,
                    validation_data=(X_val, y_val))

# Сохраняем модель
model.save('models/model.h5')

# Fine-tuning: размораживаем часть слоев и дообучаем
base_model.trainable = True
# Замораживаем первые слои, размораживаем последние
for layer in base_model.layers[:-20]:
    layer.trainable = False

model.compile(optimizer=Adam(learning_rate=0.0001),
              loss='categorical_crossentropy',
              metrics=['accuracy'])

# Дообучение
history_fine = model.fit(X_train, y_train,
                         batch_size=16,
                         epochs=5,
                         validation_data=(X_val, y_val))

# Сохраняем финальную модель
model.save('models/model_final.h5')