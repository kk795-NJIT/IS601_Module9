# FastAPI Calculator with PostgreSQL Database Integration

A full-stack application demonstrating Docker containerization, PostgreSQL database integration, and RESTful API design.

## 🎯 Features

- **Multi-container Docker Compose** setup with FastAPI, PostgreSQL, and pgAdmin
- **Full Database Integration** - All calculations are saved to PostgreSQL
- **RESTful API** - Comprehensive endpoints for calculations and history
- **Calculation History** - Track all calculations by user
- **FastAPI Web UI** - Interactive calculator at http://localhost:8000
- **pgAdmin Interface** - Database management at http://localhost:5050

## 🚀 Quick Start

### Prerequisites
- Docker Desktop installed
- Git

### Run the Application

```bash
# Clone repository
git clone https://github.com/kk795-NJIT/IS601_Module9.git
cd IS601_Module9

# Start all services
docker compose up --build -d

# Verify services are running
docker ps
```

## 🌐 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **Calculator UI** | http://localhost:8000 | Interactive calculator |
| **API Documentation** | http://localhost:8000/docs | Swagger UI with all endpoints |
| **pgAdmin** | http://localhost:5050 | Database management |
| **PostgreSQL** | localhost:5432 | Database (host: `db` in Docker) |

### pgAdmin Credentials
- Email: `admin@admin.com`
- Password: `admin`

### PostgreSQL Connection
- Host: `db`
- Port: `5432`
- Database: `fastapi_db`
- Username: `postgres`
- Password: `postgres`

## 📊 API Endpoints

### Calculation Operations
```bash
# Add two numbers
curl -X POST http://localhost:8000/add \
  -H "Content-Type: application/json" \
  -d '{"a": 5, "b": 3, "user_id": 1}'

# Subtract two numbers
curl -X POST http://localhost:8000/subtract \
  -H "Content-Type: application/json" \
  -d '{"a": 10, "b": 4, "user_id": 1}'

# Multiply two numbers
curl -X POST http://localhost:8000/multiply \
  -H "Content-Type: application/json" \
  -d '{"a": 6, "b": 7, "user_id": 1}'

# Divide two numbers
curl -X POST http://localhost:8000/divide \
  -H "Content-Type: application/json" \
  -d '{"a": 20, "b": 4, "user_id": 1}'
```

### Retrieve Data
```bash
# Get all calculations
curl http://localhost:8000/calculations

# Get calculations for specific user
curl http://localhost:8000/calculations/user/1

# Get all users with calculation counts
curl http://localhost:8000/users
```

## 🗂️ Project Structure

```
IS601_Module9/
├── docker-compose.yml          # Multi-container configuration
├── Dockerfile                  # FastAPI container definition
├── main.py                     # FastAPI application with database integration
├── requirements.txt            # Python dependencies
│
├── app/
│   ├── __init__.py
│   ├── database.py            # SQLAlchemy models and database setup
│   └── operations/
│       └── __init__.py        # Calculator operations (add, subtract, etc.)
│
├── sql/
│   ├── 01_create_tables.sql   # Create users and calculations tables
│   ├── 02_insert_data.sql     # Sample data insertion
│   ├── 03_query_data.sql      # Example queries
│   ├── 04_update_data.sql     # Update operations
│   ├── 05_delete_data.sql     # Delete operations
│   └── SQL_QUICK_REFERENCE.md # SQL command reference
│
├── templates/
│   └── index.html             # Web UI template
│
├── tests/                     # Test suite
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
└── README.md                  # This file
```

## 🛠️ Database Integration

### Technologies
- **SQLAlchemy** - ORM for Python
- **PostgreSQL** - Relational database
- **Docker Volumes** - Persistent data storage

### Database Schema

**Users Table**
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Calculations Table**
```sql
CREATE TABLE calculations (
    id SERIAL PRIMARY KEY,
    operation VARCHAR(20) NOT NULL,
    operand_a FLOAT NOT NULL,
    operand_b FLOAT NOT NULL,
    result FLOAT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## 🧪 Testing

### Run Tests
```bash
pytest
```

### Manual Testing with Docker
```bash
# Check containers
docker ps

# View logs
docker compose logs -f

# Access PostgreSQL CLI
docker exec -it postgres_db psql -U postgres -d fastapi_db

# View all calculations
docker exec postgres_db psql -U postgres -d fastapi_db -c "SELECT * FROM calculations;"
```

## 🛑 Stopping Services

```bash
# Stop containers (keep data)
docker compose down

# Stop containers and remove data
docker compose down -v

# Stop and remove everything
docker compose down --rmi all -v
```

## 🎓 Learning Outcomes

### CLO9: Containerization with Docker
- ✅ Multi-container Docker Compose orchestration
- ✅ Container networking and service communication
- ✅ Volume management for data persistence
- ✅ Environment variable configuration

### CLO11: SQL Database Integration
- ✅ PostgreSQL database setup and configuration
- ✅ SQLAlchemy ORM for database operations
- ✅ One-to-many relationships with foreign keys
- ✅ CRUD operations through API endpoints
- ✅ Transaction management and error handling

## 📝 Example Workflow

1. **Access the calculator UI**: http://localhost:8000
2. **Perform calculations** - Results are saved to database
3. **View history**: http://localhost:8000/calculations
4. **Manage data with pgAdmin**: http://localhost:5050
5. **Query API for specific data**: http://localhost:8000/calculations/user/1

## 🔧 Troubleshooting

### Port Already in Use
```bash
# Check what's using the port
lsof -i :5432  # PostgreSQL
lsof -i :5050  # pgAdmin
lsof -i :8000  # FastAPI

# Stop and restart
docker compose down
docker compose up -d
```

### Database Connection Issues
```bash
# Check PostgreSQL logs
docker compose logs db

# Verify database exists
docker exec postgres_db psql -U postgres -c "\l"

# Restart PostgreSQL
docker compose restart db
```

### FastAPI Not Starting
```bash
# Check application logs
docker compose logs web

# Rebuild container
docker compose down
docker compose up --build
```

## 📚 Resources

- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [FastAPI Guide](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)
- [pgAdmin Documentation](https://www.pgadmin.org/docs/)

## 👨‍💻 Author

**Student**: Kaushik Kumar (UCID : kk795)
**Course**: IS601  
**Module**: 9 - Docker and PostgreSQL Integration

## 📄 License

This project is part of IS601 coursework at NJIT.

---

**Status**: ✅ Production Ready | **Version**: 2.0.0

For questions or issues, please contact the course instructor.
