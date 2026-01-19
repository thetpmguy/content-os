# Content Factory OS

A web application that generates complete, multi-format content bundles from a single prompt. Give it ONE prompt (e.g., "I want a content series on AI agents for founders") and receive polished, ready-to-use content across multiple formats—articles, social posts, video scripts, and more—all in your voice, with minimal or no editing needed.

## High-Level Product Description

Content Factory OS is an AI-heavy, agentic content generation system. Unlike generic chat apps, this is a **single-shot content package generator** designed to produce comprehensive content bundles that are production-ready.

**Key Features:**
- Single prompt input → Multiple content formats
- Voice profile consistency across all outputs
- Specialized agents for different content types
- No editing required (polished, production-ready output)
- Stateless operation (no database required for v1)

## Tech Stack

### Backend
- **Python 3.11+**
- **FastAPI** - HTTP API framework
- **OpenAI Python Client** - LLM integration
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **CSS Modules** - Styling (no external CSS framework)

## Project Structure

```
Content OS/
├── backend/
│   ├── main.py                 # FastAPI entrypoint
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example           # Environment variable template
│   └── core/
│       ├── llm_client.py      # OpenAI client wrapper
│       ├── schemas.py         # Pydantic models
│       ├── agents/
│       │   ├── orchestrator_agent.py    # Creates content plans
│       │   ├── voice_profile_agent.py   # Analyzes voice/style
│       │   ├── longform_agent.py        # Long-form articles
│       │   ├── social_agent.py          # LinkedIn & Twitter
│       │   ├── script_agent.py          # Video scripts
│       │   ├── image_prompt_agent.py    # Thumbnail prompts
│       │   ├── newsletter_agent.py      # Newsletter content
│       │   ├── carousel_agent.py        # Social carousels
│       │   └── bundle_assembler.py      # Coordinates all agents
│       └── prompts/           # LLM prompt templates (.txt files)
├── frontend/
│   ├── src/
│   │   ├── main.tsx
│   │   ├── App.tsx
│   │   ├── components/
│   │   │   ├── PromptForm.tsx
│   │   │   ├── ResultSection.tsx
│   │   │   └── ContentBlock.tsx
│   │   └── api/
│   │       └── client.ts      # API client wrapper
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Agent Architecture

The system uses a multi-agent pipeline for structured content generation:

1. **VoiceProfileAgent** - Analyzes the user's prompt (and optional voice preferences) to create a detailed voice profile that ensures consistency across all content formats.

2. **OrchestratorAgent** - Takes the prompt, pack type, and voice profile to decide which content sections to generate (e.g., long-form article, LinkedIn posts, Twitter thread, video script).

3. **Specialist Agents** - Each content format has a dedicated agent:
   - **LongformAgent** - 800-1200 word articles
   - **LinkedInAgent** - 3-5 LinkedIn posts
   - **TwitterAgent** - 10-15 tweet threads
   - **VideoScriptAgent** - 30-60 second video scripts
   - **ThumbnailAgent** - AI image generation prompts
   - **NewsletterAgent** - Email newsletter content
   - **CarouselAgent** - Social media carousel outlines

4. **BundleAssembler** - Coordinates all specialist agents, generates all sections in parallel (with error handling), and assembles the final bundle response.

## Setup Instructions

### Prerequisites

- Python 3.11 or higher
- Node.js 18+ and npm/yarn
- OpenAI API key

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the `backend` directory with the following contents:
   ```
   OPENAI_API_KEY=sk-your-key-here
   MODEL_NAME=gpt-4o-mini
   PORT=8000
   ```
   
   Replace `sk-your-key-here` with your actual OpenAI API key.

6. Run the backend server:
   ```bash
   uvicorn main:app --reload --port 8000
   ```

   The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. (Optional) Create a `.env` file if you need to customize the API URL:
   ```
   VITE_API_BASE_URL=http://localhost:8000
   ```

   By default, the Vite proxy will route `/api` requests to `http://localhost:8000`.

4. Run the development server:
   ```bash
   npm run dev
   ```

   The frontend will be available at `http://localhost:5173`

## Usage

1. Open `http://localhost:5173` in your browser
2. Enter your content prompt (e.g., "I want a content series on AI agents for founders")
3. (Optional) Add a voice/style profile (e.g., "calm, nerdy, explanatory, short sentences")
4. Select a content pack type:
   - **Generic** - Balanced mix of formats
   - **Creator Launch Pack** - Personal branding and audience building
   - **Product Launch Pack** - Product messaging and marketing
   - **Educational Thread Pack** - Teaching and knowledge sharing
5. Click "Generate Content"
6. Wait for the system to generate all content sections
7. Expand any section to view the content and use the "Copy Content" button

## Example Prompts

**Creator Launch:**
```
I want a content series on AI agents for founders. Focus on practical applications and real-world examples.
```

**Product Launch:**
```
Create content for launching a new productivity app that helps remote teams collaborate better. Highlight the unique features and benefits.
```

**Educational:**
```
Write educational content explaining how large language models work, but make it accessible for non-technical people.
```

## API Endpoints

### POST `/api/generate`

Generates a content bundle from a prompt.

**Request Body:**
```json
{
  "prompt": "I want a content series on AI agents for founders",
  "voice_profile": "calm, nerdy, explanatory, short sentences",
  "pack_type": "creator_launch"
}
```

**Response:**
```json
{
  "bundle_id": "bundle_123456789",
  "voice_profile_summary": "Professional, educational tone with quick pacing...",
  "sections": [
    {
      "id": "section_0",
      "type": "longform_article",
      "title": "Long-Form Article",
      "description": "Comprehensive article covering the topic",
      "content": "# Article Title\n\n..."
    },
    ...
  ]
}
```

## Configuration

### Environment Variables

**Backend (`backend/.env`):**
- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `MODEL_NAME` - Model to use (default: `gpt-4o-mini`)
- `PORT` - Server port (default: `8000`)

**Frontend (`frontend/.env`):**
- `VITE_API_BASE_URL` - Backend API URL (default: uses Vite proxy)

## Development

### Running Tests

Unit tests can be added to `backend/tests/`. To run tests:

```bash
cd backend
pytest
```

### Code Style

- Python: Follow PEP 8, use type hints
- TypeScript: Use strict mode, prefer interfaces over types for object shapes
- Keep functions focused and files reasonably sized
- Use clear, descriptive names

## Limitations & Non-Goals

This application is designed with specific constraints:

- **No external integrations** - No Slack, GitHub, Notion, Google, email, etc.
- **No company data access** - No repos, internal tools, or databases
- **No user management** - v1 is a personal tool using a single API key
- **No persistence** - Stateless operation, no database required
- **Content creation only** - Not a chat app, decision system, or productivity dashboard

## Troubleshooting

**Backend won't start:**
- Check that Python 3.11+ is installed
- Verify `.env` file exists with valid `OPENAI_API_KEY`
- Ensure port 8000 is not in use

**Frontend won't connect to backend:**
- Verify backend is running on port 8000
- Check browser console for CORS errors
- Ensure Vite proxy is configured correctly

**Content generation fails:**
- Verify OpenAI API key is valid and has credits
- Check backend logs for detailed error messages
- Ensure model name is valid (e.g., `gpt-4o-mini`, `gpt-4`, `gpt-3.5-turbo`)

## License

This project is provided as-is for personal or educational use.
