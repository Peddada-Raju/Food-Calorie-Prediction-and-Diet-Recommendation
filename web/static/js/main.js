/**
 * Food Calorie Prediction & Diet Recommendation - Client Scripts
 */

document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('fileInput');
    const dropzone = document.getElementById('dropzone');
    const filePreviewBox = document.getElementById('filePreviewBox');
    const previewImg = document.getElementById('previewImg');
    const previewName = document.getElementById('previewName');
    const previewSize = document.getElementById('previewSize');
    const btnRemoveFile = document.getElementById('btnRemoveFile');
    const submitBtn = document.getElementById('submitBtn');
    const uploadForm = document.getElementById('uploadForm');
    const btnDownloadReport = document.getElementById('btnDownloadReport');

    // Format Bytes helper
    function formatBytes(bytes) {
        if (bytes === 0) return '0 Bytes';
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }

    function handleFile(file) {
        if (!file || !file.type.startsWith('image/')) {
            alert('Please select a valid image file (JPG, PNG, WEBP).');
            return;
        }

        const reader = new FileReader();
        reader.onload = (e) => {
            if (previewImg) previewImg.src = e.target.result;
            if (previewName) previewName.textContent = file.name;
            if (previewSize) previewSize.textContent = formatBytes(file.size);
            
            if (dropzone) dropzone.style.display = 'none';
            if (filePreviewBox) filePreviewBox.style.display = 'flex';
            if (submitBtn) {
                submitBtn.disabled = false;
                submitBtn.innerHTML = '<i class="fa-solid fa-wand-magic-sparkles"></i> Analyze Food Nutrition';
            }
        };
        reader.readAsDataURL(file);
    }

    if (fileInput) {
        fileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files.length > 0) {
                handleFile(e.target.files[0]);
            }
        });
    }

    if (dropzone) {
        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.add('dragover');
            });
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.remove('dragover');
            });
        });

        dropzone.addEventListener('drop', (e) => {
            if (e.dataTransfer.files && e.dataTransfer.files.length > 0) {
                fileInput.files = e.dataTransfer.files;
                handleFile(e.dataTransfer.files[0]);
            }
        });
    }

    if (btnRemoveFile) {
        btnRemoveFile.addEventListener('click', () => {
            if (fileInput) fileInput.value = '';
            if (previewImg) previewImg.src = '';
            if (dropzone) dropzone.style.display = 'block';
            if (filePreviewBox) filePreviewBox.style.display = 'none';
            if (submitBtn) submitBtn.disabled = true;
        });
    }

    if (uploadForm) {
        uploadForm.addEventListener('submit', () => {
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Analyzing Nutrition...';
            }
        });
    }

    // Download analysis report
    if (btnDownloadReport && window.ANALYSIS_DATA) {
        btnDownloadReport.addEventListener('click', () => {
            const originalHtml = btnDownloadReport.innerHTML;
            btnDownloadReport.disabled = true;
            btnDownloadReport.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Generating Report...';

            fetch('/download_results', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Accept': 'application/octet-stream'
                },
                body: JSON.stringify(window.ANALYSIS_DATA)
            })
            .then(res => {
                if (!res.ok) throw new Error('Network error generating report');
                return res.blob();
            })
            .then(blob => {
                const url = window.URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `nutrition_report_${new Date().toISOString().slice(0,10)}_${Date.now()}.txt`;
                document.body.appendChild(a);
                a.click();
                window.URL.revokeObjectURL(url);
                document.body.removeChild(a);

                btnDownloadReport.innerHTML = '<i class="fa-solid fa-check"></i> Report Downloaded!';
                setTimeout(() => {
                    btnDownloadReport.innerHTML = originalHtml;
                    btnDownloadReport.disabled = false;
                }, 2500);
            })
            .catch(err => {
                console.error('Download report error:', err);
                alert('Could not download report. Please try again.');
                btnDownloadReport.innerHTML = originalHtml;
                btnDownloadReport.disabled = false;
            });
        });
    }
});
