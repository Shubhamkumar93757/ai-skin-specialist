import re

with open("templates/index.html", "r") as f:
    html = f.read()

# Add IDs to the input buttons
html = html.replace('<div class="drop-zone', '<div id="audioBtn" class="drop-zone')
html = html.replace('<div class="bg-white border border-outline-variant rounded-xl p-md flex flex-col items-start gap-xs relative cursor-pointer hover:border-primary transition-colors group">\n<span class="absolute top-sm right-sm text-[10px] font-label-sm text-primary uppercase tracking-widest bg-primary-container/20 px-xs py-0.5 rounded">Required</span>\n<span class="material-symbols-outlined text-primary group-hover:scale-110 transition-transform">photo_camera</span>', '<div id="imageBtn" class="bg-white border border-outline-variant rounded-xl p-md flex flex-col items-start gap-xs relative cursor-pointer hover:border-primary transition-colors group">\n<span class="absolute top-sm right-sm text-[10px] font-label-sm text-primary uppercase tracking-widest bg-primary-container/20 px-xs py-0.5 rounded">Required</span>\n<span class="material-symbols-outlined text-primary group-hover:scale-110 transition-transform">photo_camera</span>')
html = html.replace('<div class="bg-white border border-outline-variant rounded-xl p-md flex flex-col items-start gap-xs relative cursor-pointer hover:border-primary transition-colors group">\n<span class="absolute top-sm right-sm text-[10px] font-label-sm text-secondary uppercase tracking-widest bg-secondary-container/30 px-xs py-0.5 rounded">Optional</span>\n<span class="material-symbols-outlined text-primary group-hover:scale-110 transition-transform">videocam</span>', '<div id="videoBtn" class="bg-white border border-outline-variant rounded-xl p-md flex flex-col items-start gap-xs relative cursor-pointer hover:border-primary transition-colors group">\n<span class="absolute top-sm right-sm text-[10px] font-label-sm text-secondary uppercase tracking-widest bg-secondary-container/30 px-xs py-0.5 rounded">Optional</span>\n<span class="material-symbols-outlined text-primary group-hover:scale-110 transition-transform">videocam</span>')
html = html.replace('<button class="w-full bg-primary', '<button id="analyzeBtn" class="w-full bg-primary')
html = html.replace('<div class="flex-grow min-h-[500px]', '<div id="responseContainer" class="flex-grow min-h-[500px]')

# Add hidden file inputs before the main section closes
hidden_inputs = """
<input type="file" id="imageInput" accept="image/*" style="display: none;">
<input type="file" id="videoInput" accept="video/*" style="display: none;">
"""
html = html.replace('</section>\n<section class="lg:col-span-7 flex flex-col gap-md h-full">', hidden_inputs + '</section>\n<section class="lg:col-span-7 flex flex-col gap-md h-full">')


