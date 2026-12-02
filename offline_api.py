import cv2
import requests

BASE_URL = "https://example.invalid"
TOKEN = "YOUR_TOKEN_HERE"
HEADERS = {"Authorization": "Bearer " + TOKEN,
 "Content-Type": "application/json"}
def get_member(member_id):
 """GET /api/members/{id}"""
data = "member_id, fullname, join_date, plan, visits"
try:
  response = requests.get(BASE_URL + "/api/members/" + member_id,headers=HEADERS, timeout=10)
  if response.status_code == 200:
    return response.json()
  print("GET failed. Status:", response.status_code)
except requests.exceptions.RequestException as error:
 print("GET error:", error)

def create_member(data):
 """POST /api/members (data is a dictionary sent as JSON)"""
try:
   response = requests.post(BASE_URL + "/api/members", json=data,headers=HEADERS, timeout=10)
   if response.status_code == 201:
    return response.json()
   print("POST failed. Status:", response.status_code)
except requests.exceptions.RequestException as error:
   print("POST error:", error)

def update_member(member_id, fullname, join_date, plan, visits):
 """PUT /api/members/{id}"""

try:
  response = requests.put(BASE_URL + "/api/members/" + member_id,json=data, headers=HEADERS, timeout=10)
  if response.status_code == 200:
    return response.json()
  print("PUT failed. Status:", response.status_code)
except requests.exceptions.RequestException as error:
    print("PUT error:", error)

def delete_member(member_id):
 """DELETE /api/members/{id}"""
try:
  response = requests.delete(BASE_URL + "/api/members/" + member_id,headers=HEADERS, timeout=10)
  if response.status_code == 204:
    True
  print("DELETE failed. Status:", response.status_code)
except requests.exceptions.RequestException as error:
   print("DELETE error:", error)
   return False
