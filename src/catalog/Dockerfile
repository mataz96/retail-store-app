# Stage 1: Build Stage (Go 1.25)
FROM golang:1.25-alpine AS builder
WORKDIR /build
RUN apk --no-cache add gcc musl-dev
# Cache Go modules first (like pom.xml in Java)
COPY go.mod go.sum ./
RUN go mod download

# Copy source code and build static binary
COPY . .
RUN CGO_ENABLED=1 GOOS=linux go build -o main main.go

# Stage 2: Runtime Stage (Tiny Alpine only - NO Go needed!)
FROM alpine:3.21
WORKDIR /app

# Create non-root user + install ca-certificates for HTTPS
RUN apk --no-cache add ca-certificates && \
    addgroup -S appgroup && adduser -S appuser -G appgroup

COPY --from=builder --chown=appuser:appgroup /build/main /app/main

ENV GIN_MODE=release
USER appuser
EXPOSE 8080

ENTRYPOINT ["/app/main"]