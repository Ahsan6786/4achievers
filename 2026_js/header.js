document.addEventListener('DOMContentLoaded', function () {
    const tabs = document.querySelectorAll(".mega-tab-trigger");
    const panels = document.querySelectorAll(".mega-panel");
    const contentArea = document.getElementById("mega-content-area");

    tabs.forEach(tab => {
        tab.addEventListener("mouseenter", function () {
            const targetId = this.getAttribute("data-target");
            const targetBg = this.getAttribute("data-bg");

            // 1. Reset all tabs to default state
            tabs.forEach(t => {
                t.classList.remove("active", "bg-white", "shadow-sm", "text-blue-600", "text-emerald-600", "text-purple-600", "text-orange-600", "text-pink-600");
                t.classList.add("text-gray-600");
                t.querySelector("svg").classList.add("hidden");
            });

            // 2. Activate current tab
            this.classList.add("active", "bg-white", "shadow-sm");
            this.classList.remove("text-gray-600");

            // Re-apply specific color based on data-bg
            if (targetBg.includes("blue")) this.classList.add("text-blue-600");
            if (targetBg.includes("emerald")) this.classList.add("text-emerald-600");
            if (targetBg.includes("purple")) this.classList.add("text-purple-600");
            if (targetBg.includes("orange")) this.classList.add("text-orange-600");
            if (targetBg.includes("pink")) this.classList.add("text-pink-600");

            this.querySelector("svg").classList.remove("hidden");

            // 3. Switch Background of the content area
            contentArea.className = `w-2/3 p-6 transition-colors duration-300 ${targetBg}`;

            // 4. Show corresponding panel and hide others
            panels.forEach(panel => {
                if (panel.id === targetId) {
                    panel.classList.remove("hidden");
                } else {
                    panel.classList.add("hidden");
                }
            });
        });
    });
});

// --- 2. Mobile Menu Toggling (UPDATED FOR SEO) ---
const mobileTrigger = document.getElementById('mobile-menu-trigger');
const mobileClose = document.getElementById('mobile-menu-close');
const mobileBackdrop = document.getElementById('mobile-backdrop');
const drawer = document.getElementById('mobile-menu-drawer');
const drawerContent = document.getElementById('drawer-content');

function openMobileMenu() {
    drawer.classList.remove('hidden');

    // --- SEO & ACCESSIBILITY FIX START ---
    // Tells Google/Screen Readers the menu is now visible to the user
    drawer.setAttribute('aria-hidden', 'false');
    mobileTrigger.setAttribute('aria-expanded', 'true');
    // --- SEO FIX END ---

    setTimeout(() => {
        drawerContent.classList.remove('-translate-x-full');
    }, 10); // Small delay for transition to trigger
}

function closeMobileMenu() {
    drawerContent.classList.add('-translate-x-full');

    // --- SEO & ACCESSIBILITY FIX START ---
    // Hides the duplicate links from Googlebot immediately upon closing
    drawer.setAttribute('aria-hidden', 'true');
    mobileTrigger.setAttribute('aria-expanded', 'false');
    // --- SEO FIX END ---

    setTimeout(() => {
        drawer.classList.add('hidden');
    }, 300); // Wait for transition to finish
}

mobileTrigger.addEventListener('click', openMobileMenu);
mobileClose.addEventListener('click', closeMobileMenu);
mobileBackdrop.addEventListener('click', closeMobileMenu);