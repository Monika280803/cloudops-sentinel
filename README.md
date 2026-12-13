# CloudOps Sentinel

### AWS Infrastructure Management & Incident Tracking Platform

CloudOps Sentinel is a Python Flask-based web application that monitors AWS EC2 infrastructure, tracks CPU utilization using Amazon CloudWatch, and manages infrastructure incidents through an interactive dashboard.
## Project Screenshots

### Infrastructure Monitoring
![Dashboard](dashboard.png)

### Incident Management
![Incident Management](incident%20management.png)

### Activity History
![Activity History](activity%20history.png)

---
## Project Overview

CloudOps Sentinel helps monitor AWS infrastructure and manage operational incidents from a centralized dashboard.

### Key Features

- **AWS EC2 Monitoring:** Retrieves EC2 instance details using Boto3.
- **CPU Monitoring:** Tracks EC2 CPU utilization through Amazon CloudWatch.
- **Automatic Incident Detection:** Creates High-severity incidents when CPU utilization reaches 80% or above.
- **Incident Management:** Create incidents and update their status to Open, Acknowledged, or Resolved.
- **Activity History:** Maintains a record of incident creation and status updates.
- **Dashboard Metrics:** Displays total EC2 instances, running instances, and active incidents.
- **AWS Error Handling:** Handles AWS API errors without crashing the dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Boto3 | AWS SDK for Python |
| Amazon EC2 | Infrastructure monitoring |
| Amazon CloudWatch | CPU utilization monitoring |
| SQLite | Incident and activity storage |
| HTML | Dashboard structure |
| CSS | Dashboard styling |

## Project Structure

```text
cloudops-sentinel/
│
├── app.py
├── aws_monitor.py
├── database.py
├── activity.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── .gitignore
```

## How It Works

1. The Flask application retrieves EC2 instance information from AWS.
2. Boto3 communicates with Amazon EC2 and CloudWatch.
3. CPU utilization is evaluated against a predefined threshold of 80%.
4. High CPU conditions automatically generate incidents.
5. SQLite stores incident records and activity history.
6. The dashboard displays infrastructure information and incident status.

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Monika280803/cloudops-sentinel.git
```

### 2. Navigate to the project folder

```bash
cd cloudops-sentinel
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install flask boto3
```

### 6. Configure AWS credentials

Configure AWS credentials locally using the AWS CLI:

```bash
aws configure
```

Use an IAM identity with the required read-only EC2 and CloudWatch permissions.

The application uses the AWS region `ap-south-1`.

**Security:** Never upload AWS access keys, secret keys, or credentials to GitHub.

### 7. Run the application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## Project Learning Outcomes

- AWS infrastructure monitoring using Boto3.
- Working with EC2 and CloudWatch APIs.
- Building web applications using Flask.
- Automating incident detection.
- Managing application data using SQLite.
- Handling AWS API errors.

## Author

**Monika S**

B.Tech – Artificial Intelligence and Machine Learning

Bannari Amman Institute of Technology

GitHub: https://github.com/Monika280803

---
## Project Blog

I shared the development process, AWS integration, project features, challenges, and learning experience in my DEV Community article.

**Read the blog:** [Building CloudOps Sentinel – DEV Community](https://dev.to/monika_senthilkumar/building-cloudops-sentinel-an-aws-infrastructure-monitoring-and-incident-management-platform-3cjo)
*CloudOps Sentinel – Simplifying AWS Infrastructure Monitoring and Incident Management.*
