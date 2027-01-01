# Review-only status

This legacy deployment guide is retained for reference only. Do not execute it for a public/live environment. Current code is a synthetic frontend preview and scoped backend prototype; real student records, provider features and production deployment are not authorized or verified. See the README for the local synthetic-only setup.

---

# Production Deployment Guide

## Prerequisites
- Docker & Docker Compose
- PostgreSQL (if not using Docker)
- Redis (if not using Docker)
- Domain name with SSL certificate (for production)

## Step 1: Environment Configuration

1. Copy the example environment file:
   ```bash
   cd backend
   cp .env.example .env
   ```

2. Update `.env` with production values:
   ```bash
   # Generate a secure secret key
   SECRET_KEY=<generate-a-secure-random-string>
   
   # Update database URL for production
   DATABASE_URL=postgresql://prod_user:prod_password@db:5432/studenthub_prod
   
   # Set environment
   ENVIRONMENT=production
   
   # Update CORS origins
   BACKEND_CORS_ORIGINS=["https://yourdomain.com"]
   ```

## Step 2: Database Migrations

1. Run Alembic migrations:
   ```bash
   cd backend
   alembic upgrade head
   ```

2. Create admin user (run Python script):
   ```python
   from app.db.init_db import init_db
   from app.db.session import AsyncSessionLocal
   
   async def main():
       async with AsyncSessionLocal() as db:
           await init_db(db)
   
   import asyncio
   asyncio.run(main())
   ```

## Step 3: Docker Deployment

1. Build and start services:
   ```bash
   docker-compose up --build -d
   ```

2. Check logs:
   ```bash
   docker-compose logs -f
   ```

3. Verify health:
   ```bash
   curl http://localhost:8000/health
   ```

## Step 4: Production Checklist

- [ ] Environment variables configured
- [ ] Database migrations run
- [ ] Admin user created
- [ ] HTTPS/SSL configured
- [ ] CORS origins updated
- [ ] Firewall rules configured
- [ ] Backup strategy in place
- [ ] Monitoring/logging configured

## Default Credentials

**Admin User:**
- Email: `admin@studenthub.com`
- Password: `admin123`

> [!CAUTION]
> **Change the admin password immediately after first login!**

## Troubleshooting

### Database Connection Issues
```bash
# Check if database is running
docker-compose ps

# View database logs
docker-compose logs db
```

### Frontend Can't Connect to Backend
- Verify `NEXT_PUBLIC_API_URL` in frontend environment
- Check CORS settings in backend `.env`
- Ensure backend is accessible from frontend

### Migrations Fail
```bash
# Reset migrations (CAUTION: destroys data)
alembic downgrade base
alembic upgrade head
```
