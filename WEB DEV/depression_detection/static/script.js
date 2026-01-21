// DOM Elements
const textInput = document.getElementById('textInput');
const analyzeBtn = document.getElementById('analyzeBtn');
const clearBtn = document.getElementById('clearBtn');
const charCount = document.getElementById('charCount');
const loadingSpinner = document.getElementById('loadingSpinner');
const resultsContainer = document.getElementById('resultsContainer');
const errorContainer = document.getElementById('errorContainer');
const errorMessage = document.getElementById('errorMessage');

// Load initial stats
document.addEventListener('DOMContentLoaded', function() {
    loadStats();
    setupEventListeners();
});

function setupEventListeners() {
    // Character count
    textInput.addEventListener('input', function() {
        charCount.textContent = this.value.length;
        if (this.value.length > 5000) {
            this.value = this.value.substring(0, 5000);
            charCount.textContent = '5000';
        }
    });

    // Analyze button
    analyzeBtn.addEventListener('click', analyzeText);
    
    // Clear button
    clearBtn.addEventListener('click', clearInput);

    // Enter key to analyze (Ctrl+Enter)
    textInput.addEventListener('keydown', function(e) {
        if (e.ctrlKey && e.key === 'Enter') {
            analyzeText();
        }
    });

    // Smooth scrolling for navigation
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

function clearInput() {
    textInput.value = '';
    charCount.textContent = '0';
    resultsContainer.style.display = 'none';
    errorContainer.style.display = 'none';
}

function analyzeText() {
    const text = textInput.value.trim();

    if (!text) {
        showError('Please enter some text to analyze.');
        return;
    }

    if (text.length < 10) {
        showError('Please enter at least 10 characters for better analysis.');
        return;
    }

    // Show loading state
    loadingSpinner.style.display = 'block';
    resultsContainer.style.display = 'none';
    errorContainer.style.display = 'none';
    analyzeBtn.disabled = true;

    // Send request to backend
    fetch('/api/detect', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text: text })
    })
    .then(response => response.json())
    .then(data => {
        loadingSpinner.style.display = 'none';
        
        if (data.success) {
            displayResults(data);
        } else {
            showError(data.error || 'An error occurred during analysis.');
        }
    })
    .catch(error => {
        loadingSpinner.style.display = 'none';
        showError('Network error: ' + error.message);
    })
    .finally(() => {
        analyzeBtn.disabled = false;
    });
}

function displayResults(data) {
    const probability = data.probability * 100;
    const prediction = data.prediction;
    const advice = data.advice;

    // Update result badge
    const resultBadge = document.getElementById('resultBadge');
    resultBadge.textContent = prediction === 1 ? 'DEPRESSION RISK DETECTED' : 'LOW RISK';
    resultBadge.className = prediction === 1 ? 'result-badge badge-negative' : 'result-badge badge-positive';

    // Update gauge
    updateGauge(probability);

    // Update probability text
    const probabilityText = document.getElementById('probabilityText');
    if (prediction === 1) {
        probabilityText.innerHTML = `
            <strong>Risk Level: ${probability.toFixed(1)}%</strong><br>
            <span style="color: #991b1b;">This analysis suggests signs that may indicate depression. 
            Please consult a mental health professional for proper evaluation.</span>
        `;
    } else {
        probabilityText.innerHTML = `
            <strong>Risk Level: ${probability.toFixed(1)}%</strong><br>
            <span style="color: #065f46;">This analysis shows low depression indicators. 
            Continue maintaining your mental health through self-care and support.</span>
        `;
    }

    // Update advice
    document.getElementById('adviceText').textContent = advice;

    // Show results
    resultsContainer.style.display = 'block';
    errorContainer.style.display = 'none';

    // Scroll to results
    setTimeout(() => {
        resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }, 100);
}

function updateGauge(percentage) {
    const gaugeFill = document.getElementById('gaugeFill');
    const gaugePercent = document.getElementById('gaugePercent');
    
    // Calculate stroke dash offset (circumference = 2 * π * r = 2 * π * 90 ≈ 565)
    const radius = 90;
    const circumference = 2 * Math.PI * radius;
    const strokeDashoffset = circumference - (percentage / 100) * circumference;
    
    // Update gauge
    gaugeFill.style.strokeDashoffset = strokeDashoffset;
    gaugePercent.textContent = Math.round(percentage) + '%';

    // Add gradient color based on percentage
    const svg = document.querySelector('.circular-gauge');
    let gradient = document.querySelector('#gaugeGradient');
    
    if (!gradient) {
        const defs = document.createElementNS('http://www.w3.org/2000/svg', 'defs');
        gradient = document.createElementNS('http://www.w3.org/2000/svg', 'linearGradient');
        gradient.setAttribute('id', 'gaugeGradient');
        defs.appendChild(gradient);
        svg.insertBefore(defs, svg.firstChild);
    }

    // Change color based on risk level
    let startColor, endColor;
    if (percentage < 33) {
        startColor = '#10b981';
        endColor = '#059669';
    } else if (percentage < 66) {
        startColor = '#f59e0b';
        endColor = '#d97706';
    } else {
        startColor = '#ef4444';
        endColor = '#dc2626';
    }

    gradient.innerHTML = `
        <stop offset="0%" style="stop-color:${startColor};stop-opacity:1" />
        <stop offset="100%" style="stop-color:${endColor};stop-opacity:1" />
    `;
}

function showError(message) {
    errorMessage.textContent = message;
    errorContainer.style.display = 'block';
    resultsContainer.style.display = 'none';
    loadingSpinner.style.display = 'none';
}

function loadStats() {
    fetch('/api/stats')
    .then(response => response.json())
    .then(data => {
        document.getElementById('totalSamples').textContent = formatNumber(data.total_samples);
        document.getElementById('depressedCount').textContent = formatNumber(data.depressed);
        document.getElementById('accuracyRate').textContent = data.depressed_percent.toFixed(0) + '%';
    })
    .catch(error => {
        console.error('Error loading stats:', error);
    });
}

function formatNumber(num) {
    if (num >= 1000000) {
        return (num / 1000000).toFixed(1) + 'M';
    } else if (num >= 1000) {
        return (num / 1000).toFixed(1) + 'K';
    }
    return num.toString();
}

// Add some interactive elements
document.querySelectorAll('.resource-card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-5px)';
    });
    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
    });
});
