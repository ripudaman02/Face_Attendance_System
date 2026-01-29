import face_recognition
import cv2
import pickle
import os
import numpy as np

ENC_FILE = "encodings.pkl"

def load_data():
    if os.path.exists(ENC_FILE):
        with open(ENC_FILE, "rb") as f:
            return pickle.load(f)
    return {"names": [], "encodings": []}

def save_data(data):
    with open(ENC_FILE, "wb") as f:
        pickle.dump(data, f)

def register_face(name, frame):
    data = load_data()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    boxes = face_recognition.face_locations(rgb, model="hog")
    encs = face_recognition.face_encodings(rgb, boxes)

    if len(encs) == 1:
        data["names"].append(name)
        data["encodings"].append(encs[0])
        save_data(data)
        return True
    return False

def recognize_face(frame):
    data = load_data()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    boxes = face_recognition.face_locations(rgb, model="hog")
    encs = face_recognition.face_encodings(rgb, boxes)

    for enc in encs:
        matches = face_recognition.compare_faces(data["encodings"], enc, tolerance=0.5)
        if True in matches:
            return data["names"][matches.index(True)]
    return None
