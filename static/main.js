// Welcome alert on first visit
window.addEventListener('load', () => {
    if (!sessionStorage.getItem('visited')) {
        alert('Welcome to SkillSwap! Ready to share and learn new skills?');
        sessionStorage.setItem('visited', 'true');
    }
});

// Toggle skill details (for future use)
function toggleDetails(id) {
    const element = document.getElementById(id);
    if (element.style.display === 'none') {
        element.style.display = 'block';
    } else {
        element.style.display = 'none';
    }
}

// Example: Add event listener to match cards (future enhancement)
document.addEventListener('DOMContentLoaded', () => {
    const cards = document.querySelectorAll('.match-card');
    cards.forEach(card => {
        card.addEventListener('click', () => {
            card.classList.toggle('highlight');
        });
    });
});

// Optional: Dark mode toggle (future-ready)
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
}