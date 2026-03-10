// Authentication JavaScript for Hope & Home Platform

const API_URL = '/api';

// Login Form Handler
document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLogin);
    }
    
    const registerForm = document.getElementById('register-form');
    if (registerForm) {
        registerForm.addEventListener('submit', handleRegister);
    }
});

async function handleLogin(e) {
    e.preventDefault();
    
    const email = document.getElementById('email').value;
    const password = document.getElementById('password').value;
    
    showLoading('login-btn', true);
    
    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ email, password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            // Store token and user data
            localStorage.setItem('token', data.token);
            localStorage.setItem('user', JSON.stringify(data.user));
            
            showAlert('Login successful! Redirecting...', 'success');
            
            // Redirect based on role
            setTimeout(() => {
                switch (data.user.role) {
                    case 'super_admin':
                        window.location.href = '/admin-dashboard.html';
                        break;
                    case 'org_admin':
                        window.location.href = '/org-dashboard.html';
                        break;
                    default:
                        window.location.href = '/dashboard.html';
                }
            }, 1500);
        } else {
            showAlert(data.message || 'Login failed', 'error');
        }
    } catch (error) {
        showAlert('An error occurred. Please try again.', 'error');
        console.error('Login error:', error);
    } finally {
        showLoading('login-btn', false);
    }
}

async function handleRegister(e) {
    e.preventDefault();
    
    const name = document.getElementById('name').value;
    const email = document.getElementById('email').value;
    const phone = document.getElementById('phone').value;
    const password = document.getElementById('password').value;
    const confirmPassword = document.getElementById('confirm-password').value;
    const role = document.getElementById('role').value;
    const address = document.getElementById('address').value;
    const termsAccepted = document.getElementById('terms').checked;
    
    // Validation
    if (password !== confirmPassword) {
        showAlert('Passwords do not match', 'error');
        return;
    }
    
    if (password.length < 6) {
        showAlert('Password must be at least 6 characters', 'error');
        return;
    }
    
    if (!termsAccepted) {
        showAlert('Please accept the terms and conditions', 'error');
        return;
    }
    
    showLoading('register-btn', true);
    
    try {
        const response = await fetch(`${API_URL}/auth/register`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                name,
                email,
                phone,
                password,
                role: role === 'Manage an Organization' ? 'org_admin' : 'donor',
                address
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showAlert('Registration successful! Please login.', 'success');
            
            setTimeout(() => {
                window.location.href = '/login.html';
            }, 2000);
        } else {
            showAlert(data.message || 'Registration failed', 'error');
        }
    } catch (error) {
        showAlert('An error occurred. Please try again.', 'error');
        console.error('Registration error:', error);
    } finally {
        showLoading('register-btn', false);
    }
}

// Quick login for demo purposes
async function quickLogin(role) {
    const demoCredentials = {
        donor: { email: 'donor@demo.com', password: 'demo123' },
        org_admin: { email: 'org@demo.com', password: 'demo123' },
        super_admin: { email: 'admin@demo.com', password: 'demo123' }
    };
    
    const credentials = demoCredentials[role];
    if (!credentials) return;
    
    document.getElementById('email').value = credentials.email;
    document.getElementById('password').value = credentials.password;
    
    showAlert(`Demo credentials loaded for ${role.replace('_', ' ')}. Click "Sign in" to continue.`, 'info');
}

function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container');
    if (!alertContainer) return;
    
    const alertColors = {
        success: 'bg-green-100 border-green-500 text-green-700',
        error: 'bg-red-100 border-red-500 text-red-700',
        info: 'bg-blue-100 border-blue-500 text-blue-700'
    };
    
    const alertIcons = {
        success: 'fa-check-circle',
        error: 'fa-exclamation-circle',
        info: 'fa-info-circle'
    };
    
    const alert = document.createElement('div');
    alert.className = `${alertColors[type]} border-l-4 p-4 mb-4 rounded flex items-center`;
    alert.innerHTML = `
        <i class="fas ${alertIcons[type]} mr-3"></i>
        <p>${message}</p>
    `;
    
    alertContainer.innerHTML = '';
    alertContainer.appendChild(alert);
    
    setTimeout(() => {
        alert.remove();
    }, 5000);
}

function showLoading(buttonId, show = true) {
    const btnText = document.getElementById(`${buttonId}-text`);
    const spinner = document.getElementById(`${buttonId}-spinner`);
    
    if (btnText && spinner) {
        if (show) {
            btnText.classList.add('hidden');
            spinner.classList.remove('hidden');
        } else {
            btnText.classList.remove('hidden');
            spinner.classList.add('hidden');
        }
    }
}
