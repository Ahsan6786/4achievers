// --- DOM Elements ---
const modal = document.getElementById('bookingModal');
const modalPanel = document.getElementById('modalPanel');
const backdrop = document.getElementById('modalBackdrop');
const titleEl = document.getElementById('dynamicTitle');
const submitBtn = document.getElementById('submitBtn');

// --- Field Containers ---
const fieldsDemo = document.getElementById('fields-demo');
const fieldsProfessional = document.getElementById('fields-professional');
const fieldsAi = document.getElementById('fields-ai');

// 1. OPEN MODAL LOGIC (With Reset View)
function openModal(categoryType) {
    
    // --- RESET VIEW LOGIC ---
    // Ensure the Form is visible and Success Message is hidden every time we open
    const form = document.getElementById('leadForm');
    const successMsg = document.getElementById('modalSuccessState');
    
    if(form) form.classList.remove('hidden');
    if(successMsg) {
        successMsg.classList.add('hidden');
        successMsg.classList.remove('flex'); // Remove flex to hide completely
    }
    // ------------------------

    // Select the correct Radio Button
    if (categoryType) {
        const radioToSelect = document.querySelector(`input[name="category"][value="${categoryType}"]`);
        if (radioToSelect) radioToSelect.checked = true;
    }

    // Refresh dynamic fields based on selection
    if(typeof updateFormState === "function") {
        updateFormState(); 
    }

    // Show Modal Animation
    modal.classList.remove('hidden');
    setTimeout(() => {
        backdrop.classList.remove('opacity-0');
        modalPanel.classList.remove('opacity-0', 'scale-95');
        modalPanel.classList.add('opacity-100', 'scale-100');
    }, 10);
}

// 2. CLOSE MODAL LOGIC
function closeModal() {
    backdrop.classList.add('opacity-0');
    modalPanel.classList.remove('opacity-100', 'scale-100');
    modalPanel.classList.add('opacity-0', 'scale-95');
    
    setTimeout(() => {
        modal.classList.add('hidden');
    }, 300);
}

// 3. DYNAMIC FORM STATE LOGIC
function updateFormState() {
    const selectedCategory = document.querySelector('input[name="category"]:checked').value;

    // Hide all
    fieldsDemo.classList.add('hidden');
    fieldsProfessional.classList.add('hidden');
    fieldsAi.classList.add('hidden');
    
    // Reset Animations
    fieldsDemo.classList.remove('fade-enter');
    fieldsProfessional.classList.remove('fade-enter');
    fieldsAi.classList.remove('fade-enter');

    // Switch Logic
    if (selectedCategory === 'demo') {
        titleEl.textContent = 'Book a Demo Class';
        submitBtn.innerHTML = 'Book My Demo <i class="fa-solid fa-paper-plane text-sm"></i>';
        submitBtn.className = "w-full py-4 px-6 rounded-xl bg-blue-600 hover:bg-blue-700 text-white font-bold text-lg shadow-xl shadow-blue-600/20 transition-all flex items-center justify-center gap-2";
        
        fieldsDemo.classList.remove('hidden');
        void fieldsDemo.offsetWidth; 
        fieldsDemo.classList.add('fade-enter');
    } 
    else if (selectedCategory === 'professional') {
        titleEl.textContent = 'Professional Specials';
        submitBtn.innerHTML = 'Request Details <i class="fa-solid fa-file-invoice text-sm"></i>';
        submitBtn.className = "w-full py-4 px-6 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-lg shadow-xl shadow-indigo-600/20 transition-all flex items-center justify-center gap-2";

        fieldsProfessional.classList.remove('hidden');
        void fieldsProfessional.offsetWidth; 
        fieldsProfessional.classList.add('fade-enter');
    } 
    else if (selectedCategory === 'ai') {
        titleEl.textContent = 'Become AI Ready';
        submitBtn.innerHTML = 'Start My AI Journey <i class="fa-solid fa-rocket text-sm"></i>';
        submitBtn.className = "w-full py-4 px-6 rounded-xl bg-fuchsia-600 hover:bg-fuchsia-700 text-white font-bold text-lg shadow-xl shadow-fuchsia-600/20 transition-all flex items-center justify-center gap-2";

        fieldsAi.classList.remove('hidden');
        void fieldsAi.offsetWidth;
        fieldsAi.classList.add('fade-enter');
    }
}

