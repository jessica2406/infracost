## Day 1

### All three microservices — DONE
- user-service running on port 8001
- order-service running on port 8002  
- payment-service running on port 8003
- All generating simulated metrics every 10 seconds
- Running in detached mode (-d) so terminal stays free

### What I learned
- Docker images are self contained — dependencies live inside, not on Windows
- docker-compose ps shows running containers
- -d flag runs containers in background
- requirements.txt must not be empty or uvicorn won't be found