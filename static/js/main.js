async function analyzeRepo() {
    const input = document.getElementById('repoUrl');
    const url = input.value.trim();
    const btnText = document.getElementById('btnText');
    const loader = document.getElementById('loader');
    const errorMsg = document.getElementById('errorMsg');
    const results = document.getElementById('results');

    if (!url) {
        showError("Please enter a GitHub repository URL");
        return;
    }

    // Reset State
    errorMsg.classList.add('hidden');
    results.classList.add('hidden');
    btnText.classList.add('hidden');
    loader.classList.remove('hidden');

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ repo_url: url })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Failed to analyze repository");
        }

        renderResults(data);

    } catch (err) {
        showError(err.message);
    } finally {
        btnText.classList.remove('hidden');
        loader.classList.add('hidden');
    }
}

function renderResults(data) {
    document.getElementById('repoName').innerText = data.repository;
    document.getElementById('projectType').innerText = data.project_type;
    document.getElementById('architecture').innerText = data.architecture;

    // Tech Stack
    const techContainer = document.getElementById('techStack');
    techContainer.innerHTML = '';
    
    // Combine languages, frameworks, tools
    const stack = [
        ...data.tech_stack.languages,
        ...data.tech_stack.frameworks,
        ...data.tech_stack.tools
    ];

    if (stack.length === 0) {
        stack.push("Generic / Unknown");
    }

    stack.forEach(tech => {
        const tag = document.createElement('span');
        tag.className = 'tag';
        tag.innerText = tech;
        techContainer.appendChild(tag);
    });

    // Strengths
    const strengthsList = document.getElementById('strengthsList');
    strengthsList.innerHTML = '';
    if (data.strengths.length > 0) {
        data.strengths.forEach(s => {
            const li = document.createElement('li');
            li.innerText = s;
            strengthsList.appendChild(li);
        });
    } else {
         const li = document.createElement('li');
         li.innerText = "No specific strengths detected";
         strengthsList.appendChild(li);
    }

    // Improvements
    const impList = document.getElementById('improvementsList');
    impList.innerHTML = '';
    if (data.improvements.length > 0) {
        data.improvements.forEach(i => {
            const li = document.createElement('li');
            li.innerText = i;
            impList.appendChild(li);
        });
    } else {
        const li = document.createElement('li');
        li.innerText = "No obvious improvements needed";
        impList.appendChild(li);
    }

    document.getElementById('results').classList.remove('hidden');
}

function showError(msg) {
    const errorDiv = document.getElementById('errorMsg');
    errorDiv.innerText = msg;
    errorDiv.classList.remove('hidden');
}