async function handleFormSubmit(e) {
    e.preventDefault();
    
    // --- 1. Get DOM Elements ---
    const btn = document.getElementById('submitBtn');
    const form = document.getElementById('leadForm');
    
    // TARGETING YOUR SUCCESS HTML HERE:
    const successMsg = document.getElementById('modalSuccessState'); 
    
    const originalText = btn.innerHTML;
    
    // --- 2. Visual Loading State ---
    btn.innerHTML = '<i class="fa-solid fa-circle-notch fa-spin"></i> Processing...';
    btn.disabled = true;

    // --- 3. Gather Data ---
    const phoneInput = document.getElementById('modal_mobile_input');
    const emailInput = document.getElementById('modal_email_input');
    const nameInput = document.querySelector('input[placeholder="Enter your full name"]');
    const messageInput = document.querySelector('textarea');
    const categoryInput = document.querySelector('input[name="category"]:checked');

    // Safe Value Extraction
    const fullNameVal = nameInput ? nameInput.value : '';
    const phoneVal = phoneInput ? phoneInput.value : '';
    const emailVal = emailInput ? emailInput.value : '';
    const messageVal = messageInput ? messageInput.value : '';
    const categoryVal = categoryInput ? categoryInput.value : 'demo';
    const csrfToken = document.querySelector('meta[name="csrf-token"]')?.getAttribute('content');

    // --- 4. Client Validation ---
    if (!phoneVal || !emailVal || !fullNameVal) {
        alert("Please fill in Name, Phone, and Email."); // Keep this for ERRORS only
        btn.innerHTML = originalText;
        btn.disabled = false;
        return;
    }

    // --- 5. Construct Payload ---
    let payload = {
        full_name: fullNameVal,
        phone: phoneVal,
        email: emailVal,
        message: messageVal,
        category: categoryVal,
        _token: csrfToken
    };

    // --- 6. Add Dynamic Fields ---
    if (categoryVal === 'demo') {
        const demoInputs = document.querySelectorAll('#fields-demo select');
        if(demoInputs.length >= 3) {
            payload.demo_course = demoInputs[0].value;
            payload.demo_mode = demoInputs[1].value;
            payload.demo_slot = demoInputs[2].value;
        }
    } 
    else if (categoryVal === 'professional') {
        const profInputs = document.querySelectorAll('#fields-professional input[type="text"], #fields-professional select');
        payload.prof_current = profInputs[0] ? profInputs[0].value : ''; 
        payload.prof_exp = profInputs[1] ? profInputs[1].value : ''; 
        
        const checkedGoals = [];
        document.querySelectorAll('#fields-professional input[type="checkbox"]:checked').forEach(cb => {
            checkedGoals.push(cb.parentElement.textContent.trim());
        });
        payload.prof_goal = checkedGoals.join(', ');
    } 
    else if (categoryVal === 'ai') {
        const levelInput = document.querySelector('input[name="ai_level"]:checked');
        const goalInput = document.querySelector('#fields-ai select');
        payload.ai_level = levelInput ? levelInput.parentElement.textContent.trim() : 'Not Selected';
        payload.ai_goal = goalInput ? goalInput.value : '';
    }

    // --- 7. Send to Backend ---
    try {
        const response = await fetch('/special-forms', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRF-TOKEN': csrfToken,
                'Accept': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const result = await response.json();

        if (result.status) {
            // ============================================================
            // SUCCESS LOGIC: NO ALERTS HERE
            // ============================================================
            
            // 1. Hide the Form Input Area
            if(form) form.classList.add('hidden');
            
            // 2. Show the Success Message Block
            if(successMsg) {
                successMsg.classList.remove('hidden'); 
                successMsg.classList.add('flex'); // Forces flex layout for your centered content
            }

            // 3. Reset form data
            if(form) form.reset(); 

        } else {
            // BACKEND ERROR: Only alert if it FAILED
            alert("Error: " + (result.message || "Unknown error occurred"));
        }

    } catch (error) {
        console.error('Network Error:', error);
        alert("Connection error. Please try again.");
    } finally {
        // Reset Button State
        btn.innerHTML = originalText;
        btn.disabled = false;
    }
}