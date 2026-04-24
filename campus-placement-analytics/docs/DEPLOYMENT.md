# Deployment Guide

This guide outlines how to deploy the Campus Placement Analytics System to a production cloud environment (e.g., AWS EC2, DigitalOcean Droplet, Linode) using Docker.

## Prerequisites
- A cloud virtual machine running Ubuntu 22.04+ (or any Linux distribution).
- Docker and Docker Compose installed on the server.
- Git installed.
- (Optional) A domain name pointed to your server's IP address.

## Step 1: Clone the Repository
SSH into your server and clone the repository:
```bash
git clone https://github.com/Adityapandey6969/campus-placement-analytics.git
cd campus-placement-analytics
```

## Step 2: Configure Environment Variables
Create a `.env` file at the root of the project to securely store your passwords and secret keys:
```bash
DB_PASSWORD=your_secure_db_password
JWT_SECRET_KEY=your_secure_jwt_key
```

## Step 3: Launch Production Environment
We use a separate `docker-compose.prod.yml` file for production deployments. This file sets appropriate restart policies (`always`) and ensures no local volumes overwrite production state.

Run the following command to build and launch all services in detached mode:
```bash
docker compose -f docker-compose.prod.yml up -d --build
```

The system will start four containers:
1. `db`: The MySQL database.
2. `backend`: The Flask API running behind Gunicorn.
3. `ml`: The Machine Learning inference service.
4. `frontend`: The React application served via Nginx.

## Step 4: Verify Deployment
Run `docker ps` to ensure all containers are running cleanly.
Navigate to your server's public IP address in a web browser. The application should load instantly.

## Step 5: (Optional) Nginx Reverse Proxy & SSL
If you want to secure your application with HTTPS:
1. Install Nginx: `sudo apt install nginx`
2. Create an Nginx server block pointing to port `80` (where our frontend container exposes itself).
3. Install Certbot: `sudo apt install certbot python3-certbot-nginx`
4. Request an SSL certificate: `sudo certbot --nginx -d yourdomain.com`

## Monitoring and Logs
To monitor real-time logs for the backend API, use:
```bash
docker compose -f docker-compose.prod.yml logs -f backend
```

## Backup Strategy
To back up your MySQL database, run:
```bash
docker exec campus-placement-analytics-db-1 mysqldump -u root -p${DB_PASSWORD} campus_placement > backup_$(date +%F).sql
```
You can automate this by adding a cron job that runs this command daily and pushes the resulting `.sql` file to an S3 bucket.
