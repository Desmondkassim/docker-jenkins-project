pipeline {
    agent any

    environment {
        CONTAINER_ID = ''
        IMAGE_NAME = 'sum-app'
        SUM_PY_PATH = 'sum.py'
        DIR_PATH = '.'
        TEST_FILE_PATH = 'test_variables.txt'
    }

    stages {

        stage('Build') {
            steps {
                echo 'Building Docker image...'

                bat 'docker build -t sum-app .'
            }
        }

        stage('Run') {
            steps {
                echo 'Starting Docker container...'

                script {
                    def output = bat(
                        script: '@echo off\r\ndocker run -d --name sum-test-container sum-app',
                        returnStdout: true
                    ).trim()

                    env.CONTAINER_ID = output
                    echo "Container ID: ${env.CONTAINER_ID}"
                }
            }
        }

        stage('Test') {
            steps {
                script {
                    def testLines = readFile(
                        file: TEST_FILE_PATH
                    ).readLines()

                    for (line in testLines) {

                        if (line.trim().isEmpty()) {
                            continue
                        }

                        def vars = line.trim().split(/\s+/)

                        def arg1 = vars[0]
                        def arg2 = vars[1]
                        def expectedSum = vars[2].toFloat()

                        def output = bat(
                            script: "docker exec ${env.CONTAINER_ID} python /app/sum.py ${arg1} ${arg2}",
                            returnStdout: true
                        ).trim()

                        def result = output.readLines()[-1].trim().toFloat()

                        if (Math.abs(result - expectedSum) < 0.000001) {
                            echo "SUCCESS: ${arg1} + ${arg2} = ${result}"
                        } else {
                            error "FAILED: Expected ${expectedSum}, got ${result}"
                        }
                    }
                }
            }
        }

        stage('Deploy') {
            steps {
                echo 'Preparing DockerHub deployment...'

                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKERHUB_USER',
                        passwordVariable: 'DOCKERHUB_PASS'
                    )
                ]) {
                    bat 'echo %DOCKERHUB_PASS%| docker login -u %DOCKERHUB_USER% --password-stdin'

                    bat 'docker tag sum-app %DOCKERHUB_USER%/sum-app:latest'

                    bat 'docker push %DOCKERHUB_USER%/sum-app:latest'
                }
            }
        }
    }

    post {
        always {
            echo 'Cleaning up Docker container...'

            bat 'docker rm -f sum-test-container'
        }
    }
}
