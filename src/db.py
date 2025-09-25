# db_manager.py
import os
from supabase import create_client
from dotenv import load_dotenv

# load environment variables
load_dotenv()
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

# create a Supabase client
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

#create Task
def create_task(title, description, due_date, priority="medium"):

    return supabase.table("tasks").insert({
        "title": title,
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "Completed": False
    }).execute()

#Get all tasks
def get_all_tasks():
    return supabase.table("tasks").select("*").execute()    

#Update Task status
def update_task_status(task_id, completed):
    return supabase.table("tasks").update({
        "Completed": completed
    }).eq("id", task_id).execute()

#Delete Task
def delete_task(task_id):
    return supabase.table("tasks").delete().eq("id", task_id).execute()
