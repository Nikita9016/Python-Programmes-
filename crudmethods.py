import requests
import bulkData
import os
from dotenv import load_dotenv

load_dotenv()

api_url = os.getenv("API_URL")
new_url = os.getenv("NEW_URL")
created_by = os.getenv("CREATED_BY")

# api_url =  "http://192.168.1.27:8000/api/todos/"
# new_url = " http://192.168.1.27:8000/api/new-todos/"
# created_by =  "Nikita2004"
bulk_ids = []
print(api_url)
print(new_url)
print(created_by)


def get_data():
        response = requests.get(api_url)
        data = response.json()
        print(data)
        return data
   

def post_data_new():
     old_data = get_data()
     for todo in old_data:
      new_todo = { "title": todo.get("title"), 
               "description": todo.get("description") ,
              "completed":  todo.get("completed"),
              "created_by": created_by,
              "modify_by": "System" } 
      response = requests.post(new_url, json=new_todo) 
      data = response.json() 
      print("New API:", data)
      if "id" in data:
            bulk_ids.append(data["id"])

def post_bulk_data_new():
         for todo in bulkData.bulk: 
          todo["created_by"] = created_by
          todo["modify_by"] = "System" 
          response = requests.post(new_url, json=todo)
          data = response.json() 
          print(data) 
          if "id" in data: 
           bulkData.bulk_id.append(data["id"])
         with open("bulkData.py", "w") as f:
          f.write(f"created_by={repr(created_by)}\n")
          f.write(f"bulk = {repr(bulkData.bulk)}\n")
          f.write(f"bulk_id = {repr(bulkData.bulk_id)}\n")
        

def bulk_delete_new(): 
        remaining_ids = [] 
        for todo_id in bulkData.bulk_id:
                 response = requests.delete(f"{new_url}{todo_id}/", json={"created_by": created_by})
                 print(response) 
                 if response.status_code != 204:
                       remaining_ids.append(todo_id)

                 bulkData.bulk_id = remaining_ids

        with open("bulkData.py", "w") as f:
         f.write(f"created_by={repr(created_by)}\n")
         f.write(f"bulk = {repr(bulkData.bulk)}\n")
         f.write(f"bulk_id = {repr(bulkData.bulk_id)}\n")


while True:
    print("Enter 1 for get")
    print("Enter 3 for post data for new api")
    print("Enter 4 for post bulk data to new API")
    print("Enter 5 for bulk delete in new API")
     
    try:
     number = int(input("Enter a number"))
     match number:
      case 1:
        get_data()
      case 5:
         bulk_delete_new()
      case 3:
        post_data_new()
      case 4:
        post_bulk_data_new()
         
    except ValueError:
        print(" Please enter a valid number only!")
    except KeyboardInterrupt:
        print(" Program interrupted by user. Exiting safely...")
        break






      
      