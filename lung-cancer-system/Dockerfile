
# Stage 1: Build Spring Boot application
FROM eclipse-temurin:25-jdk AS build

WORKDIR /app

COPY . .

RUN chmod +x mvnw
RUN ./mvnw -B clean package -DskipTests

# Stage 2: Run Spring Boot application
FROM eclipse-temurin:25-jre

WORKDIR /app

COPY --from=build /app/target/lung-cancer-system-0.0.1-SNAPSHOT.jar app.jar

EXPOSE 10000

ENTRYPOINT ["java", "-Xms64m", "-Xmx256m", "-XX:+UseSerialGC", "-jar", "app.jar"]
