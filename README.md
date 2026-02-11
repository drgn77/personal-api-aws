# Personal API on AWS

## Project Overview
Personal API on AWS is a lightweight REST API built with **FastAPI** and deployed on an **AWS EC2 (t3.micro)** instance. 

## Tech Stack
- Python 3
- FastAPI
- Uvicorn
- Pydantic
- psutil
- pytest
- AWS EC2 (Ubuntu)
- systemd


| Method | Endpoint    | Description |
|------|-------------|-------------|
| GET  | `/health`   | Application health check |
| GET  | `/time`     | Current UTC time |
| GET  | `/version`  | Application metadata |
| GET  | `/metrics`  | CPU, RAM and disk usage |
| POST | `/echo`     | Request body validation and echo |

## AWS Deployment

Application deployed on AWS EC2 (t3.micro)

Ubuntu-based instance

Application runs as a systemd service

Environment variables loaded from .env`

## Service Management

The API is managed using systemd, which ensures:

automatic startup on server boot

automatic restart on failure

centralized logging via journalctl

## Screenshots

![Swagger Docs](assets/screen2.png)

![Systemd status](assets/screen1.png)

![Metrics](assets/screen3.png)

## Note

Project created to test ec2 AWS 