# -*- coding: utf-8 -*-
import subprocess
import sys

sys.stdout.reconfigure(encoding='utf-8')

# We can run query.ps1 with single quotes around the volume in a custom action or test
# Let's write a python test to run OLEDB via powershell script that we write
ps_code = """
$connStr = "Provider=Microsoft.Jet.OLEDB.4.0;Data Source=D:\\GoldenShamela_v2\\golden shamela\\Books\\7\\3067.mdb;"
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)
$conn.Open()
$cmd = $conn.CreateCommand()
$cmd.CommandText = "SELECT id, part, page, nass FROM book WHERE page = 402 AND part = '1'"
$reader = $cmd.ExecuteReader()
if ($reader.Read()) {
    Write-Output $reader["nass"].ToString()
} else {
    Write-Output "Not found"
}
$conn.Close()
"""

with open("test_db.ps1", "w", encoding="utf-8") as f:
    f.write(ps_code)

args = ["powershell.exe", "-ExecutionPolicy", "Bypass", "-File", "test_db.ps1"]
res = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
print("Output:")
print(res.stdout)
print("Error:")
print(res.stderr)
