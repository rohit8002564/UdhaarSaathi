## 📖 Project Overview

Explore the problem statement, solution, implemented features,
voice-first vision, market approach, and future roadmap.

👉 [Read Project Overview](PROJECT_OVERVIEW.md)

## UdhaarSaathi – Your Voice. Your Hisab. Your Trust.

**A voice-first digital udhaar management system for small Indian shopkeepers.**

UdhaarSaathi helps kirana shopkeepers record customer credit and repayments, check outstanding balances, and maintain customer transaction histories using a simple interface with voice input support.

## The Problem

Many small shopkeepers in India maintain customer credit records in notebooks or rely on memory. This can lead to missed entries, incorrect balances, and confusion between shopkeepers and customers.

UdhaarSaathi aims to make digital credit management simpler through voice-first interaction.

## Features

- Record customer udhaar (credit).
- Record customer repayments.
- View total outstanding credit.
- Track today's new udhaar and repayments.
- View individual customer balances.
- Maintain customer transaction history.
- Use Hindi voice input through Sarvam AI speech recognition.
- Store transactions locally using SQLite.

## 🚀 Live Demo

**Try UdhaarSaathi online:**

👉 **[Open UdhaarSaathi – Live Application](https://udhaarsaathi-sadgqfhzdvpufvb6whdtyp.streamlit.app/)**

The application is publicly accessible. Open the link and explore the customer ledger, udhaar entries, repayments, and dashboard.

> Note: Voice functionality requires a valid Sarvam AI API key and may depend on service availability.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Database | SQLite |
| Speech Recognition | Sarvam AI |
| Containerization | Docker |
| Automation | GitHub Actions |

## Project Structure

```text
UdhaarSaathi/
├── .github/
│   └── workflows/
│       └── docker-build.yml
├── app.py
├── database.py
├── check_db.py
├── test_sarvam.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Git
- Docker Desktop (for Docker setup)

### 1. Clone the repository

```bash
git clone https://github.com/rohit8002564/UdhaarSaathi.git
cd UdhaarSaathi
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
SARVAM_API_KEY=your_sarvam_api_key
```

Replace the placeholder with your own Sarvam AI API key.

**Security:** Never upload your `.env` file or expose your API key publicly.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

`http://localhost:8501`

## Run with Docker

Make sure Docker Desktop is running.

Build and start the application:

```bash
docker compose up --build
```

Open:

`http://localhost:8501`

To stop the application:

```bash
docker compose down
```

The Docker Compose configuration stores the SQLite database in the local `data` folder for persistence.

Configure `SARVAM_API_KEY` in your local `.env` file before starting Docker if you want to use voice recognition.

## GitHub Actions

This repository includes a GitHub Actions workflow that automatically builds the Docker image when code is pushed to the `main` branch.

## Project Vision

Our vision is to make everyday digital business tools accessible to India's small shopkeepers through natural voice interaction.

**Your Voice. Your Hisab. Your Trust.**

## Author

**Rohit Kumar**

GitHub: [@rohit8002564](https://github.com/rohit8002564)

## License

This project is currently a hackathon prototype. Licensing and usage terms can be added as the project evolves.
