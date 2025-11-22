FROM node:20-alpine AS base

# Install pnpm and openssl (for Prisma)
ENV PNPM_HOME="/pnpm"
ENV PATH="$PNPM_HOME:$PATH"
RUN corepack enable
RUN apk add --no-cache openssl

FROM base AS builder
WORKDIR /app
COPY . .
RUN pnpm install
RUN pnpm --filter database db:generate
RUN pnpm --filter api build

FROM base AS runner
WORKDIR /app
COPY --from=builder /app/apps/api/dist ./dist
COPY --from=builder /app/apps/api/package.json .
COPY --from=builder /app/node_modules ./node_modules

EXPOSE 3001
CMD ["node", "dist/main"]
