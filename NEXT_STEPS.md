# Next Steps

Follow these steps to get Content Factory OS up and running.

## Step 1: Backend Setup

### 1.1 Install Python Dependencies

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 1.2 Configure Environment Variables

Create a `.env` file in the `backend/` directory:

```bash
cd backend
cat > .env << 'EOF'
OPENAI_API_KEY=sk-your-actual-api-key-here
MODEL_NAME=gpt-4o-mini
PORT=8000
EOF
```

**Important:** Replace `sk-your-actual-api-key-here` with your actual OpenAI API key from https://platform.openai.com/api-keys

### 1.3 Verify Backend Setup

Start the backend server:

```bash
cd backend
source venv/bin/activate  # If not already activated
uvicorn main:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

Visit http://localhost:8000 to see the API message.

Visit http://localhost:8000/api/health to verify health endpoint.

### 1.4 Test Backend API (Optional)

In a new terminal, test the API:

```bash
curl http://localhost:8000/api/health
# Should return: {"status":"ok"}
```

## Step 2: Frontend Setup

### 2.1 Install Node Dependencies

```bash
cd frontend
npm install
```

### 2.2 Start Frontend Development Server

```bash
npm run dev
```

You should see:
```
VITE v5.x.x  ready in xxx ms

➜  Local:   http://localhost:5173/
➜  Network: use --host to expose
```

The frontend will automatically proxy `/api` requests to `http://localhost:8000`.

## Step 3: First Test

### 3.1 Open the Application

Open your browser and navigate to: **http://localhost:5173**

### 3.2 Generate Your First Content Bundle

1. **Enter a prompt** in the text box:
   ```
   I want a content series on AI agents for founders
   ```

2. **(Optional) Add voice profile:**
   ```
   calm, nerdy, explanatory, short sentences
   ```

3. **Select a pack type:**
   - Choose "Creator Launch Pack" for this example

4. **Click "Generate Content"**

5. **Wait for generation** (this may take 30-60 seconds depending on the number of sections)

6. **Review the results:**
   - Expand any section to view the content
   - Use the "Copy Content" button to copy to clipboard
   - Check that the voice is consistent across all formats

## Step 4: Verify Everything Works

### Test Cases

1. **Basic Generation:**
   - Prompt: "I want a content series on AI agents for founders"
   - Pack Type: Creator Launch Pack
   - Expected: 3-5 sections including LinkedIn posts, Twitter thread, video script

2. **With Voice Profile:**
   - Prompt: "Create content about remote work productivity"
   - Voice Profile: "energetic, first-person, lots of examples"
   - Pack Type: Generic
   - Expected: All content matches the energetic, example-heavy style

3. **Product Launch:**
   - Prompt: "Launch a new productivity app for remote teams"
   - Pack Type: Product Launch Pack
   - Expected: Product-focused content with marketing angles

4. **Educational Content:**
   - Prompt: "Explain how large language models work"
   - Pack Type: Educational Thread Pack
   - Expected: Teaching-focused content with clear explanations

### Check These Things

- [ ] Backend starts without errors
- [ ] Frontend connects to backend (no CORS errors in browser console)
- [ ] Content generation completes successfully
- [ ] Voice profile is consistent across all sections
- [ ] Copy buttons work correctly
- [ ] Content sections expand/collapse properly
- [ ] Error messages display if API key is invalid

## Step 5: Common Issues & Solutions

### Issue: Backend won't start

**Symptoms:** Error about missing `OPENAI_API_KEY` or module not found

**Solutions:**
- Verify `.env` file exists in `backend/` directory
- Check that `OPENAI_API_KEY` is set correctly (no quotes needed)
- Make sure you're in the virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Issue: Frontend can't connect to backend

**Symptoms:** CORS errors in browser console or "Failed to generate content"

**Solutions:**
- Verify backend is running on port 8000
- Check that `http://localhost:8000/api/health` works in browser
- Clear browser cache and reload
- Check browser console for specific error messages

### Issue: Content generation fails

**Symptoms:** 500 error or timeout

**Solutions:**
- Verify OpenAI API key is valid and has credits
- Check backend logs for detailed error messages
- Try with a simpler prompt first
- Verify model name in `.env` is valid (`gpt-4o-mini`, `gpt-4`, `gpt-3.5-turbo`)

### Issue: Empty or incomplete content

**Symptoms:** Sections appear but are empty or very short

**Solutions:**
- Check backend logs for LLM errors
- Verify API key has sufficient credits/rate limits
- Try a more specific prompt
- Check that all agents are working (review backend logs)

## Step 6: Development Workflow

### Running Both Servers

**Option 1: Two Terminals**
- Terminal 1: `cd backend && source venv/bin/activate && uvicorn main:app --reload --port 8000`
- Terminal 2: `cd frontend && npm run dev`

**Option 2: Background Processes**
```bash
# Start backend in background
cd backend && source venv/bin/activate && uvicorn main:app --reload --port 8000 &

# Start frontend
cd frontend && npm run dev
```

### Making Changes

- **Backend changes:** FastAPI auto-reloads when you save Python files
- **Frontend changes:** Vite hot-reloads automatically
- **Prompt template changes:** Restart backend to reload prompts

### Testing Changes

1. Make a small change (e.g., update a prompt template)
2. Restart backend if needed
3. Generate new content to see changes
4. Compare output before/after

## Step 7: Optional Enhancements

Once everything is working, consider these improvements:

### Easy Wins
- [ ] Add toast notifications instead of `alert()` for copy success
- [ ] Add a "Download All" button to export the entire bundle
- [ ] Add markdown rendering for better content display
- [ ] Add section counts (e.g., "5 sections generated")
- [ ] Improve loading states with progress indicators

### Medium Complexity
- [ ] Add content preview (first 100 chars) in collapsed sections
- [ ] Add section-specific generation settings (word count, tone adjustments)
- [ ] Add content regeneration for individual sections
- [ ] Add history/localStorage to remember recent prompts
- [ ] Add export options (JSON, Markdown, HTML)

### Advanced
- [ ] Parallel section generation for faster results
- [ ] Streaming responses for real-time content display
- [ ] Custom pack type creation UI
- [ ] Voice profile presets and examples
- [ ] Content analytics (word count, reading time, etc.)

## Step 8: Deployment (Future)

If you want to deploy this application:

### Backend
- Deploy to: Railway, Render, Fly.io, or AWS
- Set environment variables in deployment platform
- Use production ASGI server: `gunicorn` + `uvicorn.workers.UvicornWorker`

### Frontend
- Build: `cd frontend && npm run build`
- Deploy to: Vercel, Netlify, or Cloudflare Pages
- Set `VITE_API_BASE_URL` to your deployed backend URL

## Summary

You should now have:
- ✅ Backend running on http://localhost:8000
- ✅ Frontend running on http://localhost:5173
- ✅ Successfully generated your first content bundle
- ✅ Understood how the agent system works
- ✅ Know how to debug common issues

**Ready to create content!** 🚀

Try different prompts, voice profiles, and pack types to see how the system adapts to different needs.
