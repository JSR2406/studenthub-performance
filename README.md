# 🎓 Student Performance Hub

A comprehensive, full-stack student performance management platform with AI-powered features, knowledge management, and productivity tools.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Next.js](https://img.shields.io/badge/next.js-16.0-black.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)

## ✨ Features

### 🔐 Authentication & User Management
- Secure JWT-based authentication
- User registration and login
- Password hashing with bcrypt
- Protected routes and role-based access

### 📊 Dashboard
- Real-time GPA tracking
- Assignment overview
- Study hours monitoring
- Recent activity feed
- Performance analytics

### 📝 Task Planner
- Create and manage tasks
- Mark tasks as complete
- Progress tracking
- Persistent storage with PostgreSQL

### 📚 Knowledge Vault (RAG)
- Upload and store documents (TXT, PDF, MD)
- AI-powered semantic search
- Vector embeddings with ChromaDB
- Document retrieval and Q&A

### 🔗 Integrations
- Google Drive sync (OAuth ready)
- GitHub integration
- Notion connector
- Extensible integration framework

### 🤖 AI Assistant
- Chat interface
- Context-aware responses
- Knowledge base integration

## 🛠️ Tech Stack

### Backend
- **Framework**: FastAPI
- **Database**: PostgreSQL
- **Cache**: Redis
- **Vector DB**: ChromaDB
- **ORM**: SQLAlchemy (async)
- **Migrations**: Alembic
- **Authentication**: JWT (python-jose)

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
git clone https://github.com/YOUR_USERNAME/studenthub-performance.git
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

### Default Credentials
- **Email**: `admin@studenthub.com`
- **Password**: `admin123`

> ⚠️ **Important**: Change the admin password immediately after first login!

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
SECRET_KEY=your-secret-key-here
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
| `/api/v1/dashboard/stats` | GET | Dashboard statistics |
| `/api/v1/planner/` | GET/POST | Task management |
| `/api/v1/knowledge/upload` | POST | Upload documents |
| `/api/v1/knowledge/search` | POST | Search knowledge base |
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
cd frontend
npm install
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
