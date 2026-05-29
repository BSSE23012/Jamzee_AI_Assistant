# ⚡ Jamzee's AI Personal Assistant

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

A powerful, highly-capable AI Personal Assistant built with a **Streamlit** frontend and an **n8n** backend automation workflow. Powered by OpenRouter, this assistant doesn't just chat—it takes action.

## 📸 Sneak Peek

*(Replace the links below with your actual screenshot paths once uploaded to GitHub)*

| The Interface | The Brain (n8n Backend) |
|:---:|:---:|
| <img src="assets/ui-screenshot.png" width="400"/> | <img src="assets/n8n-workflow.png" width="400"/> |

## ✨ Features / Capabilities

By connecting an LLM to various APIs via n8n's AI Agent framework, this assistant can autonomously execute the following tasks:

- **✉️ Gmail Management:** Read recent threads, summarize long emails, and draft/send replies.
- **📅 Google Calendar:** Check availability, read upcoming schedule, and create new events/meetings.
- **💰 Expense Tracking:** Connects to Google Sheets to read budgets and log daily expenses.
- **🌐 Live Web Search:** Uses SerpAPI to browse the web for up-to-date information.
- **🧮 Calculator:** Solves complex math and logical problems accurately.

## 🏗️ Architecture

1. **Frontend (`app.py`):** A modern Streamlit chat interface that captures user prompts.
2. **Communication:** Sends the prompt via a POST request to an n8n Webhook.
3. **Backend (n8n):** The n8n Advanced AI Agent receives the prompt, checks its conversational memory, decides which tool(s) to use, executes the API calls, and formulates a response.
4. **Delivery:** The n8n webhook returns the final response back to Streamlit to display to the user.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- An [n8n](https://n8n.io/) instance (Local, Cloud, or Self-Hosted)
- API Keys for: OpenRouter, SerpAPI, Google Cloud (Gmail/Calendar/Sheets)

### 1. Backend Setup (n8n)
1. Open your n8n instance.
2. Click **Add Workflow** -> **Import from File**.
3. Select the `n8n_workflow.json` file provided in this repository.
4. **Authenticate your nodes:** You will need to set up credentials in n8n for Google Workspace, OpenRouter, and SerpAPI.
5. Double-click the **Webhook** node, copy the **Test URL** (or Production URL).
6. Click **Listen for Test Event** (if using the test URL).

### 2. Frontend Setup (Streamlit)
1. Clone this repository:
   ```bash
   git clone https://github.com/BSSE23012/Jamzee_AI_Assistant.git
   cd Jamzee_AI_Assistant