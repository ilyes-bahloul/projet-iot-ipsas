function autoRefresh() {
    const currentPath = window.location.pathname;
    
    if (currentPath === '/local') {
        fetch('/api/local')
            .then(response => response.json())
            .then(data => {})
            .catch(error => {});
    } else if (currentPath === '/firebase') {
        fetch('/api/firebase')
            .then(response => response.json())
            .then(data => {})
            .catch(error => {});
    }
}

setInterval(autoRefresh, 30000);

document.addEventListener('DOMContentLoaded', function() {
    const cards = document.querySelectorAll('.hero-card, .feature-item, .stat-card');
    cards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        setTimeout(() => {
            card.style.transition = 'opacity 0.5s, transform 0.5s';
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
        }, index * 100);
    });
});

