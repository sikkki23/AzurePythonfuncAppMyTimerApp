import azure.functions as func
import datetime
import json
import logging
import requests

app = func.FunctionApp()

@app.timer_trigger(schedule="0 */2 * * * *", arg_name="myTimer", run_on_startup=False,
              use_monitor=False) 
def timer_trigger(myTimer: func.TimerRequest) -> None:
    
    if myTimer.past_due:
        logging.info('The timer is past due!')

    logging.info('222222222222Python timer trigger function executed.2min')
    url = "https://api.github.com"

    response = requests.get(url)
    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())

@app.timer_trigger(schedule="0 */5 * * * *", arg_name="myTimer", run_on_startup=False,
              use_monitor=False) 
def timer_trigger5min(myTimer: func.TimerRequest) -> None:
    
    if myTimer.past_due:
        logging.info('The timer is past due!')

    logging.info('55555555Python timer trigger function executed.5min')
    url = "https://api.github.com"

    response = requests.get(url)
    print("Status Code:", response.status_code)
    print("Response JSON:", response.json())

    