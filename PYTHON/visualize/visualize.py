import matplotlib.pyplot as plt
from backend.data_loader import DataLoader as DL

loader = DL()
images, labels = loader.load_data()
classes = loader.classes

plt.figure(figsize=(10,5))
counts = [labels.count(i) for i in range(4)]
plt.bar(classes, counts, color=['orange','skyblue','purple','black'])
plt.title("Распределение данных по времени суток")
plt.show()