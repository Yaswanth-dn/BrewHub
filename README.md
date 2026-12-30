# ☕ BrewHub – End-to-End DevOps Project

An end-to-end cloud-native coffee ordering application built with **HTML, CSS, JavaScript, Python Flask, PostgreSQL, Docker, Kubernetes, Helm, Terraform, and GitHub Actions**.

BrewHub allows customers to browse coffee products, place orders, and track their orders. Administrators can manage customer orders and update their order statuses.

This project demonstrates application development, containerization, infrastructure provisioning, Kubernetes orchestration, deployment automation, and application security.

---

## 📌 Project Overview

**BrewHub** is a coffee shop ordering application with a customer-facing website and an administrator dashboard.

### Customer Features
- Browse coffee products.
- Add products to the shopping cart.
- Update cart quantities.
- Enter customer and delivery details.
- Place coffee orders.
- Receive order confirmation with an order ID.

### Admin Features
- Secure admin login.
- View customer orders.
- View total orders and revenue.
- Track pending orders.
- Manage order statuses:
  - Pending
  - Preparing
  - Delivered
- Update order status from the admin dashboard.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, Flask |
| Database | PostgreSQL |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Containerization | Docker |
| Container Registry | Docker Hub |
| Cloud Platform | AWS |
| Infrastructure as Code | Terraform |
| Container Orchestration | Kubernetes, Minikube |
| Package Management | Helm |
| Web Server | Nginx |
| Operating System | Ubuntu Linux |

---

## 🏗️ AWS Cloud Architecture

The project uses AWS networking components to provide a structured cloud infrastructure.

### AWS Components

- **VPC:** Provides an isolated network environment.
- **Public Subnet:** Hosts the internet-facing networking resources.
- **Private Subnet:** Hosts the application EC2 instance.
- **Internet Gateway (IGW):** Provides internet connectivity for resources in the public subnet.
- **NAT Gateway:** Allows resources in the private subnet to access the internet for outbound communication without directly exposing them to inbound internet traffic.
- **Route 53:** Provides DNS management for the application domain.
- **EC2:** Ubuntu-based compute environment for application deployment.

### Network Architecture

```text
                       Internet
                          |
                          |
                 Internet Gateway
                          |
                          |
                    AWS VPC
                          |
             +------------+------------+
             |                         |
        Public Subnet             Private Subnet
             |                         |
        NAT Gateway              Application EC2
             |                         |
             |                   Docker / Kubernetes
             |                         |
             |                    BrewHub App
             |                         |
             +-------------------------+
```

**Network design:**

- Application EC2 instance is placed in the private subnet.
- NAT Gateway provides outbound internet access from the private subnet.
- Internet Gateway provides internet connectivity to the public subnet.
- Route 53 manages application DNS resolution.

---

## 🐳 Docker Containerization

The application is containerized using Docker.

### Docker Images

**Frontend Image**

```text
yaswanthdn/brewhub-frontend:latest
```

**Backend Image**

```text
yaswanthdn/brewhub-backend:latest
```

PostgreSQL uses the official PostgreSQL 16 image.

### Docker Workflow

```text
Application Source Code
          |
          v
      Dockerfile
          |
          v
     Docker Build
          |
          v
    Docker Image
          |
          v
      Docker Hub
          |
          v
 Kubernetes Deployment
```

### Useful Docker Commands

```bash
docker build -t brewhub-frontend ./frontend

docker build -t brewhub-backend ./backend

docker images

docker ps

docker logs CONTAINER_NAME

docker push yaswanthdn/brewhub-frontend:latest

docker push yaswanthdn/brewhub-backend:latest
```

---

## ☸️ Kubernetes Deployment

Kubernetes is used to deploy and manage the containerized BrewHub application.

### Kubernetes Components

| Component | Purpose |
|---|---|
| Frontend Deployment | Runs the Nginx frontend |
| Backend Deployment | Runs Flask backend replicas |
| PostgreSQL Deployment | Runs the database |
| Services | Enable internal communication |
| Ingress | Routes incoming HTTP traffic |
| ConfigMap | Stores database initialization SQL |
| Secret | Stores sensitive application credentials |
| PVC | Provides persistent database storage |
| HPA | Automatically scales backend replicas |
| NetworkPolicy | Restricts application network traffic |

### Application Architecture

