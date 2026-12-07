# Ecommerce Support Agent — AutoGen

An AI-powered ecommerce customer support application built with **AutoGen**, **FastAPI**, and **Streamlit**. It helps customers discover products, ask store-policy questions, manage a shopping cart through explicit instructions, and escalate support issues by email.

## Features

- **Product discovery:** Reads product names, categories, prices, and stock from `products.xlsx`.
- **AI shopping assistant:** Uses AutoGen agents to handle customer conversations and route requests.
- **Cart management:** Adds products only when the customer explicitly asks. Repeated additions of the same product are consolidated into one cart row.
- **Stock validation:** Checks the requested combined quantity against available catalogue stock.
- **FAQ support:** Answers store-policy questions using `faq.txt`.
- **Email escalation:** Sends customer issues to the configured support address using Gmail SMTP.
- **Web interface:** Streamlit frontend with a NovaTech-themed product catalogue, chat, and cart.
- **API backend:** FastAPI endpoints connect the frontend to the agent workflow and store data.

## Technology stack

- Python
- AutoGen AgentChat
- AutoGen OpenAI extension
- FastAPI and Uvicorn
- Streamlit
- Pandas and OpenPyXL
- python-dotenv
- Requests

## Project structure

```text
Ecommerce_Support_Agent/
├── .streamlit/
│   └── config.toml
├── agents.py
├── api.py
├── app.py
├── tools.py
├── setup_data.py
├── products.xlsx
├── cart.xlsx
├── faq.txt
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.13 recommended for the environment used during development.
- pip
- An OpenAI API key.
- A Gmail account with an app password if email escalation is required.

## Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Ecommerce_Support_Agent
```

### 2. Create and activate a virtual environment

macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy the example file:

```bash
cp .env.example .env
```

Open `.env` and add your own values:

```dotenv
OPENAI_API_KEY=your_openai_api_key
GMAIL_USER=your_gmail_address
GMAIL_APP_PASSWORD=your_gmail_app_password
SUPPORT_ESCALATION_EMAIL=support_email_address
```

Do not commit `.env` or share its contents. The `.env.example` file should contain placeholders only.

Email escalation uses Gmail SMTP over SSL on port 465. It sends escalation messages to the configured support address; it does not read or synchronise the Gmail inbox.

### 5. Check the data files

The application expects these files in the project directory:

- `products.xlsx` — product catalogue and available stock.
- `cart.xlsx` — shopping cart data.
- `faq.txt` — store policies and frequently asked questions.

If the data files need to be recreated, inspect and run `setup_data.py`:

```bash
python setup_data.py
```

**Note:** Running the setup script may recreate or overwrite local data files. Back up any data you need before running it.

## Run the application

Start the FastAPI backend in Terminal 1:

```bash
source .venv/bin/activate
python -m uvicorn api:app --host 127.0.0.1 --port 8000
```

Start the Streamlit frontend in Terminal 2:

```bash
source .venv/bin/activate
python -m streamlit run app.py --server.port 8501
```

Open the application at:

```text
http://localhost:8501
```

The FastAPI backend runs at:

```text
http://127.0.0.1:8000
```

Keep both Terminal processes running while using the application.

## Cart behaviour

- Asking about a product does not add it to the cart.
- The customer must explicitly instruct the assistant to add a product.
- Adding the same product again updates its existing cart row and quantity.
- The combined quantity is checked against the available stock.
- The cart total is recalculated after a successful addition.

## Store policies

The current FAQ content is maintained in `faq.txt`. Update that file to change the policy information used by the support workflow. Do not assume policies that are not documented there.

## Security notes

- Never commit `.env`, API keys, Gmail app passwords, or Streamlit secrets.
- `.env.example` should contain variable names and placeholder values only.
- Keep `.venv/`, local logs, temporary files, and local backups out of Git.
- Rotate any credential immediately if it is accidentally exposed.

## Troubleshooting

**Frontend cannot load products or cart**
- Confirm FastAPI is running on port `8000`.
- Open `http://127.0.0.1:8000/` to check the API status.
- Check the FastAPI Terminal for errors.

**Port 8000 or 8501 is already in use**
- Check the process using the port before starting another server.
- Do not launch duplicate server processes.

**Email escalation fails**
- Check the Gmail settings in `.env`.
- Confirm that the Gmail app password is valid.
- Do not use your normal Gmail account password.

## Project scope

This repository contains the AutoGen implementation of the Ecommerce Support Agent. A separate CrewAI implementation can be developed in its own project directory and repository so the two frameworks remain independently testable.
