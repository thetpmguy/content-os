# Quick Start Guide

Get Content Factory OS up and running in 5 minutes.

## Backend Setup (2 minutes)

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Create .env file
cat > .env << EOF
OPENAI_API_KEY=your_key_here
MODEL_NAME=gpt-4o-mini
PORT=8000
EOF

# Start server
uvicorn main:app --reload --port 8000
```

## Frontend Setup (2 minutes)

```bash
cd frontend
npm install
npm run dev
```

## Test It (1 minute)

1. Open http://localhost:5173
2. Enter prompt: "I want a content series on AI agents for founders"
3. Select "Creator Launch Pack"
4. Click "Generate Content"

You should see a content bundle with multiple formats appear!

## Troubleshooting

**Backend won't start:**
- Make sure you have Python 3.11+
- Check that `.env` file exists with valid `OPENAI_API_KEY`

**Frontend won't connect:**
- Make sure backend is running on port 8000
- Check browser console for errors

**No content generated:**
- Verify your OpenAI API key is valid
- Check backend logs for error messages
