# Stage 1: Build Stage (Node 20 + Yarn 4)
FROM node:20-alpine AS builder
WORKDIR /build

# Copy Yarn 4 manifest & lockfile first for caching
COPY package.json yarn.lock .yarnrc.yml ./
COPY .yarn ./.yarn
RUN yarn install --immutable

# Copy source code, compile TypeScript to dist/, and prune devDependencies
COPY . .
RUN yarn build && \
    yarn workspaces focus --all --production

# Stage 2: Runtime Stage (Lightweight Node 20 Alpine, Non-Root)
FROM node:20-alpine
WORKDIR /app

COPY --from=builder --chown=node:node /build/node_modules ./node_modules
COPY --from=builder --chown=node:node /build/dist ./dist

ENV NODE_ENV=production
USER node
EXPOSE 8080

ENTRYPOINT ["node", "dist/main.js"]