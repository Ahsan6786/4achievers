function openModal(title) {
    document.getElementById('modalTitle').innerText = title;
    document.getElementById('courseSubject').value = title;
    document.getElementById('leadModal').classList.remove('hidden');
    document.getElementById('leadModal').classList.add('flex');
    resetSteps(); // Ensure it starts at Step 1
}

function closeModal() {
    document.getElementById('leadModal').classList.add('hidden');
    document.getElementById('leadModal').classList.remove('flex');
}

// Toggle to OTP Step
function sendOTP() {
    const phone = document.getElementById('userPhone').value;
    if(phone.length === 10) {
        document.getElementById('displayPhone').innerText = "+91 " + phone;
        document.getElementById('formStep').classList.add('hidden');
        document.getElementById('otpStep').classList.remove('hidden');
        
        // Auto-focus first OTP field
        document.querySelector('.otp-input').focus();
        console.log("OTP Sent to:", phone); // Add your API call here
    } else {
        alert("Please enter a valid 10-digit phone number.");
    }
}

// Reset back to Step 1
function resetSteps() {
    document.getElementById('formStep').classList.remove('hidden');
    document.getElementById('otpStep').classList.add('hidden');
    document.getElementById('leadForm').reset();
}

// Handle final submission
function verifyAndSubmit() {
    // Collect OTP digits
    const otp = Array.from(document.querySelectorAll('.otp-input')).map(input => input.value).join('');
    
    if(otp.length === 4) {
        alert("OTP Verified Successfully! Submitting your enrollment for " + document.getElementById('courseSubject').value);
        closeModal();
        // Perform final AJAX submission here
    } else {
        alert("Please enter the complete 4-digit code.");
    }
}

// Auto-tab for OTP inputs
document.querySelectorAll('.otp-input').forEach((input, idx) => {
    input.addEventListener('input', (e) => {
        if (e.target.value.length === 1 && idx < 3) {
            document.querySelectorAll('.otp-input')[idx + 1].focus();
        }
    });
});