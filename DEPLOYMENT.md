# Deploy: Frontend (Vercel) + Backend (Render)

Deploy the Todo app with **frontend on Vercel** and **backend on Render**, using **Neon** as the database.

---

## 1. Deploy Backend on Render

### 1.1 Create Web Service

1. Go to [Render Dashboard](https://dashboard.render.com/) → **New** → **Web Service**.
2. Connect your Git repository (e.g. GitHub).
3. Configure:
   - **Name:** `todo-phase3-api` (or any name).
   - **Region:** Choose one (e.g. Oregon).
   - **Root Directory:** `backend`
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python start_server.py`

### 1.2 Environment Variables (Render)

In the service **Environment** tab, add:

| Key | Value | Notes |
|-----|--------|--------|
| `DATABASE_URL` | Your Neon URL | From Neon dashboard, include `?sslmode=require` |
| `JWT_SECRET` | (generate) | e.g. `openssl rand -hex 32` |
| `BETTER_AUTH_SECRET` | (generate) | Same as frontend; e.g. `openssl rand -hex 32` |
| `OPENROUTER_API_KEY` | Your key | From https://openrouter.ai/keys |
| `CORS_ORIGINS` | Your Vercel URL | See step 2.2 below (add after frontend is deployed) |
| `ENV` | `production` | Optional; disables reload |

### 1.3 Deploy

Click **Create Web Service**. Render will build and start the backend. Note the service URL, e.g.:

- `https://todo-phase3-api.onrender.com`

Use this as the **backend base URL** for the frontend (e.g. `https://todo-phase3-api.onrender.com/api`).

---

## 2. Deploy Frontend on Vercel

### 2.1 Create Project

1. Go to [Vercel](https://vercel.com) → **Add New** → **Project**.
2. Import the same Git repository.
3. Configure:
   - **Root Directory:** `frontend` (click **Edit** and set to `frontend`).
   - **Framework Preset:** Next.js (auto-detected).
   - **Build Command:** `npm run build` (default).
   - **Output Directory:** (leave default).

### 2.2 Environment Variables (Vercel)

In **Settings** → **Environment Variables**, add:

| Key | Value | Environment |
|-----|--------|-------------|
| `NEXT_PUBLIC_API_URL` | `https://YOUR-RENDER-URL.onrender.com/api` | Production, Preview |
| `NEXT_PUBLIC_API_BASE_URL` | Same as above | Production, Preview |

Replace `YOUR-RENDER-URL` with your actual Render service URL (e.g. `todo-phase3-api`).

Optional (if you use Better Auth / secrets):

- `BETTER_AUTH_SECRET` – same value as on Render.

### 2.3 Add Backend CORS for Vercel URL

After the first Vercel deploy, copy your frontend URL, e.g.:

- `https://todo-phase3-xxx.vercel.app`

In **Render** → your service → **Environment**, set or update:

- `CORS_ORIGINS` = `https://todo-phase3-xxx.vercel.app`

(Add multiple origins comma-separated if you use preview URLs, e.g. `https://*.vercel.app` is not supported; add each origin or use a single production URL.)

Redeploy the backend after changing env vars.

### 2.4 Deploy

Click **Deploy**. Vercel will build and host the frontend. Your app will be live at the Vercel URL.

---

## 3. Optional: Use Render Blueprint (render.yaml)

If you prefer to use a Blueprint:

1. In Render, **New** → **Blueprint**.
2. Connect the repo; Render will read `render.yaml` at the repo root.
3. Set the required **secret** env vars (e.g. `DATABASE_URL`, `OPENROUTER_API_KEY`, `CORS_ORIGINS`) in the dashboard; the blueprint references them with `sync: false`.
4. After the frontend is on Vercel, set `CORS_ORIGINS` to your Vercel URL and redeploy.

---

## 4. Checklist

- [ ] Neon database created; `DATABASE_URL` in Render includes `?sslmode=require`.
- [ ] Backend deployed on Render; health check: `https://YOUR-RENDER-URL.onrender.com/health`.
- [ ] Frontend env on Vercel: `NEXT_PUBLIC_API_URL` and `NEXT_PUBLIC_API_BASE_URL` point to `https://YOUR-RENDER-URL.onrender.com/api`.
- [ ] `CORS_ORIGINS` on Render set to your Vercel frontend URL (and redeploy backend).
- [ ] `JWT_SECRET` and `BETTER_AUTH_SECRET` are strong and consistent where required.

---

## 5. Notes

- **Render free tier:** Service may spin down after inactivity; first request can be slow (cold start).
- **Neon:** Free tier is suitable for this app; ensure `DATABASE_URL` is set in Render.
- **HTTPS:** Both Vercel and Render serve over HTTPS; use `https://` in API URLs and CORS.
