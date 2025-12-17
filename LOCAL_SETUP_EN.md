# YellBook Local Development Setup

## Choose One Database Option:

### Option A: Supabase (Recommended - Fastest ⚡)
**Time:** 5 minutes | **Cost:** Free

1. Go to https://supabase.com
2. Sign up with GitHub (click "Create a new project")
3. Enter:
   - **Project name:** yellbook
   - **Database password:** 12345678
   - **Region:** Singapore (ap-southeast-1)
4. Wait 2-3 minutes
5. Go to **Settings** → **Database**
6. Copy entire Connection String
7. Update `.env` file's `DATABASE_URL` line

**Example format:**
```
DATABASE_URL=postgresql://postgres:PASSWORD@db.abcdefg.supabase.co:5432/postgres
```

---

### Option B: PostgreSQL Local Installation
**Time:** 10-15 minutes | **Cost:** Free

1. Download: https://www.postgresql.org/download/windows/
2. Run installer, set password to `12345678`
3. Verify installation:
   ```powershell
   psql --version
   ```
4. Create database:
   ```powershell
   psql -U postgres -c "CREATE USER yellbook WITH PASSWORD '12345678';"
   psql -U postgres -c "CREATE DATABASE yellbook OWNER yellbook;"
   ```
5. `.env` already has: `DATABASE_URL=postgresql://yellbook:12345678@localhost:5432/yellbook`

---

### Option C: Docker (If Docker Desktop installed)
```powershell
docker-compose up -d postgres redis
```
Then wait 30 seconds and skip to "Run Migrations" step.

---

## After Choosing Database:

### Step 1: Update .env (if needed)
Edit `.env` file and set `DATABASE_URL` correctly.

### Step 2: Run Migrations
```powershell
npx prisma migrate deploy
```

### Step 3: Start Servers (in separate terminals)

**Terminal 1 - API Server:**
```powershell
npm run dev:api
```
Should show: `Listening on port 3001`

**Terminal 2 - Web Server:**
```powershell
npm run dev:web
```
Should show: `Ready in...` (Next.js compiled)

### Step 4: Test Login
1. Open http://localhost:3000
2. Click **GitHub-ээр нэвтрэх** (GitHub Sign In)
3. Should redirect to GitHub OAuth
4. Approve access
5. Should redirect back and show dashboard ✅

---

## Troubleshooting

### "Validation Error: URL must start with postgresql://"
- ✅ DATABASE_URL is empty or malformed
- ✅ Check `.env` file for DATABASE_URL line

### "Cannot connect to database"
- Supabase: Check connection string is correct (copy from Supabase dashboard)
- PostgreSQL: Run `psql -U yellbook -d yellbook -h localhost` to test
- Docker: Run `docker ps` to verify postgres container is running

### "Authentication failed" on login
- Likely database connection working! Check browser console for specific error
- Contact support if persists

---

## Which option are you going with?
Reply with: **A**, **B**, or **C**