```text
                  User Browser
                       |
                       v
                 NGINX Ingress
                       |
              +--------+--------+
              |                 |
              v                 v
         Frontend            Backend
         Service             Service
              |                 |
              v                 v
         Nginx Pod          Flask Pods
                                |
                                v
                         PostgreSQL Service
                                |
                                v
                         PostgreSQL Pod
                                |
                                v
                          Persistent PVC
```

### Kubernetes Services

| Service | Port | Type |
|---|---:|---|
| brewhub-frontend | 80 | ClusterIP |
| brewhub-backend | 5000 | ClusterIP |
| db | 5432 | ClusterIP |

### Backend Scaling

Horizontal Pod Autoscaler is configured with:

- Minimum replicas: 2
- Maximum replicas: 6
- CPU utilization target: 50%

This allows Kubernetes to adjust backend replica count based on CPU utilization.

### Database Persistence

PostgreSQL uses a PersistentVolumeClaim to store database files.

```text
PostgreSQL Pod
      |
      v
PersistentVolumeClaim
      |
      v
PersistentVolume
```

This helps retain database data when the PostgreSQL container is restarted or replaced.

### Network Security

Kubernetes NetworkPolicies are configured to:

- Allow frontend-to-backend communication.
- Allow backend-to-PostgreSQL communication.
- Restrict database access to the backend.
- Allow required DNS traffic from the backend.

---

## ⛵ Helm Deployment

Helm is used to package and deploy BrewHub Kubernetes resources.

Helm chart location:

```text
brewhub/
├── Chart.yaml
├── values.yaml
└── templates/
    ├── backend-deployment.yaml
    ├── backend-service.yaml
    ├── backend-hpa.yaml
    ├── backend-network-policy.yaml
    ├── backend-egress-policy.yaml
    ├── database-deployment.yaml
    ├── database-service.yaml
    ├── database-init-configmap.yaml
    ├── db-network-policy.yaml
    ├── postgres-pvc.yaml
    ├── frontend-deployment.yaml
    ├── frontend-service.yaml
    └── ingress.yaml
```

### Helm Commands

```bash
helm lint .

helm template brewhub-test .

helm install brewhub-test .

helm list -A

helm upgrade brewhub-test .

helm status brewhub-test
```

Helm manages the frontend, backend, database, services, ingress, storage, autoscaling, and network policies through the chart.

---

## 🔐 Application Security

Security configurations implemented in the project include:

- Kubernetes Secrets for sensitive credentials.
- Environment variables for application configuration.
- NetworkPolicies to restrict pod communication.
- Private subnet placement for the application EC2 architecture.
- Docker container isolation.
- Kubernetes resource requests and limits.
- Restricted database access through Kubernetes networking rules.

Sensitive passwords and application secret keys are not stored in the Git repository.

---

## ⚙️ CI/CD Automation

GitHub Actions is used for CI/CD automation.

The project uses GitHub for source-code management and Docker images for application deployment.

### CI/CD Workflow

```text
       Developer
           |
           v
      GitHub Push
           |
           v
     GitHub Actions
           |
           v
     Build Application
           |
           v
     Docker Image Build
           |
           v
      Docker Hub
           |
           v
   Kubernetes Deployment
           |
           v
      BrewHub Running
```

The pipeline supports automating application build and container image delivery.

---

## 🗄️ Database

BrewHub uses PostgreSQL as its relational database.

Database name:

```text
brewhub_db
```

Database user:

```text
postgres
```

Main order table:

```sql
CREATE TABLE IF NOT EXISTS orders (
    order_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100) NOT NULL,
    phone VARCHAR(10) NOT NULL,
    address TEXT NOT NULL,
    items JSONB NOT NULL,
    total DECIMAL(10,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    order_status VARCHAR(20) DEFAULT 'Pending'
);
```

The database stores customer order details, ordered items, total amount, order creation time, and order status.

---

## Monitoring and Observability

BrewHub uses Prometheus and Grafana for application and infrastructure monitoring. These tools help observe system performance, identify potential issues, and understand resource utilization.

### 1. Prometheus

Prometheus is used as the metrics collection and monitoring tool.

**Key responsibilities:**
- Collects application and infrastructure metrics.
- Monitors CPU and memory utilization.
- Tracks application metrics and request activity.
- Provides metric data for performance analysis.
- Helps identify monitoring target availability.

### 2. Grafana

Grafana is used to visualize monitoring metrics through interactive dashboards.

