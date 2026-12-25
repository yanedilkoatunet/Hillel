pipeline {
    agent any

    triggers {
        pollSCM('H/5 * * * *')
    }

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
                        .venv/bin/python -m pytest tests/ -v --junitxml=reports/junit.xml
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

            archiveArtifacts(
                artifacts: 'lesson_20/reports/**',
                allowEmptyArchive: true
            )

            emailext(
                to: 'yanedilkoatunet@gmail.com',
                subject: "Jenkins Build: ${env.JOB_NAME} - #${env.BUILD_NUMBER} - ${currentBuild.currentResult}",
                mimeType: 'text/plain',
                body: """
Hello,

Jenkins Pipeline has finished.

Project: ${env.JOB_NAME}
Build number: ${env.BUILD_NUMBER}
Build status: ${currentBuild.currentResult}

Test results are available in Jenkins.

Build URL:
${env.BUILD_URL}

Best regards,
Jenkins
"""
            )
        }
    }
}
