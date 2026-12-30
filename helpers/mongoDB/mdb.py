from dotenv import load_dotenv
import os, requests
from flask import *
load_dotenv()
from datetime import *
from zoneinfo import *
import pymongo
from pymongo import MongoClient

uri = os.getenv("MONGODB_URI")
client = MongoClient(uri)

pictureLogDatabase = client["pictureLog"]
assetsCollection = pictureLogDatabase["assets"]
individualsCollection = pictureLogDatabase["individuals"]
sessionsCollection = pictureLogDatabase["sessions"]

def post_session_digital(date_sanitized, individual_count, r2_keys_digital,r2_keys_raw, raw_file_names, email, session_id, expiration, category):
    sessionsCollection.insert_one({
        "email" : email,
        "individuals" : individual_count,
        "session_id" : session_id,
        "expiration" : expiration,
        "type" : "digital",
        "date_sanitized" : date_sanitized
    })
    for key_index in range(len(r2_keys_digital)):
        individualsCollection.insert_one({
            "session_id" : session_id,
            "individual_id" : int(str(session_id) + str(key_index)),
            "r2_key" : r2_keys_digital[key_index],
            "type" : "digital",
            "category" : category[key_index]
        })
    for key_index in range(len(r2_keys_raw)):
            individualsCollection.insert_one({
                "session_id" : session_id,
                "individual_id" : int(str(session_id) + str(key_index)),
                "r2_key" : r2_keys_raw[key_index],
                "type" : "raw - digital"
            })
    for key_index in range(len(raw_file_names)):
         assetsCollection.insert_one(
              {
                   "local_name" : raw_file_names[key_index]
              }
         )

def post_raw_dump(r2_keys_raw, date_sanitized, expiration):
     for key_index in range(len(r2_keys_raw)):
                 individualsCollection.insert_one({
                     "r2_key" : r2_keys_raw[key_index],
                     "type" : "raw - dumped",
                     "expiration" : expiration,
                     "date_sanitized" : date_sanitized
                 })


def return_raw_digitals():
    return_list = []
    for doc in assetsCollection.find({}, {"local_name": 1}):
        if "local_name" in doc:
            return_list.append(doc["local_name"])   
    return return_list

def eod_delete_asset_coll():
      return assetsCollection.delete_many({}).deleted_count

def return_session_info(email):
    sessions = sessionsCollection.find({"email" : email},{"_id" : 0})
    return list(sessions)

def return_individuals_info(session_id):
     indiviuals = individualsCollection.find({"session_id" : session_id}, {"_id" : 0})
     return list(indiviuals)

def return_all_session_by_date(date_sanitized):
     sessions = sessionsCollection.find({"date_sanitized" : date_sanitized}, {"_id" : 0})
     return list(sessions)
      




