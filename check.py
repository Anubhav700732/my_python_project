import pymysql as sql
def main():
    res = {}  # dictionary to store result

    db = sql.connect(host='localhost', user='root', password='system', db='pro_acc')
    cur2 = db.cursor()

    # Correct query (no extra comma)
    s2 = "SELECT course_name, total_fee FROM course_fee WHERE course_name = %s"

    # Always pass value as tuple
    cur2.execute(s2, ('Python',))

    res1 = cur2.fetchone()  # fetch one row

    if res1:  # check if data found
        course_name, total_fee = res1
        res[course_name] = total_fee  # store in dictionary
        print(res.keys())
    else:
        print("No record found.")

    db.close()


# main()
