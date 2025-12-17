# PostgreSQL 16 Windows Install Guide

## Step 1: Download PostgreSQL
1. Go to: https://www.postgresql.org/download/windows/
2. Click **"Download the installer"**
3. Download **PostgreSQL 16** (Latest stable)
4. File: `postgresql-16.x-x-windows-x64.exe` (~180 MB)

## Step 2: Run Installer
1. Double-click the `.exe` file
2. Click **Next** through the welcome
3. **Installation Directory:** Keep default `C:\Program Files\PostgreSQL\16`
4. **Select Components:** Keep all checked (PostgreSQL Server, pgAdmin, CLI tools, etc.)
5. **Password for postgres user:** 
   - Enter: **12345678**
   - Confirm: **12345678**
6. **Port:** Keep default **5432**
7. **Locale:** Use default
8. Click **Next** → **Install** (takes 2-3 minutes)
9. ✅ **Finish** (uncheck "Launch Stack Builder")

## Step 3: Verify Installation
Open PowerShell and run:
```powershell
psql --version
```
Should show: `psql (PostgreSQL) 16.x`

## Step 4: Create Database & User
Open PowerShell and run these commands:

```powershell
# Connect as postgres superuser
psql -U postgres

# In the psql prompt, create user:
CREATE USER yellbook WITH PASSWORD '12345678';

# Create database:
CREATE DATABASE yellbook OWNER yellbook;

# List databases (verify):
\l

# Exit:
\q
```

**Expected output:**
```
CREATE ROLE
CREATE DATABASE
```

## Step 5: Test Connection
```powershell
psql -U yellbook -d yellbook -h localhost
```

Should connect successfully. Type `\q` to exit.

## ✅ Done!
PostgreSQL is now running on `localhost:5432` with:
- **User:** yellbook
- **Password:** 12345678
- **Database:** yellbook
- **Connection String:** `postgresql://yellbook:12345678@localhost:5432/yellbook`

Your `.env` file already has this! Now go back and run:
```powershell
npm run dev:api
```

Let me know when PostgreSQL is installed and I'll start the servers!
