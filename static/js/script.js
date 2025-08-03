// Google Sign-In Configuration
function handleCredentialResponse(response) {
    fetch('/auth/google', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            credential: response.credential
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            location.reload();
        } else {
            alert('登录失败，请重试');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('登录过程中出现错误');
    });
}

// Logout Function
function logout() {
    fetch('/logout', {
        method: 'POST'
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            location.reload();
        }
    })
    .catch(error => {
        console.error('Error:', error);
    });
}

// Generate Fortune Function
function generateFortune(event) {
    event.preventDefault();
    
    const submitBtn = document.getElementById('submitBtn');
    const btnText = document.getElementById('btnText');
    const form = event.target;
    
    // Get form data
    const formData = new FormData(form);
    const data = {
        name: formData.get('name'),
        birthdate: formData.get('birthdate'),
        question: formData.get('question') || '综合运势'
    };
    
    // Validate required fields
    if (!data.name || !data.birthdate) {
        alert('请填写姓名和出生日期');
        return;
    }
    
    // Update button state
    submitBtn.disabled = true;
    btnText.textContent = '算卦中...';
    submitBtn.classList.add('loading');
    
    // Send request
    fetch('/generate_fortune', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // Show result
            displayFortune(data.fortune);
            // Update remaining uses
            updateUsageCounter(data.remaining_uses);
        } else {
            alert(data.error || '算卦失败，请重试');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        alert('网络错误，请重试');
    })
    .finally(() => {
        // Reset button state
        submitBtn.disabled = false;
        btnText.textContent = '开始算卦';
        submitBtn.classList.remove('loading');
    });
}

// Display Fortune Result
function displayFortune(fortune) {
    const fortuneResult = document.getElementById('fortuneResult');
    const fortuneContent = document.getElementById('fortuneContent');
    
    if (fortuneResult && fortuneContent) {
        fortuneContent.textContent = fortune;
        fortuneResult.style.display = 'block';
        
        // Scroll to result
        fortuneResult.scrollIntoView({ 
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// Update Usage Counter
function updateUsageCounter(remainingUses) {
    const usageBadges = document.querySelectorAll('.usage-badge');
    usageBadges.forEach(badge => {
        badge.textContent = `剩余 ${remainingUses} 次`;
    });
    
    // If no uses left, reload page to show limit message
    if (remainingUses <= 0) {
        setTimeout(() => {
            location.reload();
        }, 2000);
    }
}

// New Fortune Function
function newFortune() {
    const fortuneResult = document.getElementById('fortuneResult');
    if (fortuneResult) {
        fortuneResult.style.display = 'none';
    }
    
    // Clear form
    const forms = document.querySelectorAll('.quick-form');
    forms.forEach(form => {
        form.reset();
    });
    
    // Scroll to top
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Category Selection
function initializeCategorySelection() {
    const categoryItems = document.querySelectorAll('.category-item');
    
    categoryItems.forEach(item => {
        item.addEventListener('click', function() {
            // Remove active class from all items
            categoryItems.forEach(cat => cat.classList.remove('active'));
            // Add active class to clicked item
            this.classList.add('active');
            
            // Update question field if exists
            const questionInput = document.getElementById('question');
            if (questionInput) {
                const categoryText = this.querySelector('span:last-child').textContent;
                questionInput.value = categoryText;
            }
        });
    });
}

// Search Functionality
function initializeSearch() {
    const searchInput = document.querySelector('.search-input');
    const searchBtn = document.querySelector('.search-btn');
    
    if (searchInput && searchBtn) {
        searchBtn.addEventListener('click', function() {
            const query = searchInput.value.trim();
            if (query) {
                // Update question field with search query
                const questionInput = document.getElementById('question');
                if (questionInput) {
                    questionInput.value = query;
                }
                searchInput.value = '';
            }
        });
        
        searchInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                searchBtn.click();
            }
        });
    }
}

// Mobile Sidebar Toggle
function initializeMobileMenu() {
    // Add mobile menu toggle if needed
    if (window.innerWidth <= 768) {
        const sidebar = document.querySelector('.sidebar');
        const contentArea = document.querySelector('.content-area');
        
        if (sidebar && contentArea) {
            // Add click outside to close sidebar
            contentArea.addEventListener('click', function() {
                sidebar.style.transform = 'translateX(-100%)';
            });
        }
    }
}

// Initialize all functions when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    initializeCategorySelection();
    initializeSearch();
    initializeMobileMenu();
    
    // Handle window resize
    window.addEventListener('resize', function() {
        initializeMobileMenu();
    });
});

// Smooth scrolling for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add loading animation to buttons
function addButtonLoadingEffect() {
    const buttons = document.querySelectorAll('button');
    
    buttons.forEach(button => {
        button.addEventListener('click', function() {
            if (!this.disabled) {
                this.classList.add('loading');
                
                // Remove loading class after animation
                setTimeout(() => {
                    this.classList.remove('loading');
                }, 1000);
            }
        });
    });
}

// Initialize button effects
addButtonLoadingEffect();