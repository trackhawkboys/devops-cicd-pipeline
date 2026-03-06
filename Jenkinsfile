pipeline {
    agent any

    environment {
        AWS_REGION = "us-east-1"
        ACCOUNT_ID = "199689305340"
        REPO_NAME  = "devops-demo"
        ECR_URI    = "${ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/${REPO_NAME}"
    }

    stages {

        stage('Checkout Code') {
            steps {
                git 'https://github.com/trackhawkboys/devops-cicd-pipeline.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t devops-demo .'
            }
        }

        stage('Login to AWS ECR') {
            steps {
                sh '''
                    aws ecr get-login-password --region $AWS_REGION \
                    | docker login --username AWS --password-stdin \
                      $ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com
                '''
            }
        }

        stage('Tag Image') {
            steps {
                sh 'docker tag devops-demo:latest $ECR_URI:latest'
            }
        }

        stage('Push Image to ECR') {
            steps {
                sh 'docker push $ECR_URI:latest'
            }
        }

        stage('Deploy Container') {
            steps {
                sh '''
                    docker stop devops-demo || true
                    docker rm devops-demo   || true
                    docker run -d -p 8081:8081 --name devops-demo $ECR_URI:latest
                '''
            }
        }

    }
}