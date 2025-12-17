# YellBook Local Орчинд Ажиллуулах

## 1️⃣ Supabase (PostgreSQL) Холбох

Хамгийн хурдан аргаар: **Supabase**-г ашигла (бесплан PostgreSQL)

### Алхам:
1. https://supabase.com руу очоод эсвэл GitHub аккаунтаар бүртгүүлнэ
2. **New Project** дарна
   - Project Name: `yellbook`
   - Database Password: `12345678` (бүрнээ хялбар)
   - Region: `Singapore` (хамгийн ойр)
3. Дуусахыг хүлээнэ (5-10 минут)
4. **Settings** → **Database** дээр очоод Connection String хуулна:
   ```
   postgresql://postgres:[password]@[host]:[port]/postgres
   ```
5. `.env` файлд үндэслүүлнэ:
   ```
   DATABASE_URL=postgresql://postgres:[password]@[host]:5432/postgres
   ```

---

## 2️⃣ Prisma Миграцбүүлэх

`.env` файлыг шинэчилсний дараа:

```bash
npx prisma migrate deploy
```

Энэ нь **User**, **Account**, **Session** зэрэг таблицыг үүсгэнэ.

---

## 3️⃣ Серверүүдийг Эхлүүлэх

### Terminal 1: API сервер
```bash
npm run dev:api
```
Байршил: `http://localhost:3001`

### Terminal 2: Web сервер  
```bash
npm run dev:web
```
Байршил: `http://localhost:3000`

---

## 4️⃣ Нэвтрэх

1. http://localhost:3000 хаарна
2. **GitHub-ээр нэвтрэх** дарна
3. Дуусдаг 🎉

---

## ⚠️ Асуудал Үүсэх Үед

### "Authentication failed" гарвал:
- ✅ `.env` дээр `DATABASE_URL` зөв байна
- ✅ Supabase connection сүүлчилсэн
- ✅ `npx prisma migrate deploy` гүйсэн

### "Cannot connect to database" гарвал:
- Supabase руу орж project статусыг шалгана
- PostgreSQL 16-г сонгосон эсэхийг баталгаажуулна

---

## 📝 .env файлын жишээ

```dotenv
DATABASE_URL=postgresql://postgres:your_password@your_host:5432/postgres
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=TkMnRZaZCp370yyDNo2DYEYkIAK3D8U+qZTXOprj5YQ=
JWT_SECRET=TkMnRZaZCp370yyDNo2DYEYkIAK3D8U+qZTXOprj5YQ=
GITHUB_ID=Ov23liop79G4zXAGScKW
GITHUB_SECRET=c79b305702828433323c7d262aa98df2929d8198
NEXT_PUBLIC_BACKEND_URL=http://localhost:3001
INTERNAL_BACKEND_URL=http://localhost:3001
```
