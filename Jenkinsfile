
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'Source code downloaded from GitHub'
            }
        }

        stage('Validation') {
            steps {
                bat 'if exist app.py (echo App found) else (exit /b 1)'
                bat 'if exist logs\\server.log (echo Logs found) else (exit /b 1)'
                echo 'Project validation successful'
            }
        }

        stage('Automated Testing') {
            steps {
                bat 'python -m unittest -v'
                echo 'All tests completed'
            }
        }

        stage('Docker Build') {
            steps {
                bat 'docker build -t server-log-monitor .'
                echo 'Docker image created'
            }
        }

        stage('Deployment') {
            steps {
                withCredentials([
                    string(
                        credentialsId: 'slack-webhook',
                        variable: 'SLACK_WEBHOOK_URL'
                    )
                ]) {
                    bat 'docker rm -f server-log-monitor 2>NUL || exit /b 0'

                    bat 'docker run -d --name server-log-monitor -p 8501:8501 -e SLACK_WEBHOOK_URL="%SLACK_WEBHOOK_URL%" server-log-monitor'
                }

                echo 'Application deployed successfully'
            }
        }
    }

    post {
        success {
            echo 'DEVOPS PIPELINE SUCCESSFUL'
        }

        failure {
            echo 'DEVOPS PIPELINE FAILED'
        }
    }
}
