# Async Job Processing System

A scalable backend application built with **FastAPI**, **Celery**, **Redis**, and **PostgreSQL** for asynchronous job processing. The system allows users to submit jobs, process them asynchronously using worker processes, monitor execution, handle retries, manage failed jobs through a Dead Letter Queue, and receive live job updates via WebSockets.

---

# Features

## Core Features

- Job Submission API
- Asynchronous Job Processing
- Priority-based Queue Management
- Retry Mechanism
- Independent Worker System
- Job Monitoring Dashboard APIs
- Structured Logging
- Error Handling

## Bonus Features

- WebSocket-based Live Job Updates
- Dead Letter Queue
- Job Cancellation
- Scheduled Job Support (Schema Ready)
- Rate Limiting
- Docker Configuration

---

# Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.12 | Programming Language |
| FastAPI | REST API Framework |
| PostgreSQL | Database |
| SQLAlchemy | ORM |
| Alembic | Database Migration |
| Celery | Background Task Queue |
| Redis | Message Broker & Pub/Sub |
| Pydantic | Request/Response Validation |
| WebSocket | Live Job Updates |
| SlowAPI | Rate Limiting |
| Docker | Containerization |

---

# Project Structure

```
backend/
│
├── alembic/
│
├── app/
│   ├── core/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   ├── routes/
│   ├── schemas/
│   ├── workers/
│   ├── websocket/
│   ├── queue/
│   ├── uploads/
│   └── main.py
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# Architecture Overview

The project follows a layered Clean Architecture to separate business logic from API and database operations.

```
                Client
                   │
                   ▼
             FastAPI Routes
                   │
                   ▼
              Service Layer
                   │
                   ▼
           Repository Layer
                   │
                   ▼
             PostgreSQL Database

                   │
                   ▼
            Queue Manager
                   │
                   ▼
                Redis Queue
                   │
                   ▼
             Celery Workers
                   │
                   ▼
        Task Processing & Status Update
                   │
                   ▼
             Redis Pub/Sub
                   │
                   ▼
         WebSocket Live Updates
```

---

# Queue Processing Flow

## Step 1

Client submits a job using

```
POST /jobs
```

---

## Step 2

FastAPI validates the request using Pydantic schema.

---

## Step 3

The job is stored in PostgreSQL with status:

```
Pending
```

---

## Step 4

QueueManager selects queue based on priority.

Example:

```
High
Medium
Low
```

---

## Step 5

Celery sends the task into Redis queue.

---

## Step 6

Worker listens to its assigned queue.

```
High Queue
Medium Queue
Low Queue
```

---

## Step 7

Worker processes the job asynchronously.

Status changes:

```
Pending
↓

Running
↓

Completed
```

If processing fails:

```
Pending
↓

Running
↓

Retry
↓

Failed
↓

Dead Letter Queue
```

---

## Step 8

Worker updates database status.

---

## Step 9

Worker publishes Redis Pub/Sub event.

Example:

```json
{
    "job_id": 15,
    "status": "completed"
}
```

---

## Step 10

WebSocket subscribers instantly receive updates.

---

# Worker Design Explanation

Workers run independently from the FastAPI application.

Responsibilities include:

- Fetch jobs from Redis queue
- Process tasks asynchronously
- Execute appropriate task handler
- Update database status
- Retry failed jobs
- Store retry logs
- Move permanently failed jobs to Dead Letter Queue
- Publish live updates via Redis Pub/Sub

Each worker performs the following lifecycle:

```
Receive Job

↓

Validate Job

↓

Check Cancellation

↓

Running

↓

Execute Task Handler

↓

Completed
```

If an exception occurs:

```
Running

↓

Increment Retry Count

↓

Retry Available?

       Yes
        │
        ▼
Requeue Job

       No
        │
        ▼
Move to Dead Letter Queue
```

---

# Priority Queue Design

Three queues are implemented.

```
High Priority

Medium Priority

Low Priority
```

Queue Manager maps job priority to Redis queue.

```
High
↓

high_priority

Medium
↓

medium_priority

Low
↓

low_priority
```

---

# Retry Mechanism

Failed jobs are automatically retried.

Retry flow:

```
Job Failed

↓

Increment Retry Count

↓

Retry Log Created

↓

Retry Scheduled

↓

Worker Executes Again
```

Maximum retry count is configurable.

---

# Dead Letter Queue

Jobs exceeding maximum retry attempts are moved to the Dead Letter Queue.

Stored information:

- Job ID
- Payload
- Failure Reason
- Failed Time

This allows later inspection of permanently failed jobs.

---

# Live Job Updates

The application uses Redis Pub/Sub and WebSockets.

Worker publishes:

```
Running

Completed

Failed

Cancelled
```

Clients connected to

```
ws://localhost:8000/ws/jobs
```

receive updates instantly.

Example:

```json
{
    "job_id": 18,
    "status": "running"
}
```

---

# Job Status Lifecycle

```
Pending
   │
   ▼
Running
   │
   ├────────► Completed
   │
   └────────► Failed
                    │
                    ▼
              Retry Available
                    │
             ┌──────┴──────┐
             ▼             ▼
         Retry        Dead Letter Queue
```

Cancelled jobs:

```
Pending

↓

Cancelled
```

---

# Dashboard APIs

Dashboard provides:

- Total Jobs
- Pending Jobs
- Running Jobs
- Completed Jobs
- Failed Jobs
- Queue Statistics
- Recent Jobs

---

# Rate Limiting

Rate limiting is implemented using SlowAPI.

Example limits:

| Endpoint | Limit |
|----------|-------|
| Create Job | 5 requests/minute |
| Get Jobs | 20 requests/minute |
| Dashboard | 30 requests/minute |

---

# Logging

Structured logging is implemented.

Logs include:

- Job Started
- Job Completed
- Retry Scheduled
- Retry Failed
- Worker Errors
- API Requests

---

# Database

Main tables:

- jobs
- retry_logs
- dead_letter_jobs

---

# API Endpoints

## Jobs

```
POST   /jobs

GET    /jobs

GET    /jobs/{id}

PUT    /jobs/{id}/cancel
```

---

## Dashboard

```
GET /dashboard/summary

GET /dashboard/queue-stats

GET /dashboard/recent-jobs
```

---

## Retry Logs

```
GET /jobs/{id}/retry-logs
```

---

## Dead Letter Queue

```
GET /dead-letter-jobs
```

---

## WebSocket

```
ws://localhost:8000/ws/jobs
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository_url>

cd backend
```

---

## 2. Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure Environment Variables

Create a `.env` file.

Example:

```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/async_jobs

REDIS_URL=redis://localhost:6379/0

CELERY_BROKER_URL=redis://localhost:6379/0

CELERY_RESULT_BACKEND=redis://localhost:6379/0
```

---

## 5. Run Database Migration

```bash
alembic upgrade head
```

---

## 6. Start Redis

Ensure Redis server is running.

---

## 7. Start FastAPI

```bash
uvicorn app.main:app
```

---

## 8. Start Celery Worker

```bash
celery -A app.core.celery_app.celery_app worker --loglevel=info --pool=solo -Q high_priority,medium_priority,low_priority
```

---

## 9. Open Swagger

```
http://localhost:8000/docs
```

---

## 10. Connect WebSocket

```
ws://localhost:8000/ws/jobs
```

---

# Future Improvements

- Authentication & Authorization
- Worker Auto Scaling
- Scheduled Jobs using Celery Beat
- Docker-based Deployment
- Kubernetes Deployment
- Prometheus & Grafana Monitoring


