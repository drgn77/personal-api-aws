# Personal API on AWS (FastAPI)

## Overview
A lightweight REST API deployed on AWS EC2 (t3.micro) to demonstrate backend deployment, networking, and Linux service management.

## Features
- Health endpoint
- Time endpoint
- Info endpoint (hostname + uptime)
- Echo endpoint (POST)
- Metrics endpoint (CPU/RAM/Disk)

## Tech Stack
- Python, FastAPI, Uvicorn
- AWS EC2 (Free Tier friendly)
- systemd for autostart

## Project Structure
- `app/` - application code
- `deploy/` - systemd service file
- `scripts/` - helper scripts
