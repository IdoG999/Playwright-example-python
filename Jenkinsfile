pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }
        stage('Test') {
            agent {
                docker {
                    image 'mcr.microsoft.com/playwright/python:v1.58.0-noble'
                    args '-u root'
                    reuseNode true
                }
            }
            environment {
                CI = 'true'
            }
            steps {
                sh '''
                    python3 -m pip install --upgrade pip
                    python3 -m pip install -r requirements.txt
                    python3 -m playwright install chromium
                    mkdir -p test-results
                    python3 -m pytest tests/ --browser=chromium -v \
                      --junitxml=test-results/junit.xml
                '''
            }
        }
    }
    post {
        always {
            junit testResults: 'test-results/junit.xml', allowEmptyResults: true
        }
    }
}
