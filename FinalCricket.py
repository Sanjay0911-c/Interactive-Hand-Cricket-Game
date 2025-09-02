import mysql.connector
import random

def insert_variables_into_table(sno, name, runs_scored, wickets_given,run_rate,boundaries_hit):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')
        cursor = connection.cursor()
        mySql_insert_query = """INSERT INTO game(sno, name, runs_scored, wickets_given,run_rate,boundaries_hit) 
                                VALUES (%s, %s, %s, %s,%s,%s); """

        record = (sno, name, runs_scored, wickets_given,run_rate,boundaries_hit)
        cursor.execute(mySql_insert_query, record)
        connection.commit()
        print("Record inserted successfully into game table")

    except mysql.connector.Error as error:
        print("Failed to insert into MySQL table {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed

def getAllDetails():
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')

        cursor = connection.cursor()
        sql_select_query = """select * from game """
        # set variable in query
        cursor.execute(sql_select_query)
        # fetch result
        record = cursor.fetchall()
        
        for row in record:
            print("sno = ", row[0], )
            print("Name = ", row[1])
            print("runs_scored = ", row[2])
            print("wickets_given = ", row[3])
            print("run_rate = ", row[4])
            print("boundaries_hit  = ", row[5], "\n")

    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed
def getRunsScored(name):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')

        cursor = connection.cursor()
        sql_select_query = """select runs_scored from game where name = %s"""
        # set variable in query
        cursor.execute(sql_select_query, (name,))
        # fetch result
        for i in cursor.fetchone():
            print(i)
        
    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed

def getWicketsTaken(name):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')

        cursor = connection.cursor()
        sql_select_query = """select wickets_given from game where name = %s"""
        # set variable in query
        cursor.execute(sql_select_query, (name,))
        # fetch result
        for i in cursor.fetchone():
            print (i)     
    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed

def getRunRate(name):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')

        cursor = connection.cursor()
        sql_select_query = """select run_rate from game where name = %s"""
        # set variable in query
        cursor.execute(sql_select_query, (name,))
        # fetch result
        for i in cursor.fetchone():
            print(i)
             
    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed
def getBoundariesHit(name):
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')

        cursor = connection.cursor()
        sql_select_query = """select boundaries_hit from game where name = %s"""
        # set variable in query
        cursor.execute(sql_select_query, (name,))
        # fetch result
        for i in cursor.fetchone():
            print(i)
              
    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed

def DeleteRecords():
    try:
        connection = mysql.connector.connect(host='localhost',
                                             database='cricket',
                                             user='root',
                                             password='sanjay')

        cursor = connection.cursor()
        sql_delete_query = "delete from game;"
        # set variable in query
        cursor.execute(sql_delete_query)
        connection.commit()
       
             
    except mysql.connector.Error as error:
        print("Failed to get record from MySQL table: {}".format(error))

    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()
            #MySQL connection is closed
#GAME STARTS
Name=input('Please enter your name:')
print('A warm welcome to you ',Name,'.Please enjoy the next few minutes playing our game')

print(""" ~~~~~~~~~~ Game of Cricket ~~~~~~~~~~
 
Instructions:
 
1. You have to select any random number from 1 to 6.
2. The computer will also select a number.
3. While batting, if the number selected by you and computer is different, then your number will add to your runs.
   If the number selected by you and computer is same, then you will lose your wicket.
4. While bowling, if the number selected by you and computer is different, then the computer's number will add to its runs.
   If the number selected by you and computer is same, then the computer will lose its wicket.
5. Each player will get 2 wickets and 2 overs (12 balls) for batting and bowling.
6. The innings will end after either the three wickets fell or the overs end.
7. The player with maximum runs wins. """)
 
print("\n---------- Start Game ----------")
 

# Toss 
 
print("\nHere comes the Toss")
toss = (input("Choose heads or tails: ")).lower()
 
random_toss = random.randint(1,2)            # In random_toss (1 = Heads) and (2 = Tails)
random_opt = random.randint(1,2)             # In random_opt (1 = bat) and (2 = ball)
 
u_opt = 0
c_opt = 0
 
if random_toss == 1 and toss == "heads":
    print("\nYou won the toss")
    u_opt = (input("Choose to bat or bowl: ")).lower()
 
elif random_toss == 2 and toss == "tails":
    print("\nYou won the toss")
    u_opt = (input("Choose to bat or bowl: ")).lower()    
  
else:
    print("\nYou lost the toss")
 
    if random_opt == 1:
        c_opt = "bat"
        print("Computer choose to",c_opt)
 
    elif random_opt == 2:
        c_opt = "bowl"
        print("Computer choose to",c_opt)
 
# First Innings 
 
print("\n---------- First Innings Begins ----------")
 
runs_1 = 0
wickets_1 = 0
balls_1 = 0
u_b1=0
c_b1=0
    
while wickets_1 != 2 and balls_1 != 12:
 
    u_choice = int(input("\nChoose any number from 1 to 6: "))
    c_choice = random.randint(1,6)

 
    if u_choice < 1 or u_choice > 6:
        print("\nPlease choose a value from 1 to 6.")
 
    else:
        print("Your choice: ",u_choice,"\nComputer's choice: ",c_choice)
 
        if u_choice == c_choice:
            wickets_1 += 1
 
        else:
            if u_opt == "bat" or c_opt == "bowl":
                Bat_first = "You"
                Bat_second = "Computer"
                if u_choice==6 or u_choice==4:
                    u_b1+=1
                runs_1 += u_choice
                
 
            if u_opt == "bowl" or c_opt == "bat":
                Bat_first = "Computer"
                Bat_second = "You"
                if c_choice==6 or c_choice==4:
                    c_b1+=1
                runs_1 += c_choice
                
 
        print("\nScore =",runs_1,"/",wickets_1)
 
        balls_1 += 1
 
        if balls_1 == 6:
            print("----------End of Over 1----------")
 
        elif balls_1 == 12:
            print("----------End of Over 2----------")
 
        print("Balls remaining: ",12 - balls_1)
 
print("\n---------- End of 1st Innings ----------") 
 
print("\nFinal Score of 1st innings:")
print("Runs =",runs_1)
print("wickets =",wickets_1)

if Bat_first=='You':
    runs=runs_1
    wickets=wickets_1
    run_rate=round((runs_1/(balls_1/6)),2)
    boundaries=u_b1
    insert_variables_into_table(1,Name,runs,wickets,run_rate,boundaries)
elif Bat_first=='Computer':
    runs=runs_1
    wickets=wickets_1
    run_rate=round((runs_1/(balls_1/6)),2)
    boundaries=c_b1
    insert_variables_into_table(1,"Computer",runs,wickets,run_rate,boundaries)
     
print("\n",Bat_second,"needs",runs_1 + 1,"runs to win.")
 
# Second Innings 
 
print("\n---------- Second Innings Begins ----------")
 
runs_2 = 0
wickets_2 = 0
balls_2 = 0
u_b2=0
c_b2=0
while wickets_2 != 2 and balls_2 != 12 and runs_2 <= runs_1:
 
    u_choice = int(input("\nChoose any number from 1 to 6: "))
    c_choice = random.randint(1,6)
 
    if u_choice < 1 or u_choice > 6:
        print("\nPlease choose a value from 1 to 6.")
 
    else:
        print("Your choice: ",u_choice,"\nComputer's choice: ",c_choice)
 
        if u_choice == c_choice:
            wickets_2 += 1
 
        else:
            if Bat_first == "Computer": 
                runs_2 += u_choice
                Bat_second = "You"
                if u_choice==6 or u_choice==4:
                    u_b2+=1
 
            elif Bat_first == "You":
                runs_2 += c_choice
                Bat_second = "Computer"
                if c_choice==6 or c_choice==4:
                    c_b2+=1
 
        print("\nScore =",runs_2,"/",wickets_2)
 
        balls_2 += 1
 
        if balls_2 == 6:
            print("----------End of Over 1----------")
 
        elif balls_2 == 12:
            print("----------End of Over 2----------")
 
        if runs_2 <= runs_1 and balls_2 <= 11 and wickets_2 != 2:
            print("To win:",runs_1 - runs_2 + 1,"runs needed from",12 - balls_2,"balls.")
 
print("\n---------- End of 2nd Innings ----------") 
 
print("\nFinal Score:")
print("Runs =",runs_2)
print("wickets =",wickets_2)
if Bat_second=='You':
      runs=runs_2
      wickets=wickets_2
      run_rate=round((runs_2/(balls_2/6)),2)
      boundaries=u_b2
      insert_variables_into_table(2,Name,runs,wickets,run_rate,boundaries)
elif Bat_second=='Computer':
      runs=runs_2
      wickets=wickets_2
      run_rate=round((runs_2/(balls_2/6)),2)
      boundaries=c_b2
      insert_variables_into_table(2,"Computer",runs,wickets,run_rate,boundaries)
        
     
# Result of Match 
 
print("\n~~~~~~~~~~ Result ~~~~~~~~~~")
 
if runs_1 > runs_2:
 
    if Bat_first == "You": 
        print("\nCongratulations! You won the Match by",runs_1 - runs_2,"runs.")
 
    else:
        print("\nBetter luck next time! The Computer won the Match by",runs_1 - runs_2,"runs.") 
 
elif runs_2 > runs_1:
 
    if Bat_second == "You": 
        print("\nCongratulations! You won the Match by",2 - wickets_2,"wickets.")
 
    else:
        print("\nBetter luck next time! The Computer won the Match by",2 - wickets_2,"wickets.")
 
else:
    print("The Match is a Tie.","\nNo one Wins.")
    
print('To view details of this match please view the following:')

C='y'
while C=='y' or C=='Y':
        print('1.VIEWING ALL DETAILS\n2.VIEWING RUNS SCORED\n3.VIEWING WICKETS TAKEN\n4.VIEWING RUN RATE\n5.VIEWING BOUNDARIES HIT\n6.EXIT\n')
        try:
            ch=int(input('Enter choice:'))
            if ch==1:
                getAllDetails()
            elif ch==2:
                S=input('Runs scored by Player or Computer?:').lower()
                if S=='player':
                    getRunsScored(Name)
            
                elif S=='computer':
                    getRunsScored("Computer")
            
            elif ch==3:
                 S=input('Wickets taken by Player or Computer?:').lower()
                 if S=='player':
                     getWicketsTaken("Computer")
            
                 elif S=='computer':
                     getWicketsTaken(Name)
 
            elif ch==4:
                 S=input('Run_rate of Player or Computer?:').lower()
                 if S=='player':
                     getRunRate(Name)

                 elif S=='computer':
                     getRunRate("Computer");
 
            elif ch==5:
                 S=input('Boundaries hit by Player or Computer?:').lower()
                 if S=='player':
                     getBoundariesHit(Name)
                 elif S=='computer':
                     getBoundariesHit("Computer")
            elif ch==6:
                
                print("Thank you for playing our game, we hope you enjoyed it..")
                break
            else:
                print('Invalid choice')
        except ValueError:
            print('Please enter correct choice')
        C=input('Do you want to continue?Press y/n:')
DeleteRecords()
        
