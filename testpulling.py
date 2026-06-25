import oracledb
import pandas as pd

oracledb.init_oracle_client()

# Function to query tables from AS8
conn = oracledb.connect(
    user="FINISHHH",
    password="FINISHHHHHHHHHHHHHHHHHHHHH",
    host="exa08-scan.exelonds.com",
    port=1800,
    service_name="AS8EEDRP_APP.EXELONDS.COM",
)

def queryAS8(conn, sql_query):
    with conn.cursor() as cursor:
        cursor.execute(sql_query)
        columns = [desc[0] for desc in cursor.description]
        data = cursor.fetchall()
    return pd.DataFrame(data, columns=columns)

# define sql query as a string
sql = """
SELECT
    A.REFERENCE_NBR,
    W.WORK_ORDER_NBR,
    W.WO_APPROVAL_DATE,
    W.WO_DUE_BY_DATE,
    W.WO_START_DATE,
    W.WO_STATUS_DATE
FROM TIDACDST A
INNER JOIN TIDWOWRK W ON A.REFERENCE_NBR = W.KEY_REF_NBR
WHERE A.PROJECT_NBR IN ('21SPA0001', '23SPA0005')
AND ROWNUM <= 100
"""

print("Running AS8 query...")
df = queryAS8(conn, sql)

# Convert any date like columns to pandas datetime
for col in df.columns:
    if col.upper().endswith("DATE") or col.upper().endswith("DTE"):
        df[col] = pd.to_datetime(df[col], errors="coerce")

print(df.head(20))
print("\nColumns:", list(df.columns))

conn.close()