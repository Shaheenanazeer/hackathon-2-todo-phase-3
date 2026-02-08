# OpenRouter Setup Guide

## 🎯 What is OpenRouter?

OpenRouter is a unified API that provides access to multiple AI models including:
- Mistral AI models (what we're using)
- Claude models
- GPT models
- And many more!

## 🔑 Getting Your OpenRouter API Key

1. **Visit OpenRouter**: Go to [https://openrouter.ai](https://openrouter.ai)

2. **Sign Up/Login**: Create an account or log in

3. **Get API Key**: 
   - Go to [https://openrouter.ai/keys](https://openrouter.ai/keys)
   - Click "Create Key"
   - Copy your API key

4. **Add Credits** (Optional):
   - OpenRouter offers free tier for some models
   - The model we're using (`mistralai/mistral-small-3.1-24b-instruct:free`) is **FREE**!
   - You can add credits for other models if needed

## ⚙️ Configuration

### Step 1: Update `.env` file

Open `backend/.env` and update the OpenRouter configuration:

```env
# OpenRouter Configuration
OPENROUTER_API_KEY=sk-or-v1-your-actual-api-key-here
OPENROUTER_MODEL=mistralai/mistral-small-3.1-24b-instruct:free
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
```

Replace `your-openrouter-api-key-here` with your actual API key from OpenRouter.

### Step 2: Restart the Backend

```bash
cd backend
python start_server.py
```

## 🤖 Available Models

You can change the model by updating `OPENROUTER_MODEL` in `.env`:

### Free Models:
- `mistralai/mistral-small-3.1-24b-instruct:free` (Current - Recommended)
- `mistralai/mistral-7b-instruct:free`
- `google/gemma-7b-it:free`
- `meta-llama/llama-3-8b-instruct:free`

### Paid Models (Better Performance):
- `mistralai/mistral-medium`
- `anthropic/claude-3-sonnet`
- `openai/gpt-4-turbo`

See all models at: [https://openrouter.ai/models](https://openrouter.ai/models)

## ✅ Benefits of OpenRouter

1. **Free Tier**: Access to powerful models for free
2. **No Quota Issues**: Unlike OpenAI free tier
3. **Multiple Models**: Easy to switch between different AI providers
4. **Unified API**: OpenAI-compatible API format
5. **Cost Effective**: Pay-as-you-go pricing for premium models

## 🧪 Testing

After setup, test your chatbot:

```bash
python test_openai_direct.py
```

Or visit: http://localhost:3000/chat

## 🔧 Troubleshooting

### Issue: "API key not configured"
- Make sure you updated `OPENROUTER_API_KEY` in `backend/.env`
- Restart the backend server

### Issue: "Model not found"
- Check the model name is correct
- Visit [https://openrouter.ai/models](https://openrouter.ai/models) to verify

### Issue: "Insufficient credits"
- The free model should work without credits
- If using a paid model, add credits at [https://openrouter.ai/credits](https://openrouter.ai/credits)

## 📊 Monitoring Usage

- View your usage at: [https://openrouter.ai/activity](https://openrouter.ai/activity)
- Track costs and requests
- Monitor model performance

## 🎉 You're All Set!

Your chatbot is now powered by Mistral AI via OpenRouter - a free, powerful alternative to OpenAI!