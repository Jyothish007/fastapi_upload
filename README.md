# FastAPI Users CRUD + AWS S3 Profile Upload

This FastAPI application provides a CRUD (Create, Read, Update, Delete) API for managing user profiles, including functionalities for uploading profile images to AWS S3. The application utilizes MongoDB as the primary database and is containerized using Docker for easy deployment.

---

## 🚀 Features

- **User CRUD Operations**: Create, read, update, and delete user profiles.
- **File Upload to AWS S3**: Upload profile images to AWS S3 and store metadata in MongoDB.
- **Dockerized Application**: Simplifies deployment and ensures consistency across environments.
- **Environment Variable Management**: Utilizes `.env` files for sensitive configurations.
- **Swagger API Documentation**: Automatically generated and accessible at `/docs`.

---

## 🛠️ Technologies Used

- **FastAPI**: Modern web framework for building APIs with Python 3.7+.
- **MongoDB**: NoSQL database for storing user data and file metadata.
- **AWS S3**: Cloud storage service for storing uploaded files.
- **Docker**: Containerization platform for packaging the application.
- **Pydantic**: Data validation and settings management using Python type annotations.
- **Uvicorn**: ASGI server for serving the FastAPI application.

---

## ⚙️ Setup and Installation

### 1. Clone the Repository

```
git clone https://github.com/Jyothish007/fastapi_upload.git
cd fastapi_upload
```
### 2. Create a Virtual Environment
```
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
```
### 3. Install Dependencies
```
pip install -r requirements.txt
```
### 4. Configure Environment Variables

Create a .env file in the root directory and add the following variables:
```
MONGO_URL=mongodb://localhost:27017
MONGO_DB=fastapi_db
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_REGION=your_aws_region
AWS_BUCKET_NAME=your_s3_bucket_name
```
### 5. Run the Application
```
uvicorn app.main:app --reload
```

## 🐳 Docker Setup
### 1. Build the Docker Image
```
docker build -t fastapi-upload .
```
### 2. Run the Docker Container
```
docker run -d -p 8000:8000 --env-file .env fastapi-upload
```
The application will be accessible at http://localhost:8000.
