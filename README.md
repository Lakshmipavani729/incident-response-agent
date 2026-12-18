# Incident Response Agent with Memory

An AI-powered Incident Response Agent that uses memory to identify similar past incidents and help respond to new software incidents.

## Problem Statement

When a software service experiences an incident, developers often need to search through previous incidents to find similar problems and their solutions. This project uses an AI agent with memory to remember past incidents and retrieve similar incidents when the same type of problem occurs again.

## Features

- Accepts software incident details
- Searches memory for similar past incidents
- Stores new incidents for future reference
- Provides a response based on previous incidents
- Simple web interface

## Technologies Used

- Python
- Flask
- Hindsight AI
- REST API
- HTML
- Git & GitHub

## How It Works

1. User enters the service name.
2. User describes the incident.
3. The agent searches its memory for similar incidents.
4. If a similar incident is found, the agent displays the stored memory.
5. The new incident is saved for future use.

## Example

**Service:** `checkout-api`

**Incident:** Checkout API is returning 500 Internal Server Error when users try to place an order.

The agent searches its memory and retrieves similar past incidents.

## Project Structure

```text
incident-response-agent/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add your Hindsight API key:

```env
HINDSIGHT_API_KEY=your_api_key
```

Run the application:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Security

The API key is stored in `.env` and is excluded from GitHub using `.gitignore`.
