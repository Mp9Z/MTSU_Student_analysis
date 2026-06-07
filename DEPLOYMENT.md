# Deployment Guide

## Pre-Deployment Checklist

- [ ] All tests passing
- [ ] Code reviewed and approved
- [ ] Environment variables configured
- [ ] Database backups created
- [ ] Security vulnerabilities checked
- [ ] Documentation updated
- [ ] Version bumped in package.json

## Production Environment Setup

### 1. Server Requirements
- Ubuntu 20.04+ or equivalent
- 2+ CPU cores
- 4GB+ RAM
- 20GB+ storage

### 2. Install Dependencies
```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install Python
sudo apt-get install -y python3.11 python3.11-venv python3.11-dev

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt-get install -y nodejs

# Install PostgreSQL
sudo apt-get install -y postgresql postgresql-contrib

# Install Nginx
sudo apt-get install -y nginx

# Install Supervisor (for process management)
sudo apt-get install -y supervisor
```

### 3. Clone Repository
```bash
cd /var/www
sudo git clone https://github.com/your-username/MTSU_Student_analysis.git
cd MTSU_Student_analysis
```

### 4. Set Up Backend

```bash
# Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt

# Create .env file
cp backend/.env.example backend/.env
# Edit backend/.env with production values
nano backend/.env
```

### 5. Set Up Database

```bash
# Create database user and database
sudo -u postgres psql

postgres=# CREATE USER mtsu_user WITH PASSWORD 'secure_password';
postgres=# CREATE DATABASE mtsu_student_analytics OWNER mtsu_user;
postgres=# GRANT ALL PRIVILEGES ON DATABASE mtsu_student_analytics TO mtsu_user;
postgres=# \q

# Update DATABASE_URL in .env
# DATABASE_URL=postgresql://mtsu_user:secure_password@localhost:5432/mtsu_student_analytics
```

### 6. Configure Supervisor (Backend)

Create `/etc/supervisor/conf.d/mtsu-backend.conf`:
```ini
[program:mtsu-backend]
directory=/var/www/MTSU_Student_analysis/backend
command=/var/www/MTSU_Student_analysis/venv/bin/gunicorn -w 4 -b 127.0.0.1:8000 app:app
user=www-data
autostart=true
autorestart=true
redirect_stderr=true
stdout_logfile=/var/log/mtsu-backend.log
```

### 7. Build Frontend

```bash
cd frontend
npm ci
npm run build
```

### 8. Configure Nginx

Create `/etc/nginx/sites-available/mtsu-analytics`:
```nginx
upstream mtsu_backend {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name your-domain.com www.your-domain.com;

    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com www.your-domain.com;

    # SSL certificates (using Let's Encrypt)
    ssl_certificate /etc/letsencrypt/live/your-domain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/your-domain.com/privkey.pem;
    
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Frontend static files
    root /var/www/MTSU_Student_analysis/frontend/build;
    index index.html;

    # API proxy
    location /api {
        proxy_pass http://mtsu_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Health check endpoint
    location /health {
        proxy_pass http://mtsu_backend;
    }

    # Frontend routing (SPA)
    location / {
        try_files $uri $uri/ /index.html;
    }

    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;

    # Gzip compression
    gzip on;
    gzip_vary on;
    gzip_min_length 1000;
    gzip_types text/plain text/css text/xml text/javascript application/x-javascript application/xml+rss;
}
```

Enable the site:
```bash
sudo ln -s /etc/nginx/sites-available/mtsu-analytics /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### 9. Set Up SSL with Let's Encrypt

```bash
sudo apt-get install -y certbot python3-certbot-nginx
sudo certbot certonly --nginx -d your-domain.com -d www.your-domain.com
```

### 10. Start Services

```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start mtsu-backend

# Check status
sudo supervisorctl status
```

## Monitoring & Maintenance

### Check Service Status
```bash
# Backend
sudo supervisorctl status mtsu-backend

# Nginx
sudo systemctl status nginx

