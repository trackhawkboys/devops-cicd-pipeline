# lightweight  image
FROM python:3.9-slim 

# Goes into app directory
WORKDIR /app

# Copy python code into app directory
COPY app.py .

# Exposing the application on port 8081
EXPOSE 8081

# Docker command.                      

CMD ["python" , "app.py"]