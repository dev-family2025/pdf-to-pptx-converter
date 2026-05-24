document.addEventListener('DOMContentLoaded', () => {
    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const fileInfo = document.getElementById('file-info');
    const filenameDisplay = document.getElementById('filename-display');
    const removeFileBtn = document.getElementById('remove-file');
    const convertBtn = document.getElementById('convert-btn');
    
    const uploadContainer = document.getElementById('upload-container');
    const progressContainer = document.getElementById('progress-container');
    const resultContainer = document.getElementById('result-container');
    const errorContainer = document.getElementById('error-container');
    
    const progressBar = document.getElementById('progress-bar');
    const progressPercent = document.getElementById('progress-percent');
    const downloadLink = document.getElementById('download-link');
    const resetBtn = document.getElementById('reset-btn');
    const errorResetBtn = document.getElementById('error-reset-btn');
    const errorMessage = document.getElementById('error-message');

    let selectedFile = null;

    // --- Drag and Drop Logic ---

    dropZone.addEventListener('click', () => fileInput.click());

    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    ['dragleave', 'dragend'].forEach(type => {
        dropZone.addEventListener(type, () => {
            dropZone.classList.remove('dragover');
        });
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        const files = e.dataTransfer.files;
        if (files.length > 0) {
            handleFileSelect(files[0]);
        }
    });

    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFileSelect(e.target.files[0]);
        }
    });

    function handleFileSelect(file) {
        if (file.type !== 'application/pdf') {
            alert('Please select a PDF file.');
            return;
        }
        selectedFile = file;
        filenameDisplay.textContent = file.name;
        fileInfo.classList.remove('hidden');
        convertBtn.disabled = false;
        dropZone.classList.add('hidden');
    }

    removeFileBtn.addEventListener('click', () => {
        selectedFile = null;
        fileInfo.classList.add('hidden');
        convertBtn.disabled = true;
        dropZone.classList.remove('hidden');
        fileInput.value = '';
    });

    // --- Conversion Logic ---

    convertBtn.addEventListener('click', async () => {
        if (!selectedFile) return;

        // Show progress
        uploadContainer.classList.add('hidden');
        progressContainer.classList.remove('hidden');
        
        // Simulate progress for UX
        let progress = 0;
        const interval = setInterval(() => {
            if (progress < 90) {
                progress += Math.random() * 5;
                updateProgress(Math.min(progress, 90));
            }
        }, 300);

        const formData = new FormData();
        formData.append('file', selectedFile);

        try {
            const response = await fetch('/convert', {
                method: 'POST',
                body: formData
            });

            clearInterval(interval);
            const result = await response.json();

            if (response.ok) {
                updateProgress(100);
                setTimeout(() => {
                    progressContainer.classList.add('hidden');
                    resultContainer.classList.remove('hidden');
                    downloadLink.href = result.download_url;
                }, 500);
            } else {
                throw new Error(result.error || 'Conversion failed');
            }
        } catch (err) {
            clearInterval(interval);
            console.error(err);
            progressContainer.classList.add('hidden');
            errorContainer.classList.remove('hidden');
            errorMessage.textContent = err.message;
        }
    });

    function updateProgress(value) {
        const rounded = Math.round(value);
        progressBar.style.width = `${rounded}%`;
        progressPercent.textContent = `${rounded}%`;
    }

    function reset() {
        selectedFile = null;
        fileInput.value = '';
        fileInfo.classList.add('hidden');
        convertBtn.disabled = true;
        dropZone.classList.remove('hidden');
        uploadContainer.classList.remove('hidden');
        progressContainer.classList.add('hidden');
        resultContainer.classList.add('hidden');
        errorContainer.classList.add('hidden');
        updateProgress(0);
    }

    resetBtn.addEventListener('click', reset);
    errorResetBtn.addEventListener('click', reset);
});
