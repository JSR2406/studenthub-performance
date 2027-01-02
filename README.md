# 🎓 Student Performance Hub

StudentHub contains an authenticated personal task-planning API and a separate public, synthetic course preview. The frontend does not connect to private records or the API. It is a reviewer demo, not an educational records system.

- The backend verifies signed, expiring user IDs against active database users and scopes task list/create/read/update/delete and dashboard counts to the authenticated owner. GPA and study hours are unavailable because no corresponding data model exists.
- Knowledge upload/search, AI assistant, unverified OAuth and unauthenticated WebSocket messaging are disabled (fail closed) until document ownership, private storage, room authorization and grounding are implemented.
- Do not submit real academic records, documents or credentials to the public preview. No grading or academic decision is automated.

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **Cache**: not connected (reserved for future work)
- **Vector DB**: not connected (ChromaDB integration reserved)
- **ORM**: SQLAlchemy (async)
- **Migrations**: Alembic
- **Authentication**: JWT (python-jose), bcrypt

### Frontend
- **Framework**: Next.js 16 (React 19)
- **Styling**: Tailwind CSS
- **Language**: TypeScript
- **State Management**: React Hooks

### DevOps
- **Containerization**: Docker & Docker Compose
- **Environment**: python-dotenv
- **Logging**: Python logging module

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local development)
- Python 3.10+ (for local development)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/JSR2406/studenthub-performance.git
cd studenthub-performance
```

2. **Set up environment variables**
```bash
cd backend
cp .env.example .env
# Edit .env with your configuration
```

3. **Start with Docker Compose**
```bash
docker-compose up --build
```

4. **Run database migrations**
```bash
docker-compose exec backend alembic upgrade head
```

5. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Account setup

No default administrator is created. Generate a random signing secret (for example `python -c "import secrets; print(secrets.token_urlsafe(48))"`) and set it in the local .env. Register synthetic accounts via the API for reviewer testing. Existing deployments with the former default account must disable or rotate it before use; the known default password is rejected.

## 📁 Project Structure

```
studenthub-performance/
├── backend/
│   ├── alembic/              # Database migrations
│   ├── app/
│   │   ├── api/              # API routes
│   │   ├── core/             # Core configuration
│   │   ├── crud/             # Database operations
│   │   ├── db/               # Database setup
│   │   ├── models/           # SQLAlchemy models
│   │   ├── schemas/          # Pydantic schemas
│   │   └── services/         # Business logic
│   ├── .env.example          # Environment template
│   ├── requirements.txt      # Python dependencies
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── app/              # Next.js pages
│   │   ├── components/       # React components
│   │   ├── services/         # API services
│   │   └── lib/              # Utilities
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
├── DEPLOYMENT.md             # Production deployment guide
└── README.md
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the `backend/` directory:

```env
# Database
DATABASE_URL=postgresql://user:password@db:5432/studenthub

# Redis
REDIS_URL=redis://redis:6379/0

# Vector Database
VECTOR_DB_HOST=vectordb

# Security
SECRET_KEY=<random-unique-secret-at-least-32-characters>
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API
PROJECT_NAME=StudentHub
API_V1_STR=/api/v1

# CORS
BACKEND_CORS_ORIGINS=["http://localhost:3000"]

# Environment
ENVIRONMENT=development
```

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/login/access-token` | POST | User login |
| `/api/v1/users/register` | POST | User registration |
| `/api/v1/dashboard/stats` | GET | Owner task counts; academic metrics unavailable |
| `/api/v1/planner/` | GET/POST | Owner-scoped task management |
| `/api/v1/knowledge/upload` | POST | Disabled (503) |
| `/api/v1/knowledge/search` | POST | Disabled (503) |
| `/health` | GET | Health check |

## 🧪 Development

### Running Locally (Without Docker)

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd studenthub-complete
npm ci
npm run dev
```

### Database Migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

## 🔒 Security Features

- ✅ JWT-based authentication
- ✅ Password hashing with bcrypt
- ✅ CORS protection
- ✅ Environment variable management
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ✅ Request validation (Pydantic)
- ✅ Global error handling
- ✅ Request logging

## 📊 Database Schema

### Users Table
- `id`: Primary key
- `email`: Unique email address
- `hashed_password`: Bcrypt hashed password
- `is_active`: Account status
- `is_superuser`: Admin flag
- `created_at`, `updated_at`: Timestamps

### Tasks Table
- `id`: Primary key
- `title`: Task description
- `is_completed`: Completion status
- `owner_id`: Foreign key to users
- `created_at`, `updated_at`: Timestamps

## 🚢 Production Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed production deployment instructions.

### Quick Production Checklist
- [ ] Update environment variables
- [ ] Set strong `SECRET_KEY`
- [ ] Configure HTTPS/SSL
- [ ] Update CORS origins
- [ ] Run database migrations
- [ ] Set up backups
- [ ] Configure monitoring
- [ ] Change default admin password

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- FastAPI for the amazing backend framework
- Next.js team for the powerful React framework
- ChromaDB for vector database capabilities
- All open-source contributors

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Built with ❤️ for students, by students**


## Verification and production blockers

The tracked runnable preview is `studenthub-complete/`; the nested `frontend` entries are gitlinks without a supplied submodule mapping. The public course cards are intentionally static; no Supabase request or live data is used. The existing frontend and backend are not yet joined by a verified authenticated session.

Run locally with fresh synthetic-only database credentials: backend requirements + `requirements-test.txt`, then `python -m pytest tests` from backend. Tests use a temporary SQLite database with real JWT verification and two synthetic account owners. Postgres migration upgrade/downgrade on an isolated staging database, production secret/credential governance, session revocation, rate limiting, security/dependency and privacy review, monitoring and load/recovery validation remain release blockers. Do not deploy this prototype to handle real student records.
