from flask import Flask

application = Flask(__name__)

@application.route("/")
def index():
    return "Hello from Elastic Beanstalk! index by Raja, code pipeline"

@application.route("/hello")
def hello_world():
    return "Hello from Elastic Beanstalk! hello by Raja, code pipeline"

if __name__ == "__main__":
    application.run()
