const API_BASE_URL = 'http://localhost:8000';

document.addEventListener('DOMContentLoaded', () => {
    const quoteBtn = document.getElementById('get-quote-btn');
    const quoteText = document.getElementById('quote-text');

    quoteBtn.addEventListener('click', async () => {
        quoteBtn.disabled = true;
        quoteBtn.textContent = 'Loading...';
        quoteText.textContent = 'Fetching wisdom...';

        try {
            const response = await fetch(`${API_BASE_URL}/quotes`);

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            quoteText.textContent = `"${data.quote}"`;
        } catch (error) {
            console.error('Error fetching quote:', error);
            quoteText.textContent = 'Failed to fetch quote. Make sure the backend is running!';
        } finally {
            quoteBtn.disabled = false;
            quoteBtn.textContent = 'Get Random Quote';
        }
    });
});
