// LIGHTBOX LOGIC

const lightboxModal = document.getElementById('lightbox-modal');
const lightboxImg = document.getElementById('lightbox-img');
const lightboxCaption = document.getElementById('lightbox-caption');

function openLightbox(imageSrc, captionText) {
    // 1. Set Image and Caption
    lightboxImg.src = imageSrc;
    lightboxCaption.innerText = captionText;

    // 2. Show Modal
    lightboxModal.classList.remove('hidden');

    // 3. Small timeout to allow 'display:flex' to apply before adding opacity for fade-in
    setTimeout(() => {
        lightboxModal.classList.remove('opacity-0');
    }, 10);

    // 4. Disable Background Scroll
    document.body.style.overflow = 'hidden';
}

function closeLightbox() {
    // 1. Fade Out
    lightboxModal.classList.add('opacity-0');

    // 2. Hide Modal after transition
    setTimeout(() => {
        lightboxModal.classList.add('hidden');
        lightboxImg.src = ''; // Clear src to prevent flicker on next open
    }, 300);

    // 3. Enable Background Scroll
    document.body.style.overflow = 'auto';
}

// Close on Escape Key
document.addEventListener('keydown', function (event) {
    if (event.key === "Escape") {
        closeLightbox();
    }
});