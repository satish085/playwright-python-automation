
pipeline {
    agent any

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                // Download project code from GitHub
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                '''
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    .venv/bin/python -m pip install --upgrade pip
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Install Playwright Browser') {
            steps {
                sh '''
                    .venv/bin/python -m playwright install chromium
                '''
            }
        }

        stage('Run Pytest') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v \
                    --alluredir=reports/allure-results \
                    --clean-alluredir
                '''
            }
        }
    }

    post {
        always {
            // Generate Allure HTML report, even if tests fail
            sh '''
                if [ -d reports/allure-results ] && \
                   [ "$(find reports/allure-results -type f | wc -l)" -gt 0 ]; then
                    allure generate reports/allure-results \
                    --clean -o reports/allure-report
                else
                    echo "No Allure results found"
                fi
            '''

            // Save reports and screenshots as Jenkins artifacts
            archiveArtifacts artifacts: 'reports/allure-report/**, reports/allure-results/**, screenshots/**',
                             allowEmptyArchive: true
        }
    }
}