# Append JS logic
js_logic = """
<script>
    let mediaRecorder;
    let audioChunks = [];
    let audioBlob = null;
    let isRecording = false;

    const audioBtn = document.getElementById('audioBtn');
    const audioText = audioBtn.querySelector('p');
    
    const imageBtn = document.getElementById('imageBtn');
    const imageInput = document.getElementById('imageInput');
    
    const videoBtn = document.getElementById('videoBtn');
    const videoInput = document.getElementById('videoInput');
    
    const analyzeBtn = document.getElementById('analyzeBtn');
    const responseContainer = document.getElementById('responseContainer');

    // 1. Audio Recording
    audioBtn.addEventListener('click', async () => {
        if (!isRecording) {
            // Start recording
            try {
                const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
                mediaRecorder = new MediaRecorder(stream);
                audioChunks = [];
                
                mediaRecorder.ondataavailable = event => {
                    if (event.data.size > 0) audioChunks.push(event.data);
                };
                
                mediaRecorder.onstop = () => {
                    audioBlob = new Blob(audioChunks, { type: 'audio/mp3' });
                    audioText.innerText = "Audio recorded! Tap again to re-record.";
                    audioBtn.classList.remove('bg-red-50');
                    stream.getTracks().forEach(track => track.stop());
                };
                
                mediaRecorder.start();
                isRecording = true;
                audioText.innerText = "Recording... Tap to stop.";
                audioBtn.classList.add('bg-red-50');
                
            } catch (err) {
                alert("Could not access microphone: " + err);
            }
        } else {
            // Stop recording
            mediaRecorder.stop();
            isRecording = false;
        }
    });

    // 2. Image Selection
    imageBtn.addEventListener('click', () => imageInput.click());
    imageInput.addEventListener('change', () => {
        if (imageInput.files.length > 0) {
            imageBtn.querySelector('h4').innerText = "Image Selected: " + imageInput.files[0].name;
            imageBtn.classList.add('border-primary', 'bg-primary-fixed');
        }
    });

    // 3. Video Selection
    videoBtn.addEventListener('click', () => videoInput.click());
    videoInput.addEventListener('change', () => {
        if (videoInput.files.length > 0) {
            videoBtn.querySelector('h4').innerText = "Video Selected: " + videoInput.files[0].name;
            videoBtn.classList.add('border-primary', 'bg-primary-fixed');
        }
    });

    // 4. Submit logic
    analyzeBtn.addEventListener('click', async () => {
        if (!audioBlob) {
            alert("Please record audio first.");
            return;
        }

        const formData = new FormData();
        formData.append("audio", audioBlob, "patient_audio.mp3");
        
        if (imageInput.files.length > 0) {
            formData.append("image", imageInput.files[0]);
        }
        if (videoInput.files.length > 0) {
            formData.append("video", videoInput.files[0]);
        }

        // Show loading state
        analyzeBtn.disabled = true;
        analyzeBtn.innerHTML = `<span class="material-symbols-outlined animate-spin">sync</span> Analyzing...`;
        responseContainer.innerHTML = `
            <div class="flex flex-col items-center justify-center p-xl text-center">
                <span class="material-symbols-outlined text-[64px] text-primary animate-spin" style="font-variation-settings: 'FILL' 0;">sync</span>
                <h3 class="text-headline-lg font-headline-lg text-on-surface mb-sm mt-md">Analyzing your concern...</h3>
                <p class="text-body-lg text-on-surface-variant">The AI Skin Specialist is processing your inputs.</p>
            </div>
        `;

        try {
            const res = await fetch("/api/analyze", {
                method: "POST",
                body: formData
            });
            const data = await res.json();
            
            if (res.ok) {
                // Update UI with response
                responseContainer.innerHTML = `
                    <div class="w-full p-md text-left">
                        <div class="mb-md">
                            <h4 class="text-label-sm font-bold text-primary uppercase tracking-widest mb-xs">Your Transcription</h4>
                            <div class="bg-surface-container p-sm rounded-lg border border-outline-variant text-body-md text-on-surface">
                                "${data.patient_text}"
                            </div>
                        </div>
                        <div class="mb-md">
                            <h4 class="text-label-sm font-bold text-primary uppercase tracking-widest mb-xs">Doctor's Assessment</h4>
                            <div class="bg-primary-fixed p-md rounded-lg border border-primary/20 text-body-lg text-on-surface leading-relaxed">
                                ${data.doctor_text}
                            </div>
                        </div>
                        <div>
                            <h4 class="text-label-sm font-bold text-primary uppercase tracking-widest mb-xs">Doctor's Voice</h4>
                            <audio controls class="w-full mt-2" autoplay>
                                <source src="${data.audio_url}" type="audio/mp3">
                            </audio>
                        </div>
                    </div>
                `;
            } else {
                alert("Error: " + data.error);
                responseContainer.innerHTML = `<div class="text-error">Error processing request. Check console.</div>`;
            }
        } catch (err) {
            alert("Network error: " + err);
            responseContainer.innerHTML = `<div class="text-error">Network error. Check console.</div>`;
        } finally {
            analyzeBtn.disabled = false;
            analyzeBtn.innerHTML = `<span class="material-symbols-outlined">analytics</span> Analyze Concern`;
        }
    });
</script>
"""

# Replace the existing small script at the end
html = re.sub(r'<script>.*?document\.querySelectorAll.*?</script>', js_logic, html, flags=re.DOTALL)

with open("templates/index.html", "w") as f:
    f.write(html)
