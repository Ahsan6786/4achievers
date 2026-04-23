function toggleReview(id, btn) {
    const content = document.getElementById(id);
    
    if (content.classList.contains('line-clamp-3')) {
        // Expand
        content.classList.remove('line-clamp-3');
        btn.innerText = 'Show less';
    } else {
        // Collapse
        content.classList.add('line-clamp-3');
        btn.innerText = 'Read more';
    }
}