**Key responsibilities:**
- Visualizes metrics collected by Prometheus.
- Displays CPU and memory utilization.
- Helps analyze application performance.
- Tracks request rates and response times when those metrics are exposed.
- Provides dashboards for monitoring system health.

### Monitoring Benefits

- Improved application observability.
- Better understanding of resource utilization.
- Early identification of potential performance issues.
- Centralized visualization of monitoring metrics.
- Supports troubleshooting and performance analysis.

---

### Application Screenshots

### 1. Home Dashboard

The BrewHub home dashboard welcomes customers with the coffee shop interface and provides easy navigation to explore the website.

![BrewHub Home Dashboard](screenshots/applications/Home-dashboard.png)

### 2. Menu

The menu page displays the available coffee products with their images, prices, and options to add items to the cart.

![BrewHub Menu](screenshots/applications/Menu.png)

### 3. Shopping Cart

The cart page displays selected coffee items, quantities, item prices, and the total order amount.

![BrewHub Shopping Cart](screenshots/applications/cart.png)

### 4. Checkout Details

Customers can enter their delivery information and review their selected items and total amount before placing an order.

![BrewHub Checkout Details](screenshots/applications/checkout-details.png)

### 5. Order Confirmation

After successful checkout, BrewHub displays an order confirmation message along with the generated Order ID.

![BrewHub Order Confirmation](screenshots/applications/order-confirmation.png)

### 6. Admin Dashboard

The BrewHub admin dashboard allows administrators to monitor customer orders, view total revenue, track pending orders, and manage order information from a centralized interface.

![BrewHub Admin Dashboard](screenshots/applications/Admin-dashboard.png)

---

## 🚀 Deployment and Verification

### Check Kubernetes Nodes

```bash
minikube kubectl -- get nodes
```

### Check Application Pods

```bash
minikube kubectl -- get pods
```

### Check Services

```bash
minikube kubectl -- get svc
```

### Check Ingress

```bash
minikube kubectl -- get ingress
```

### Check Helm Releases

```bash
helm list -A
```

### Verify Frontend

```bash
curl -I -H "Host: brewhub-helm.local" http://192.168.49.2/
```

### Verify Backend and Database

```bash
curl -i -H "Host: brewhub-helm.local" \
http://192.168.49.2/api/health/db
```

Successful database connectivity returns:

```json
{
  "message": "BrewHub Database Connected Successfully!"
}
```

---

## 📂 Repository Structure

```text
BrewHub/
│
├── frontend/
│   ├── Dockerfile
│   ├── nginx.conf
│   ├── index.html
│   ├── css/
│   ├── js/
│   └── images/
│
├── backend/
│   ├── Dockerfile
│   ├── app.py
│   ├── init.sql
│   └── requirements.txt
│
├── brewhub/
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
│
├── k8s/
│   ├── backend.yml
│   ├── frontend.yml
│   ├── db.yml
│   ├── ingress.yml
│   ├── hpa.yml
│   ├── backend-network-policy.yml
│   ├── backend-egress-policy.yml
│   └── db-network-policy.yml
│
├── terraform/
│
├── .github/
│   └── workflows/
│
├── screenshots/
│   └── application/
│       ├── checkout.webp
│       ├── order-confirmation.webp
│       ├── admin-dashboard.webp
│       └── admin-status-update.webp
│
├── docker-compose.yml
└── README.md
```

---

## 🎯 Project Outcomes

Through this project, I gained practical experience in:

- Developing a full-stack web application.
- Building REST APIs using Python Flask.
- Integrating PostgreSQL with a backend application.
- Containerizing applications using Docker.
- Publishing Docker images to Docker Hub.
- Provisioning AWS infrastructure using Terraform.
- Understanding public and private subnet architecture.
- Working with Internet Gateway and NAT Gateway.
- Managing application DNS through Route 53.
- Deploying applications using Kubernetes.
- Managing Kubernetes resources using Helm.
- Configuring Ingress routing.
- Implementing Kubernetes Secrets and NetworkPolicies.
- Configuring Horizontal Pod Autoscaling.
- Automating application delivery using GitHub Actions.
- Troubleshooting container and Kubernetes deployment issues.

---

## 👨‍💻 Author

**Yaswanth**

GitHub: [Yaswanth-dn](https://github.com/Yaswanth-dn)

Project Repository: [BrewHub – End-to-End DevOps Project](https://github.com/Yaswanth-dn/BrewHub)

---

⭐ If you find this project useful, feel free to explore the repository and share your feedback.
