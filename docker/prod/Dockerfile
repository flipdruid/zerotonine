# Stage 1: Base build stage
FROM python:3.13-slim AS builder

RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    libjpeg-dev \
    zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

#Create the app directory
RUN mkdir /app

# Set the working directory
WORKDIR /app

# Set environment variables to optimize Python behavior in Docker

# Prevent Python from writing .pyc files to disk
ENV PYTHONDONTWRITEBYTECODE=1

# Ensure Python output is sent straight to terminal (e.g., for logging)
ENV PYTHONUNBUFFERED=1

# Install system dependencies first for caching benefits
RUN pip install --upgrade pip
COPY /requirements/base.txt /app/requirements/
RUN pip install --no-cache-dir -r requirements/base.txt

# Copy the entire project directory into the container
COPY . /app

# Command to run the Django server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# Stage 2: Production stage
FROM python:3.13-slim 

# RUN useradd -m appuser && \
#     mkdir /app && \
#     chown -R appuser /app

# ... other build commands
ARG UID=1000  # Default UID
ARG GID=1000  # Default GID

# Create a non-root user
RUN addgroup --gid $GID appgroup && adduser --system --uid $UID --ingroup appgroup appuser \
    && mkdir -p /app/staticfiles \
    && chown -R appuser:appgroup /app

# RUN useradd -m appuser && \
    # mkdir -p /app/staticfiles && \
    # chown -R appuser:appuser /app

# Copy the Python dependencies from the builder stage
COPY --from=builder /usr/local/lib/python3.13/site-packages/ /usr/local/lib/python3.13/site-packages/
COPY --from=builder /usr/local/bin/ /usr/local/bin/

# Set the working directory
WORKDIR /app

# Copy the application code
# COPY --chown=appuser:appuser . .
RUN chown -R appuser:appgroup /app

# Set environment variables to optimize Python behavior in Docker
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Switch to the non-root user


# Copy the entrypoint script into the container
COPY ./entrypoint.prod.sh /app/entrypoint.prod.sh

# Make entrypoint script executable
RUN chmod +x /app/entrypoint.prod.sh

USER appuser

# Collect static files at build time
# RUN python manage.py collectstatic --noinput

# Expose the application port
EXPOSE 8000

# Start the application using Gunicorn
ENTRYPOINT ["/app/entrypoint.prod.sh"]  