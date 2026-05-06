# python-workflow-toolkit

A small Python project created to better understand how workflow orchestration works under the hood.

The idea is simple: define tasks, run them in sequence, log the execution, handle errors, and export a small execution summary.

## Why I built this

I have been studying more about process automation and Apache Airflow because of what I have been seeing and working with in my current role.

This project is not meant to replace Airflow. It is a small learning project to understand the basic concepts behind workflow orchestration in a simpler way.

## What it demonstrates

- Task-based workflow execution
- Basic orchestration logic
- Logging in the terminal
- Error handling
- Exporting a workflow execution summary
- A simple automation scenario using CSV data

## Project structure

```text
python-workflow-toolkit/
├── workflow/
│   ├── engine.py
│   ├── task.py
│   └── logger.py
├── examples/
│   └── sample_workflow.py
├── data/
│   ├── input/
│   │   └── requests.csv
│   └── output/
├── run_demo.py
├── requirements.txt
└── README.md
```

## How to run locally

### 1. Clone the repository

```bash
git clone https://github.com/yancamardelli/python-workflow-toolkit.git
cd python-workflow-toolkit
```

### 2. Create a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Run the demo

```bash
python run_demo.py
```

## Expected output

The terminal will show each workflow step running in sequence:

```text
Workflow started: Process Automation Demo
Step 1/4
Starting task: Extract requests
Finished task: Extract requests
...
Workflow finished: 4/4 tasks completed
```

The project also generates:

```text
data/output/processed_requests.csv
data/output/workflow_summary.json
```

## Good for a short LinkedIn demo

This project works well as a short screen recording or GIF because the execution is visible in the terminal and easy to follow.

## What I learned

- How tasks can be represented in code
- How a workflow engine can run tasks in order
- How simple logging improves visibility
- How orchestration concepts can be understood without starting from a heavy tool
