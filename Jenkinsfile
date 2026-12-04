// Bauanleitung fuer Jenkins: holt den Code, baut, testet, laedt hoch und startet die Webseite
pipeline {
    agent any

    environment {
        IMAGE = 'achimlernt/hallo-achim'
    }

    // Alle 2 Minuten bei GitHub nachschauen, ob es Aenderungen gibt
    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Bauen') {
            steps {
                sh 'docker build -t $IMAGE:$BUILD_NUMBER -t $IMAGE:latest .'
            }
        }

        stage('Testen') {
            steps {
                sh '''
                    docker rm -f test-$BUILD_NUMBER || true
                    docker run -d --name test-$BUILD_NUMBER $IMAGE:$BUILD_NUMBER
                    sleep 3
                    docker exec test-$BUILD_NUMBER python -c "import urllib.request; print('Antwort:', urllib.request.urlopen('http://localhost:8000').status)"
                '''
            }
            post {
                always {
                    sh 'docker rm -f test-$BUILD_NUMBER || true'
                }
            }
        }

        stage('Hochladen') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'DH_USER', passwordVariable: 'DH_TOKEN')]) {
                    sh '''
                        echo "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin
                        docker push $IMAGE:$BUILD_NUMBER
                        docker push $IMAGE:latest
                    '''
                }
            }
        }

        stage('Ausliefern') {
            steps {
                sh '''
                    docker rm -f hallo || true
                    docker run -d -p 8000:8000 --name hallo $IMAGE:$BUILD_NUMBER
                '''
            }
        }
    }
}
