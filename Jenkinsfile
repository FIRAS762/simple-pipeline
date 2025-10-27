pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo "==> Checkout stage"
                // checkout from the repo configured in Jenkins job (SCM)
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo "==> Build stage: create venv & install dependencies"
                // create Python venv and install requirements
                sh '''
                python3 -m venv .venv
                . .venv/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                echo "==> Test stage: run pytest"
                // activate venv and run tests
                sh '''
                . .venv/bin/activate
                pytest --maxfail=1 -q
                '''
            }
            post {
                success {
                    echo 'Tests passed ✅'
                }
                failure {
                    echo 'Tests failed ❌'
                }
            }
        }

        stage('Deploy') {
            steps {
                echo "==> Deploy stage (simulated)"
                // simulated deploy step
                sh 'echo "Deployment successful (simulated)"'
            }
        }
    }

    post {
        always {
            echo 'Pipeline finished.'
        }
    }
}
