pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checked out from GitHub'
            }
        }

        stage('Install Dependencies and Test') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r app/requirements.txt
                    PYTHONPATH=. .venv/bin/pytest -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker-compose -f docker-compose.jenkins.yml build'
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    mkdir -p data
                    docker-compose -f docker-compose.jenkins.yml up -d
                '''
            }
        }
    }
}
