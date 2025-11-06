from flask import Flask
import json
import os
import logging
import printColor



logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(name)s | %(levelname)s | %(message)s',
        handlers=[
            logging.FileHandler("app.log"),  # Log to a file
            logging.StreamHandler()   # Also log to the console  
        ]    
   )      


app = Flask(__name__)

@app.route("/")
def home():
    logging.info("The user has accessed the path /")
    return printColor.printBlack("Welcome to my system, Please login ")


@app.route("/login/<name>")
def login(name):
    logging.info("The user has accessed the login with name " + name)
    if name in allowed_names:
        logging.info("Name " + name + " exists in list, Access granted")
        return printColor.printGreen(name + ", Access Granted")
    else:
        logging.warning("Name " + name + " does not exists in list, Access denied ")
        return printColor.printRed("Access Denied")

@app.route("/addName/<name>")
def addName(name):
    if name in allowed_names:
        return printColor.printRed("The name " + name + " is already exist " )
    else:
        allowed_names.add(name)

    try:
        with open("config.json", "w") as config:
            json.dump(list(allowed_names), config, indent=4)
        logging.info("The name " + name + " added and saved succeefuly")
        return printColor.printBlue("The name " + str(name) + " added succeefuly")
    except Exception as e:
        logging.error("Error: Failed to save the new name" + str(e))
        return printColor.printRed("Error: Failed to save the new name")


try:
    with open("config.json") as config:
        name_list = json.load(config)
        allowed_names = set(name_list)
        logging.info("Supported names when the software loads is " + str(allowed_names))
except FileNotFoundError:
    logging.critical("Error: Config file missing. " )
    

if __name__ == "__main__":
    app.run(host=os.environ.get("HOST_IP"), port=80) # url

