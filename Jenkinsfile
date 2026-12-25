pipeline {
    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Getting code from GitHub'
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                dir('lesson_20') {
                    sh '''
                        python3 -m venv .venv
                        .venv/bin/python -m pip install --upgrade pip
                        .venv/bin/pip install -r requirements.txt
                    '''
                }
            }
        }

        stage('Run Tests') {
            steps {
                dir('lesson_20') {
                    sh '''
                        mkdir -p reports
                        .venv/bin/python -m pytest tests/ -v \
                        --junitxml=reports/junit.xml
                    '''
                }
            }
        }
    }

    post {
        always {
            junit(
                testResults: 'lesson_20/reports/junit.xml',
                allowEmptyResults: true
            )

            mail(
                to: 'InsertYour@Mail.Here',
                subject: "Jenkins Build #${env.BUILD_NUMBER} - ${currentBuild.currentResult}",
                body: """
Python test execution completed.

Project: ${env.JOB_NAME}
Build: ${env.BUILD_NUMBER}
Status: ${currentBuild.currentResult}

Test Results:
${env.BUILD_URL}testReport/

Build Details:
${env.BUILD_URL}
"""
            )
        }
    }
}