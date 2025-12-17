# 🎯 YellBook - Хурдан Лавлах Хүснэгт

## 🚀 Эхлүүлэх (5 минут)

```powershell
# 1. Хамааралтыг суулгах
npm install

# 2. Өгөгдлийн сан үүсгэх  
npx prisma migrate deploy

# 3. Сервер эхлүүлэх (2 терминалд)
npm run dev:web    # Веб: http://localhost:3000
npm run dev:api    # API: http://localhost:3001
```

---

## 📁 Төслийн Байгуулалт

```
yellbook/
├── apps/
│   ├── api/              ⚡ Fastify API сервер
│   │   ├── src/app/      → Express middleware-ийн адил
│   │   ├── prisma/       → ORM схем + миграци
│   │   └── main.ts       → Сервер эхлэх цэг
│   │
│   └── web/              💻 Next.js веб apп
│       ├── src/app/      → Хуудасууд
│       ├── src/lib/      → Утилис + Prisma клиент
│       └── next.config.js
│
├── libs/
│   ├── config/           ⚙️ Дөхөлтийн цэгүүдийн тохиргоо
│   └── types/            📝 TypeScript төрлүүдийн сан
│
├── k8s/                  ☸️ Kubernetes манифестүүд
├── .github/workflows/    🔄 GitHub Actions CI/CD
├── docker-compose.yml    🐳 Docker орчин
└── .env                  🔐 Хохирхуулах утгууд
```

---

## 🌐 API Дахь Endpoint-үүд

```
GET  /health                  ✅ Сервер сайнаар ажилж байгаа эсэх шалгалт
POST /api/yellow-books        📖 Жолооны номын оруулгу үүсгэх
GET  /api/yellow-books/:id    📖 Жолооны номын оруулгу авах
PUT  /api/yellow-books/:id    📖 Жолооны номын оруулгу засах
DELETE /api/yellow-books/:id  📖 Жолооны номын оруулгу устгах
```

---

## .env Файлын Нээлттэй Гарын Авлага

```dotenv
# ===== ӨГӨГДЛИЙН САН =====
DATABASE_URL=postgresql://user:password@host:5432/db
POSTGRES_USER=yellbook
POSTGRES_PASSWORD=12345678
POSTGRES_DB=yellbook
POSTGRES_PORT=5432

# ===== СЕРВЕР ХОЛБОЛТ =====
NEXT_PUBLIC_BACKEND_URL=http://api:3001
INTERNAL_BACKEND_URL=http://api:3001

# ===== GITHUB OAUTH (Нүүрэлгэнэ) =====
GITHUB_ID=Ov23liop79G4zXAGScKW
GITHUB_SECRET=c79b305702828433323c7d262aa98df2929d8198
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=TkMnRZaZCp370yyDNo2DYEYkIAK3D8U+qZTXOprj5YQ=

# ===== Redis (Кеш) =====
REDIS_HOST=redis
REDIS_PORT=6379

# ===== AI (OpenAI) =====
OPENAI_API_KEY=sk-xxxxx...

# ===== Орчин =====
NODE_ENV=development  # or production
```

---

## 🔥 Ихэнхи ашигласан Командууд

```powershell
# Суулгалт
npm install                        # Модули суулгах
npm install @yellbook/types        # Тусгай модуль суулгах
npm update                         # Бүх модуль шинэчлэх

# Хөгжүүлэлт
npm run dev:api                    # API хөгжүүлэлт
npm run dev:web                    # Веб хөгжүүлэлт
npm run dev                        # Аль аль сервер (API)

# Үүргүүлэлт
npm run build                      # Үйлдвэр сонголтын сорилт
npm start                          # Үйлдвэр сервер эхлүүлэх

# Prisma (өгөгдлийн сан)
npx prisma generate               # Prisma клиент үүсгэх
npx prisma migrate dev --name xxx # Миграци үүсгэх
npx prisma db seed                # Семен өгөгдөл оруулах
npx prisma studio                 # GUI цэнэглэгдлийн үл
npx prisma migrate reset          # Сангийг үнэхээр эргүүлэх

# Lint & Type check
npm run lint                       # Кодын чанар шалгалт
npm run typecheck                  # TypeScript төрлийн шалгалт

# Docker
docker-compose up -d               # Орчныг эхлүүлэх
docker-compose down                # Орчныг унтраах
docker-compose logs api            # Log-ыг үзэх

# Git
git add .                          # Өөрчлөлтүүдийг хэвлэх
git commit -m "message"            # Коммит хийх
git push origin main               # Main салаа送push хийх
git pull origin main               # Main салаа авах

# AWS
aws configure                      # AWS бүрэтгэл хийх
aws sts get-caller-identity        # AWS хөмрөг шалгалт
aws ecr get-repositories           # ECR репозиториуудыг харуулах
```

---

## ⚡ Хурдан Засавал Сорилтүүд

| Асуудал | Шийдэл |
|---------|--------|
| PORT 3000 ашигласан | `lsof -i :3000` → `kill -9 <PID>` |
| Prisma алдаа | `npx prisma generate` → `npm install` |
| PostgreSQL холболт | Docker эхлүүлэх: `docker-compose up -d db` |
| Node модули эргүүлэх | `rm -rf node_modules package-lock.json` → `npm install` |
| .env олдсонгүй | Өрнөө: `.env.example` → `.env` копи |

---

## 🛡️ Найдвартай Практик

### ✅ ЗӨВТЭЙ:
```bash
# 1. .env файлыг .gitignore-д өгөг:
echo ".env" >> .gitignore

# 2. GitHub Secrets ашигла:
gh secret set OPENAI_API_KEY --body "sk-..."

# 3. Хувь хүнийг өгөгдлийн сан ашигла:
DATABASE_URL=postgresql://user@localhost/db_local

# 4. Бүр хүнээлэн .env.local үүсгэ:
# .env = Жишээ
# .env.local = Хувь хүнийн утгууд
```

### ❌ БУРУУГДАХГҮЙ:
```bash
# Хүүхэлгүүрүүдийг GitHub-д оруулахгүй:
OPENAI_API_KEY=...
GITHUB_SECRET=...
JWT_SECRET=...
DATABASE_URL=...
AWS_SECRET_ACCESS_KEY=...
```

---

## 🔗 Холбоосууд

| Нэр | URL |
|------|-----|
| GitHub Repo | https://github.com/Baterdene23/yellbook |
| Веб apп (dev) | http://localhost:3000 |
| API (dev) | http://localhost:3001 |
| AWS Console | https://console.aws.amazon.com |
| GitHub Actions | https://github.com/Baterdene23/yellbook/actions |
| Prisma Docs | https://www.prisma.io/docs |
| Next.js Docs | https://nextjs.org/docs |

---

## 📞 Асуулт Гаргах

- 📧 Эмэйл: dev@yellbook.mn
- 💬 Issues: https://github.com/Baterdene23/yellbook/issues  
- 🐛 Bug Report: https://github.com/Baterdene23/yellbook/issues/new?labels=bug
- 💡 Feature Request: https://github.com/Baterdene23/yellbook/issues/new?labels=enhancement

---

**Хүслэх сүүлийн өөрчлөлт: 2025-12-17**
