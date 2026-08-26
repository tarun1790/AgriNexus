# Multi-stage production build for AgriNexus Node.js Edge Gateway
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production

FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/node_modules ./node_modules
COPY server.js ./
COPY package.json ./

EXPOSE 3000
USER node
CMD ["node", "server.js"]
