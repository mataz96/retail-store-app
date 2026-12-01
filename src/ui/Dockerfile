# Stage 1: Build Stage (JDK 21 + Maven)
FROM maven:3.9-eclipse-temurin-21-alpine AS builder
WORKDIR /build

COPY pom.xml .
RUN mvn dependency:go-offline -B

COPY src ./src
RUN mvn package -DskipTests -B

# Stage 2: Runtime Stage (Lightweight JRE 21)
FROM eclipse-temurin:21-jre-alpine
WORKDIR /app

RUN addgroup -S appgroup && adduser -S appuser -G appgroup

COPY --from=builder --chown=appuser:appgroup /build/target/ui-*.jar /app/app.jar

ENV SPRING_PROFILES_ACTIVE=prod
USER appuser
EXPOSE 8080

ENTRYPOINT ["java", "-jar", "/app/app.jar"]