document.addEventListener('DOMContentLoaded', function() {
    // Generate Key
    document.getElementById('generateBtn').addEventListener('click', async function() {
        const userName = document.getElementById('userName').value;
        const userEmail = document.getElementById('userEmail').value;
        const keyResult = document.getElementById('keyResult');
        
        if (!userName || !userEmail) {
            keyResult.innerHTML = '<i class="fas fa-exclamation-circle"></i> Please fill in all fields';
            keyResult.style.color = '#ff4444';
            return;
        }
        
        try {
            const response = await fetch('/.netlify/functions/generate_key', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    name: userName,
                    email: userEmail
                })
            });
            
            const data = await response.json();
            
            if (data.key) {
                keyResult.innerHTML = `
                    <i class="fas fa-check-circle"></i> Key Generated Successfully!
                    <div class="key-display">${data.key}</div>
                    <small>This key will expire in 24 hours</small>
                `;
                keyResult.style.color = '#00ff88';
                
                // Copy to clipboard
                navigator.clipboard.writeText(data.key);
                setTimeout(() => {
                    alert('Key copied to clipboard!');
                }, 100);
            } else {
                keyResult.innerHTML = `<i class="fas fa-times-circle"></i> Error: ${data.error}`;
                keyResult.style.color = '#ff4444';
            }
        } catch (error) {
            keyResult.innerHTML = `<i class="fas fa-times-circle"></i> Network error: ${error.message}`;
            keyResult.style.color = '#ff4444';
        }
    });
    
    // Verify Key
    document.getElementById('verifyBtn').addEventListener('click', async function() {
        const keyInput = document.getElementById('keyInput').value;
        const verifyResult = document.getElementById('verifyResult');
        
        if (!keyInput) {
            verifyResult.innerHTML = '<i class="fas fa-exclamation-circle"></i> Please enter a key';
            verifyResult.style.color = '#ff4444';
            return;
        }
        
        try {
            const response = await fetch('/.netlify/functions/verify_key', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({ key: keyInput })
            });
            
            const data = await response.json();
            
            if (data.valid) {
                verifyResult.innerHTML = `
                    <i class="fas fa-check-circle"></i> Key is VALID!
                    <div>Generated for: ${data.name}</div>
                    <div>Email: ${data.email}</div>
                    <div>Expires: ${new Date(data.expires).toLocaleString()}</div>
                `;
                verifyResult.style.color = '#00ff88';
            } else {
                verifyResult.innerHTML = `<i class="fas fa-times-circle"></i> ${data.message}`;
                verifyResult.style.color = '#ff4444';
            }
        } catch (error) {
            verifyResult.innerHTML = `<i class="fas fa-times-circle"></i> Network error: ${error.message}`;
            verifyResult.style.color = '#ff4444';
        }
    });
});