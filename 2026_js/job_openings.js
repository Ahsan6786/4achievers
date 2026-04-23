// Function to handle Job Applications
    function applyForJob(jobTitle) {
        // 1. reuse the existing openLeadForm
        // We pass a custom string: "Apply: [Job Name]"
        openLeadForm(`Apply for ${jobTitle}`);

        // Optional: If you want to auto-fill a message in the textarea
        const messageBox = document.querySelector('#modalForm textarea');
        // Check if textarea exists in your modal (if you added one)
        if (messageBox) {
            messageBox.value = `I am interested in the ${jobTitle} position.`;
        }
    }
