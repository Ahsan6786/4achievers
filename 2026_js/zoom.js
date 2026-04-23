// --- ZOOM MODAL FUNCTIONS ---

// 1. Open Modal
function openZoomModal() {
    const modal = document.getElementById('zoom_modal');
    const panel = document.getElementById('zoom_panel');
    const backdrop = document.getElementById('zoom_backdrop');
    
    // Reset View (Show Form, Hide Success)
    document.getElementById('zoom_form').classList.remove('hidden');
    document.getElementById('zoom_success').classList.add('hidden');
    document.getElementById('zoom_success').classList.remove('flex');

    modal.classList.remove('hidden');
    setTimeout(() => {
        backdrop.classList.remove('opacity-0');
        panel.classList.remove('opacity-0', 'scale-95');
        panel.classList.add('opacity-100', 'scale-100');
    }, 10);
}

// 2. Close Modal
function closeZoomModal() {
    const modal = document.getElementById('zoom_modal');
    const panel = document.getElementById('zoom_panel');
    const backdrop = document.getElementById('zoom_backdrop');

    backdrop.classList.add('opacity-0');
    panel.classList.remove('opacity-100', 'scale-100');
    panel.classList.add('opacity-0', 'scale-95');
    
    setTimeout(() => {
        modal.classList.add('hidden');
    }, 300);
}

// 3. Handle Submit
async function handleZoomSubmit(e) {
    e.preventDefault();

    const btn = document.getElementById('zoom_submit_btn');
    const form = document.getElementById('zoom_form');
    const successDiv = document.getElementById('zoom_success');
    const originalBtnText = btn.innerHTML;

    // Loading State
    btn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Scheduling...';
    btn.disabled = true;

    // Gather Data (Unique Zoom IDs)
    const name = document.getElementById('zoom_fullname').value;
    const phone = document.getElementById('zoom_mobile').value;
    const email = document.getElementById('zoom_email').value;
    const topic = document.getElementById('zoom_topic').value;
    const role = document.querySelector('input[name="zoom_role"]:checked').value;
    const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute('content');

    // Validation
    if(!name || !phone || !email) {
        alert("Please fill in all mandatory fields.");
        btn.innerHTML = originalBtnText;
        btn.disabled = false;
        return;
    }

    // Prepare Payload
    const payload = {
        name: name,
        phone: phone,
        email: email,
        topic: topic,
        role: role,
        _token: csrfToken
    };

    try {
        const response = await fetch('/book-zoom', { // Route defined below
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRF-TOKEN': csrfToken,
                'Accept': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if(result.status) {
            // SUCCESS: Swap Views
            form.classList.add('hidden');
            successDiv.classList.remove('hidden');
            successDiv.classList.add('flex');
            form.reset();
            const newTab = window.open("", "_blank");

            setTimeout(() => {
                newTab.location.href = "https://us04web.zoom.us/j/73921915459?pwd=T63fYwNb8mEuxJnShRTqscgAHnZl7f.1";
            }, 1000);
        } else {
            alert("Error: " + (result.message || "Something went wrong"));
        }

    } catch (error) {
        console.error("Zoom Form Error:", error);
        alert("Connection error. Please try again.");
    } finally {
        btn.innerHTML = originalBtnText;
        btn.disabled = false;
    }
}