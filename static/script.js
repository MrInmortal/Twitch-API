document.addEventListener('DOMContentLoaded', function() {
    const questionForm = document.getElementById('questionForm');
    const questionInput = document.getElementById('question');
    const responseArea = document.getElementById('responseArea');
    const responseText = document.getElementById('responseText');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const errorArea = document.getElementById('errorArea');
    const errorText = document.getElementById('errorText');
    const exampleQuestions = document.querySelectorAll('.example-question');

    // Hide all result areas
    function hideAllResults() {
        responseArea.classList.add('d-none');
        errorArea.classList.add('d-none');
        loadingIndicator.classList.add('d-none');
    }

    // Show loading state
    function showLoading() {
        hideAllResults();
        loadingIndicator.classList.remove('d-none');
    }

    // Show response
    function showResponse(response) {
        hideAllResults();
        responseText.textContent = response;
        responseArea.classList.remove('d-none');
    }

    // Show error
    function showError(error) {
        hideAllResults();
        errorText.textContent = error;
        errorArea.classList.remove('d-none');
    }

    // Handle form submission
    questionForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const question = questionInput.value.trim();
        if (!question) {
            showError('Please enter a question');
            return;
        }

        showLoading();

        try {
            const response = await fetch('/api/ask', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ question: question })
            });

            const data = await response.json();

            if (response.ok && data.status === 'success') {
                showResponse(data.response);
            } else {
                showError(data.message || data.error || 'An error occurred');
            }
        } catch (error) {
            console.error('Error:', error);
            showError('Network error. Please check your connection and try again.');
        }
    });

    // Handle example questions
    exampleQuestions.forEach(button => {
        button.addEventListener('click', function() {
            questionInput.value = this.textContent;
            questionInput.focus();
        });
    });

    // Focus on input when page loads
    questionInput.focus();

    // Add enter key support for better UX
    questionInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            questionForm.dispatchEvent(new Event('submit'));
        }
    });

    // Test API health on page load
    fetch('/api/health')
        .then(response => response.json())
        .then(data => {
            console.log('API Health Check:', data);
        })
        .catch(error => {
            console.warn('API Health Check failed:', error);
        });
});
