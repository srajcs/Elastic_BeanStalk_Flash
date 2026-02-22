from flask import Flask

application = Flask(__name__)

@application.route("/")
def index():
    return "Hello from Elastic Beanstalk! index by Raja"

@application.route("/hello")
def hello_world():
    return "Hello from Elastic Beanstalk! hello by Raja"

if __name__ == "__main__":
    application.run()
