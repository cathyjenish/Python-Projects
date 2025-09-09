class AudiobookConverter {
    constructor() {
        this.currentFile = null;
        this.audioFile = null;
        this.init();
    }

    init() {
        this.bindEvents();
        this.updateUI();
    }

    bindEvents() {
        document.getElementById('upload-form').addEventListener('submit', (e) => this.handleUpload(e));
        document.getElementById('convert').addEventListener('click', () => this.handleConvert());
        document.getElementById('volume').addEventListener('input', (e) => this.updateVolumeDisplay(e));
        document.getElementById('speed').addEventListener('input', (e) => this.updateSpeedDisplay(e));
        document.getElementById('play-btn').addEventListener('click', () => this.handlePlay());
        const audioPlayer = document.getElementById('audio-player');
        audioPlayer.addEventListener('play', () => this.showPlaying());
        audioPlayer.addEventListener('pause', () => this.hidePlaying());
        audioPlayer.addEventListener('ended', () => this.hidePlaying());
    }

    handleUpload(e) {
        e.preventDefault();
        const fileInput = document.getElementById('file');
        const file = fileInput.files[0];

        if (!file) {
            this.showError('Please select a PDF file');
            return;
        }

        if (!file.name.toLowerCase().endsWith('.pdf')) {
            this.showError('Please upload a PDF file');
            return;
        }

        this.showLoading('Uploading file...');
        this.uploadFile(file);
    }

    uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);

        fetch('/upload', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                this.currentFile = data.filename;
                this.showPreview(data);
                this.hideLoading();
            } else {
                throw new Error(data.error);
            }
        })
        .catch(error => {
            this.showError(error.message);
            this.hideLoading();
        });
    }

    handleConvert() {
        if (!this.currentFile) {
            this.showError('Please upload a file first');
            return;
        }

        const volume = document.getElementById('volume').value;
        const speed = document.getElementById('speed').value;

        this.showLoading('Converting to audiobook...');
        
        fetch('/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                filename: this.currentFile,
                volume: volume,
                speed: speed
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                this.audioFile = data.audio_file;
                this.showAudioLink();
                this.hideLoading();
            } else {
                throw new Error(data.error);
            }
        })
        .catch(error => {
            this.showError(error.message);
            this.hideLoading();
        });
    }

    showPreview(data) {
        const previewDiv = document.getElementById('preview');
        previewDiv.innerHTML = `
            <div class="alert alert-success">
                <h5>File Uploaded Successfully!</h5>
                <p><strong>Filename:</strong> ${data.filename}</p>
                <p><strong>Text Length:</strong> ${data.text_length} characters</p>
                <div class="preview-text">
                    <strong>Preview:</strong>
                    <p>${data.text_preview}</p>
                </div>
            </div>
        `;
        
        document.getElementById('controls').style.display = 'block';
    }

    showAudioLink() {
        const audioLinkDiv = document.getElementById('audio-link');
        audioLinkDiv.style.display = 'block';
        document.getElementById('download').href = '/download/' + this.audioFile;
        document.getElementById('audio-player').src = '/audio/' + this.audioFile;
        document.getElementById('audio-visual').style.display = 'block';
    }

    updateVolumeDisplay(e) {
        document.getElementById('volume-value').textContent = e.target.value + '%';
    }

    updateSpeedDisplay(e) {
        document.getElementById('speed-value').textContent = e.target.value + ' wpm';
    }

    showLoading(message) {
        // Create or show loading indicator
        let loadingDiv = document.getElementById('loading');
        if (!loadingDiv) {
            loadingDiv = document.createElement('div');
            loadingDiv.id = 'loading';
            loadingDiv.className = 'alert alert-info';
            loadingDiv.style.position = 'fixed';
            loadingDiv.style.top = '20px';
            loadingDiv.style.right = '20px';
            loadingDiv.style.zIndex = '1000';
            document.body.appendChild(loadingDiv);
        }
        loadingDiv.innerHTML = `<div class="spinner-border spinner-border-sm mr-2"></div> ${message}`;
        loadingDiv.style.display = 'block';
    }

    hideLoading() {
        const loadingDiv = document.getElementById('loading');
        if (loadingDiv) {
            loadingDiv.style.display = 'none';
        }
    }

    showError(message) {
        // Create or show error message
        let errorDiv = document.getElementById('error');
        if (!errorDiv) {
            errorDiv = document.createElement('div');
            errorDiv.id = 'error';
            errorDiv.className = 'alert alert-danger';
            errorDiv.style.position = 'fixed';
            errorDiv.style.top = '20px';
            errorDiv.style.right = '20px';
            errorDiv.style.zIndex = '1000';
            document.body.appendChild(errorDiv);
        }
        errorDiv.innerHTML = message;
        errorDiv.style.display = 'block';
        
        // Auto-hide after 5 seconds
        setTimeout(() => {
            errorDiv.style.display = 'none';
        }, 5000);
    }

    updateUI() {
        // Initial UI setup
        document.getElementById('volume-value').textContent = '50%';
        document.getElementById('speed-value').textContent = '200 wpm';
    }

    handlePlay() {
        const audioPlayer = document.getElementById('audio-player');
        const playBtn = document.getElementById('play-btn');
        if (audioPlayer.paused) {
            audioPlayer.play();
            playBtn.innerHTML = '<i class="fas fa-pause"></i> Pause Audio';
        } else {
            audioPlayer.pause();
            playBtn.innerHTML = '<i class="fas fa-play"></i> Play Audio';
        }
    }

    showPlaying() {
        document.getElementById('playing-animation').style.display = 'block';
        document.getElementById('audio-player').style.display = 'block';
    }

    hidePlaying() {
        document.getElementById('playing-animation').style.display = 'none';
        const playBtn = document.getElementById('play-btn');
        playBtn.innerHTML = '<i class="fas fa-play"></i> Play Audio';
    }
}

// Initialize the application when the page loads
document.addEventListener('DOMContentLoaded', () => {
    new AudiobookConverter();
});
