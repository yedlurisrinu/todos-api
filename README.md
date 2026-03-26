# Project Name

[![Build Status](https://github.com/username/repo/actions/workflows/main.yml/badge.svg)](https://github.com//repo/actions)

![License](https://img.shields.io/badge/license-MIT-blue)

The project acts as a simple backend service that will be called by a multi-agent application to get,add,update,delete tasks.

---

## TODOs
- unit test implementation (pytest).
- CI/CD pipeline.
- Enabling Github Actions.

## 🚀 Demo

<!--
TODO
([Live Demo]&#40;https://your-demo-link.com&#41; | ![Screenshot]&#40;./assets/screenshot.png&#41;) 
 -->
---

## ✨ Features
- Lists all current tasks
- Create a new task
- Update a new task
- Delete a new task
---

## 🛠️ Tech Stack
- **Backend:** Python, FastAPI, HashiCorp Vault, Docker
- **Storage:** Simple File Store
- **Auth:** None
---

## 📦 Installation

1. Clone the repo
```bash
   git clone https://github.com/yedlurisrinu/ai.git
   cd todos-api
```

2. Install dependencies
```bash
   pip install -r reqirements.txt
```

3. Set up environment variables
    Dockerized and secrets are stored in HashiCorp vault in docker
4. Run the app
```bash
    docker compose up --build
```
---

## 🔧 Environment Variables

| Variable         | Description                | Required |
|------------------|----------------------------|----------|
| `OPENAI_API_KEY` | OpenAI API key value       | ✅        |
| `PORT`           | Server port (default 5000) | ✅        |

---

## 📖 Usage

[//]: # Not relevant
---

## Contributing

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👤 Author

**Srini Yedluri** — [](https://twitter.com/yourtwitter) — yedlurisrinu@gmail.com
