# UE-AD-A1-REST

This project implements a microservices-based system composed of four independent services: movies, users, schedules, and bookings.
The goal is to demonstrate an architecture using REST communication protocols, fully containerized with Docker.

---

## Architecture

The application is split into four distinct services:

### Movie Service (REST + Flask)

Provides movie and actor information through a REST API.
Data is stored locally in JSON files.

### Booking Service (REST + Flask)

Manages booking operations.
Uses a REST API.

### User Service (REST + Flask)

Classic REST API managing user data.

### Schedule Service (REST + Flask)

Provides available movie schedules through a REST API.
The schedule data is stored in a JSON file.

Each service is fully isolated, has its own codebase and Dockerfile, and can be built or run independently.

---

## Structure

```
.
├── movie/             # GraphQL service for movies and actors, includes gRPC client
├── booking/           # GraphQL service for bookings, includes gRPC client
├── user/              # REST service for user management + OpenAPI specs
├── schedule/          # gRPC service providing schedule information
├── insomnia.yml       # Insomnia collection for API testing
├── docker-compose.yml # Orchestrates microservices
└── requirements.txt   # Python dependencies
```

Each service contains:

- a Python application (`*.py`)
- schema file (OpenAPI YAML…)
- a `data/` folder with its local JSON data
- a `Dockerfile` for building the service container

---

## Deployment with Docker

### Requirements

You must have:

- Docker installed
- Docker Compose installed

### Build all images

```
docker compose build
```

### Start all services

```
docker compose up -d
```

### Stop all services

```
docker compose down
```

---

## Typical Endpoints

| Service  | Protocol | Port | Description                  |
| -------- | -------- | ---- | ---------------------------- |
| Movie    | GraphQL  | 3001 | Movie and actor queries      |
| Schedule | gRPC     | 3002 | Schedule information service |
| Booking  | GraphQL  | 3003 | Booking operations           |
| User     | REST     | 3004 | User management              |

---

## Authors

Project created by:

- **Thomas BATISTA**
- **Youmna ABBOUBI**

This project was developed **as part of our academic studies** and **is not intended for commercial use**.
