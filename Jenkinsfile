pipeline {
    agent any
    environment {
        PATH = "C:\\Users\\Sahana\\AppData\\Local\\Programs\\Python\\Python314;${env.PATH}"
    }
    stages {
        stage('Build') {
            steps {
                bat 'python -m py_compile app.py'
            }
        }
        stage('Test') {
            steps {
                bat 'python -m unittest app'
            }
        }
    }
}
