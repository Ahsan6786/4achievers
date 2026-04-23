document.addEventListener('DOMContentLoaded', () => {
    // Select all accordion items
    const items = document.querySelectorAll('.accordion-item');

    items.forEach(item => {
        const header = item.querySelector('.accordion-header');

        // Safety Check: If an item has no header, skip it to prevent errors
        if (!header) return;

        header.addEventListener('click', () => {
            // Check if the clicked item is already open
            const isOpen = item.classList.contains('active');

            // ------------------------------------------------
            // 1. RESET ALL ITEMS (Close everything first)
            // ------------------------------------------------
            items.forEach(otherItem => {
                // Remove Active Class
                otherItem.classList.remove('active');

                // Collapse Content (With Safety Check)
                const otherContent = otherItem.querySelector('.accordion-content');
                if (otherContent) {
                    otherContent.style.maxHeight = '0px';
                    otherContent.style.opacity = '0';
                }

                // Reset Header Styling
                const otherHeader = otherItem.querySelector('.accordion-header');
                if (otherHeader) {
                    otherHeader.classList.remove('bg-slate-50', 'border-blue-600');
                    otherHeader.classList.add('border-transparent');
                }

                // Reset Icon Rotation
                const otherIcon = otherItem.querySelector('.accordion-icon');
                if (otherIcon) otherIcon.style.transform = 'rotate(0deg)';

                // Reset Badge Color
                const otherBadge = otherItem.querySelector('.number-badge');
                if (otherBadge) {
                    otherBadge.classList.remove('bg-blue-100', 'text-blue-600');
                    otherBadge.classList.add('bg-slate-100', 'text-slate-500');
                }
            });

            // ------------------------------------------------
            // 2. OPEN CLICKED ITEM (If it wasn't open before)
            // ------------------------------------------------
            if (!isOpen) {
                item.classList.add('active');

                // Expand Content (With Safety Check)
                const content = item.querySelector('.accordion-content');
                if (content) {
                    content.style.maxHeight = content.scrollHeight + "px";
                    content.style.opacity = '1';
                }

                // Active Header Styling
                header.classList.remove('border-transparent');
                header.classList.add('bg-slate-50', 'border-blue-600');

                // Rotate Icon
                const icon = item.querySelector('.accordion-icon');
                if (icon) icon.style.transform = 'rotate(180deg)';

                // Active Badge Color
                const badge = item.querySelector('.number-badge');
                if (badge) {
                    badge.classList.remove('bg-slate-100', 'text-slate-500');
                    badge.classList.add('bg-blue-100', 'text-blue-600');
                }
            }
        });
    });
});