document.getElementById('planBtn').addEventListener('click', async () => {
    const taskInput = document.getElementById('taskInput').value;
    if (!taskInput.trim()) return;

    const planBtn = document.getElementById('planBtn');
    const emptyState = document.getElementById('emptyState');
    const markdownOutput = document.getElementById('markdownOutput');
    const workflowStatus = document.getElementById('workflowStatus');
    
    const stepSupervisor = document.getElementById('step-supervisor');
    const stepAgent = document.getElementById('step-agent');
    const stepReport = document.getElementById('step-report');
    const agentLabel = document.getElementById('agentLabel');
    const lines = document.querySelectorAll('.line');

    planBtn.disabled = true;
    planBtn.innerHTML = '<i class="ph ph-spinner ph-spin"></i> Analyzing...';
    emptyState.classList.add('hidden');
    markdownOutput.classList.add('hidden');
    markdownOutput.innerHTML = '';
    
    stepSupervisor.classList.remove('active');
    stepAgent.classList.remove('active');
    stepReport.classList.remove('active');
    agentLabel.innerText = "AI Agents";
    lines.forEach(line => line.classList.remove('active'));
    
    workflowStatus.innerText = "Routing...";
    workflowStatus.style.backgroundColor = "#fbbf24";
    stepSupervisor.classList.add('active');
    lines[0].classList.add('active');

    try {
        const response = await fetch('/api/plan', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ task: taskInput })
        });

        if (!response.ok) throw new Error('Network response was not ok');
        const data = await response.json();

        workflowStatus.innerText = "Processing Agents...";
        lines[1].classList.add('active');
        stepAgent.classList.add('active');
        
        if (data.route_decision === 'data_wrangler') {
            agentLabel.innerText = "Data Wrangler Agent";
        } else if (data.route_decision === 'model_architect') {
            agentLabel.innerText = "Model Architect Agent";
        } else {
            agentLabel.innerText = "Data & Model Agents";
        }

        await new Promise(r => setTimeout(r, 1000));

        workflowStatus.innerText = "Compiling Report...";
        lines[2].classList.add('active');
        stepReport.classList.add('active');

        markdownOutput.innerHTML = marked.parse(data.final_report);
        markdownOutput.classList.remove('hidden');

        workflowStatus.innerText = "Complete";
        workflowStatus.style.backgroundColor = "#10b981";
        workflowStatus.style.color = "white";

    } catch (error) {
        alert("Gagal terhubung ke backend: " + error.message);
        emptyState.classList.remove('hidden');
        workflowStatus.innerText = "Error";
        workflowStatus.style.backgroundColor = "#ef4444";
    } finally {
        planBtn.disabled = false;
        planBtn.innerHTML = '<i class="ph ph-magic-wand"></i> Rancang Solusi';
    }
});