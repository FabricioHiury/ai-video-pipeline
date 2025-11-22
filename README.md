# StoryWeaver 🎥✨

StoryWeaver is an AI-powered SaaS platform that automatically generates short videos from a simple text theme. It orchestrates a team of AI agents (Screenwriter, Art Director, Narrator) to script, visualize, and narrate stories, assembling them into a final video file.

## 🏗 Architecture

The project is built as a monorepo using **Turborepo** and **pnpm workspaces**.

- **Frontend**: Next.js 15 (App Router), TailwindCSS, Shadcn/UI, TanStack Query.
- **Backend (Orchestrator)**: NestJS, Prisma (PostgreSQL), BullMQ (Redis).
- **AI Engine (Worker)**: Python 3.11, FastAPI, CrewAI, LangChain, MoviePy.
- **Infrastructure**: Docker Compose (Postgres, Redis, MinIO).

## 📂 Project Structure

```
.
├── apps/
│   ├── web/            # Next.js Frontend
│   ├── api/            # NestJS Backend API
│   └── ai-engine/      # Python AI Worker
├── packages/
│   ├── ui/             # Shared UI components
│   ├── database/       # Prisma schema and client
│   └── types/          # Shared TypeScript types
├── docker-compose.yml  # Infrastructure orchestration
└── turbo.json          # Build pipeline config
```

## 🚀 Getting Started

### Prerequisites

- **Node.js**: v24
- **pnpm**: v9+
- **Docker & Docker Compose**
- **Python**: v3.11+ (for local AI engine dev)
- **OpenAI API Key** (for DALL-E 3 and TTS)

### 1. Installation

Install dependencies for all workspaces:

```bash
pnpm install
```

### 2. Environment Variables

Create `.env` files for each service based on the examples below.

**`apps/api/.env`**:
```env
DATABASE_URL="postgresql://user:password@localhost:5432/storyweaver?schema=public"
JWT_SECRET="your-super-secret-jwt-key"
REDIS_HOST="localhost"
REDIS_PORT=6379
```

**`apps/web/.env.local`**:
```env
NEXT_PUBLIC_API_URL="http://localhost:3001"
```

**`apps/ai-engine/.env`**:
```env
OPENAI_API_KEY="sk-..."
REDIS_HOST="localhost"
REDIS_PORT=6379
API_URL="http://host.docker.internal:3001" # Use host.docker.internal if running in Docker
```

### 3. Running with Docker (Recommended)

The easiest way to run the full stack is via Docker Compose.

```bash
# Build and start all services
docker-compose up -d --build
```

Access the services:
- **Frontend**: [http://localhost:3000](http://localhost:3000)
- **API Docs**: [http://localhost:3001/api/docs](http://localhost:3001/api/docs)
- **MinIO Console**: [http://localhost:9001](http://localhost:9001) (User/Pass: `minioadmin`)

### 4. Running Locally (Development)

If you prefer to run services individually:

**Infrastructure**:
```bash
docker-compose up -d postgres redis minio
```

**API**:
```bash
cd apps/api
pnpm prisma migrate dev # Run migrations first
pnpm dev
```

**Web**:
```bash
cd apps/web
pnpm dev
```

**AI Engine**:
```bash
cd apps/ai-engine
pip install .
python src/worker.py
```

## 🛠 Features

- **Authentication**: Secure JWT auth with Argon2 password hashing.
- **Project Management**: Create and track video generation projects.
- **Real-time Status**: Polling-based UI updates for each generation step.
- **AI Crew**:
    - 📝 **Screenwriter**: Writes the script.
    - 🎨 **Art Director**: Generates DALL-E 3 images.
    - 🎙️ **Narrator**: Generates voiceovers.
- **Video Assembly**: Stitches images and audio into an MP4 file.
