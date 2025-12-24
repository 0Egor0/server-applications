let selectedFiles = [];

// Обработчик выбора файлов
document.getElementById('fileInput').addEventListener('change', function(e) {
    selectedFiles = Array.from(e.target.files);
    updateFileInfo();
});

function updateFileInfo() {
    const fileInfo = document.getElementById('fileInfo');
    const processBtn = document.getElementById('processBtn');

    if (selectedFiles.length === 0) {
        fileInfo.style.display = 'none';
        processBtn.disabled = true;
        processBtn.textContent = 'Обработать';
        return;
    }

    fileInfo.style.display = 'block';
    processBtn.disabled = false;

    if (selectedFiles.length === 1) {
        fileInfo.textContent = `Выбран файл: ${selectedFiles[0].name}`;
    } else {
        fileInfo.textContent = `Выбрано файлов: ${selectedFiles.length}`;
    }
}

async function uploadBatch() {
    const errorElement = document.getElementById('error');
    const resultsDiv = document.getElementById('results');
    const resultListDiv = document.getElementById('resultList');
    const spinner = document.getElementById('spinner');
    const processBtn = document.getElementById('processBtn');

    if (selectedFiles.length === 0) {
        showError('Пожалуйста, выберите файлы');
        return;
    }

    // Скрываем предыдущие результаты и ошибки
    resultsDiv.style.display = 'none';
    errorElement.style.display = 'none';

    // Показываем спиннер и блокируем кнопку
    spinner.style.display = 'block';
    processBtn.disabled = true;
    processBtn.textContent = 'Обработка...';

    const formData = new FormData();

    // Добавляем все файлы в FormData
    selectedFiles.forEach(file => {
        formData.append('files', file);
    });

    try {
        const response = await fetch('http://localhost:8000/predict-batch', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            throw new Error('Ошибка сервера');
        }

        const data = await response.json();

        // Имитация задержки для лучшего UX
        setTimeout(() => {
            displayResults(data.results);
            spinner.style.display = 'none';
            processBtn.disabled = false;
            processBtn.textContent = 'Обработать снова';
        }, 500);

    } catch (error) {
        console.error('Error:', error);
        showError('Ошибка подключения к серверу');
        spinner.style.display = 'none';
        processBtn.disabled = false;
        processBtn.textContent = 'Обработать';
    }
}

function displayResults(results) {
    const resultsDiv = document.getElementById('results');
    const resultListDiv = document.getElementById('resultList');

    // Очищаем предыдущие результаты
    resultListDiv.innerHTML = '';

    // Отображаем каждый результат
    results.forEach((result, index) => {
        const div = document.createElement('div');
        div.className = 'result-item';

        div.innerHTML = `
            <div class="result-header">
                <div class="filename">${result.filename}</div>
                <span class="time-badge ${result.time_of_day}">
                    ${getRussianTime(result.time_of_day)}
                </span>
            </div>
        `;

        resultListDiv.appendChild(div);
    });

    // Показываем блок результатов
    resultsDiv.style.display = 'block';
}

function getRussianTime(englishTime) {
    const translations = {
        'morning': 'Утро',
        'day': 'День',
        'evening': 'Вечер',
        'night': 'Ночь'
    };
    return translations[englishTime] || englishTime;
}

function showError(message) {
    const errorElement = document.getElementById('error');
    errorElement.textContent = message;
    errorElement.style.display = 'block';
}