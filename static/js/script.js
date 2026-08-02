document.addEventListener('DOMContentLoaded', function() {
    // Переключение темы
    const themeToggleBtn = document.getElementById('theme-toggle');
    const bodyElement = document.body;

    const currentTheme = localStorage.getItem('theme');
    if (currentTheme === 'light') {
        bodyElement.classList.add('light-theme');
        if (themeToggleBtn) themeToggleBtn.textContent = '🌙 Темная тема';
    }

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', function() {
            bodyElement.classList.toggle('light-theme');
            if (bodyElement.classList.contains('light-theme')) {
                themeToggleBtn.textContent = '🌙 Темная тема';
                localStorage.setItem('theme', 'light');
            } else {
                themeToggleBtn.textContent = '☀️ Светлая тема';
                localStorage.setItem('theme', 'dark');
            }
        });
    }

    // Генерация досье
    const generateBtn = document.getElementById('generate-name-btn');
    const codeNameInput = document.getElementById('code_name');
    const phoneInput = document.getElementById('phone');
    const emailInput = document.getElementById('email');
    const accessSelect = document.getElementById('access_level');

    const spyNames = [
        'Ghost Raider', 'Black Widow', 'Silent Fox', 'Alpha Omega',
        'Neon Phantom', 'Midnight Wolf', 'Shadow Walker', 'Deep Frost',
        'Red Sparrow', 'Cyber Falcon', 'Agent 007', 'Steel Cobra',
        'Viper', 'Dark Matter', 'Echo One', 'Crimson Blade'
    ];

    if (generateBtn) {
        generateBtn.addEventListener('click', function() {
            const randomIndex = Math.floor(Math.random() * spyNames.length);
            const chosenName = spyNames[randomIndex];
            if (codeNameInput) codeNameInput.value = chosenName;

            // Генерация телефона
            const rand = (min, max) => Math.floor(Math.random() * (max - min + 1)) + min;
            if (phoneInput) {
                phoneInput.value = `+7 (999) ${rand(100, 999)}-${rand(10, 99)}-${rand(10, 99)}`;
            }

            if (emailInput) {
                const cleanName = chosenName.toLowerCase().replace(/[^a-z0-9]/g, '');
                emailInput.value = `${cleanName}@mi6-agency.gov`;
            }

            // Случайно выбираем уровень доступа (50 на 50)
            if (accessSelect) {
                accessSelect.value = Math.random() > 0.5 ? 'Секретно' : 'Совершенно секретно';
            }
        });
    }
});

