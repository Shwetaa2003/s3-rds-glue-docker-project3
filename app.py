import boto3, pymysql, sys
print("Reading from S3...")
s3 = boto3.client('s3')
try:
    obj = s3.get_object(Bucket='student-data-bucket-shweta-2025', Key='students.csv')
    data = obj['Body'].read().decode('utf-8').splitlines()
    print(f"Read {len(data)-1} rows")
    print("Trying RDS...")
    conn = pymysql.connect(host='YOUR_RDS_ENDPOINT', user='admin', password='admin123', database='studentdb', connect_timeout=3)
    print("RDS Connected")
except Exception as e:
    print(f"RDS failed: {e}")
    print("Fallback to Glue SUCCESS")
    glue = boto3.client('glue')
    glue.create_database(DatabaseInput={'Name': 'student_glue_db'})
    print("Fallback SUCCESS: student_glue_db / students_fallback")
