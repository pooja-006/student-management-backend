
from fastapi import FastAPI,HTTPException
import psycopg2
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # List of allowed origins
    allow_credentials=False,       # Allow cookies, Authorization headers, etc.
    allow_methods=["*"],          # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.)
    allow_headers=["*"],          # Allow all headers
)  


# # Database Connection
# connection = psycopg2.connect(
#     host='localhost',
#     port='5433',
#     database='postgres',
#     user='postgres',
#     password='postgres'
# )

connection = psycopg2.connect('postgresql://neondb_owner:npg_NY2B4wOaGmci@ep-green-thunder-big05o5s-pooler.c-5.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require')

class Student(BaseModel):
    id:int = None
    name: str = None
    course: str = None

# Get All Students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM students')
    rows = cursor.fetchall()
    result=[]
    for row in rows:
        result.append({
            'id': row[0],
            'name':row[1],
            'course':row[2]
        })
    cursor.close()
    return result

#Get Single Student
@app.get('/students/{id}')
def get_single_student(id : int):                        #data validation
    try:
        cursor = connection.cursor()
        cursor.execute('SELECT * FROM students WHERE id =%s', (id,))
        row = cursor.fetchone()
        cursor.close()
        return {
            'id': row[0],
            'name':row[1],
            'course':row[2]
        }
    except:
        raise HTTPException(status_code=404,detail='ID Not Found')

# Create Student Record
@app.post('/students')
def create_student_record(student: Student):
    try:
        cursor=connection.cursor()
        cursor.execute('INSERT INTO students VALUES (%s,%s,%s)',(student.id,student.name,student.course))
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=201,detail='Student Record Successfully Created!')
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=400,detail='ID Already Exist')

# Update Student Record
@app.put('/students/{id}')
def update_student_record(id: int, student: Student):
    try:
        cursor=connection.cursor()
        cursor.execute('UPDATE students SET id=%s, name=%s, course=%s WHERE id=%s',(student.id, student.name,student.course,id))
        if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=400,detail='ID does not Exist')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Record Updated Successfully!')
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=400,detail='New ID Already Exist')

# Partial Update 
@app.patch('/students/{id}')
def partial_update(id: int, student: Student):
    try:
        cursor=connection.cursor()
        if(student.id!=None):
            cursor.execute('UPDATE students SET id=%s WHERE id=%s',(student.id,id))
        if(student.name!=None):
            cursor.execute('UPDATE students SET name=%s WHERE id=%s',(student.name,id)) 
        if(student.course!=None):
            cursor.execute('UPDATE students SET course=%s WHERE id=%s',(student.course,id))
        if(cursor.rowcount==0):
            cursor.close()
            raise HTTPException(status_code=400,detail='Invalid Id')
        connection.commit()
        cursor.close()
        raise HTTPException(status_code=200,detail='Record Partially Updated!')
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        raise HTTPException(status_code=400,detail='New ID Already Exist')


# Delete Student Record
@app.delete('/students/{id}')
def delete_student_record(id: int):
     cursor=connection.cursor()
     cursor.execute('DELETE FROM students WHERE id=%s',(id,))
     if(cursor.rowcount==0):
        cursor.close()
        raise HTTPException(status_code=400,detail='ID does not Exist')
     connection.commit()
     cursor.close()
     raise HTTPException(status_code=200,detail='Record Deleted Successfully!')
     
        
   
       
    






# Delete Student Record
@app.delete('/students/{id}')
def delete_student_record(id: int):
     cursor=connection.cursor()
     cursor.execute('DELETE FROM students WHERE id=%s',(id,))
     if(cursor.rowcount==0):
        cursor.close()
        raise HTTPException(status_code=400,detail='ID does not Exist')
     connection.commit()
     cursor.close()
     raise HTTPException(status_code=200,detail='Record Deleted Successfully!')
     
        
   

    


        