# Database
sudo systemctl status postgresql
```

### View Logs
```bash
# Backend logs
sudo tail -f /var/log/mtsu-backend.log

# Nginx logs
sudo tail -f /var/log/nginx/error.log
sudo tail -f /var/log/nginx/access.log
```

### Database Backups
```bash
# Daily backup script
sudo nano /usr/local/bin/backup-mtsu-db.sh

#!/bin/bash
BACKUP_DIR="/var/backups/mtsu-db"
mkdir -p $BACKUP_DIR
sudo -u postgres pg_dump mtsu_student_analytics | gzip > $BACKUP_DIR/mtsu_$(date +\%Y\%m\%d_\%H\%M\%S).sql.gz

# Make executable
sudo chmod +x /usr/local/bin/backup-mtsu-db.sh

# Add to crontab
sudo crontab -e
# Add: 0 2 * * * /usr/local/bin/backup-mtsu-db.sh
```

### Performance Tuning

**PostgreSQL:**
```bash
# Edit postgresql.conf
sudo nano /etc/postgresql/*/main/postgresql.conf

# For 4GB RAM:
shared_buffers = 1GB
effective_cache_size = 3GB
maintenance_work_mem = 256MB
checkpoint_completion_target = 0.9
wal_buffers = 16MB
default_statistics_target = 100
random_page_cost = 1.1
effective_io_concurrency = 200
work_mem = 52429kB
```

## Updates & Rollbacks

### Deploy New Version
```bash
cd /var/www/MTSU_Student_analysis

# Pull latest changes
git pull origin main

# Backup database
sudo /usr/local/bin/backup-mtsu-db.sh

# Update backend
source venv/bin/activate
pip install -r backend/requirements.txt

# Update frontend
cd frontend
npm ci
npm run build
cd ..

# Restart services
sudo supervisorctl restart mtsu-backend
sudo systemctl restart nginx
```

### Rollback
```bash
# Rollback to previous commit
git revert HEAD
git push origin main

# Restore database from backup
sudo -u postgres psql mtsu_student_analytics < /var/backups/mtsu-db/backup.sql.gz
```

## Security Hardening

1. **Firewall**
   ```bash
   sudo ufw allow 22/tcp
   sudo ufw allow 80/tcp
   sudo ufw allow 443/tcp
   sudo ufw enable
   ```

2. **SSH Key-based Authentication**
   ```bash
   sudo nano /etc/ssh/sshd_config
   # Set: PasswordAuthentication no
   # Restart: sudo systemctl restart sshd
   ```

3. **Fail2ban**
   ```bash
   sudo apt-get install fail2ban
   sudo systemctl enable fail2ban
   ```

4. **Update Regularly**
   ```bash
   sudo apt-get update && sudo apt-get upgrade -y
   ```

## Monitoring with Prometheus (Optional)

See `docs/monitoring.md` for Prometheus and Grafana setup.

## Troubleshooting

### Backend Service Won't Start
```bash
# Check logs
sudo supervisorctl tail -f mtsu-backend
# Check environment variables
env | grep FLASK
# Restart supervisor
sudo supervisorctl restart mtsu-backend
```

### High CPU Usage
```bash
# Check processes
top
# Check database connections
sudo -u postgres psql -c "SELECT count(*) FROM pg_stat_activity;"
```

### Disk Space Issues
```bash
# Check disk usage
df -h
# Find large files
du -h / --max-depth=1
# Clean logs
sudo journalctl --vacuum=30d
```

## Scaling Considerations

- Horizontal scaling: Use load balancer (HAProxy/AWS ELB)
- Database replication: Set up PostgreSQL streaming replication
- Caching layer: Add Redis for session/data caching
- CDN: Use CloudFlare for static assets
- Container orchestration: Consider Kubernetes for large deployments

## Support

For deployment issues, check logs first, then:
1. Review this guide
2. Check GitHub Issues
3. Create a new issue with full details
