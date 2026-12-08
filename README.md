# AI Concept Explainer

This is a mini-project demonstrating the integration of **LangChain**, **Google Gemini API**, and **FastAPI**. It uses Prompt Templates to generate simple explanations of concepts in various languages.

## Project Structure
- `main.py`: FastAPI backend.
- `explanation_service.py`: LangChain logic (LLM initialization, prompt templates, and chain execution).
- `index.html`: Simple frontend interface.
- `.env`: Configuration file for API keys.

## Setup Instructions

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**:
   Create a `.env` file in the root directory and add your Google Gemini API key:
   ```text
   GOOGLE_API_KEY=your_actual_api_key_here
   ```

3. **Run the Backend**:
   ```bash
   uvicorn main:app --reload
   ```

4. **Run the Frontend**:
   Open `index.html` in your web browser. Ensure the backend is running on `http://localhost:8000`.

Co-Authored-By: Claude Code <noreply@anthropic.com>
