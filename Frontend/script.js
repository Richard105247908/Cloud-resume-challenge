const API_URL = '__API_URL__';

async function updateCounter() {
    const counter = document.getElementById('counter');
    try {
        const response = await fetch(API_URL);
        if (!response.ok) throw new Error('Request failed');
        const data = await response.json();
        counter.textContent = data.views;
    } catch (error) {
        console.error(error);
        counter.textContent = 'unavailable';
    }
}

updateCounter();
